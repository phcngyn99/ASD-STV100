import json
from pathlib import Path
import shutil
import tempfile
import unittest
import evaluation.evaluate as evaluator
from evaluation.readers import validate_answers

from scripts.validate import validate_skill
from evaluation.evaluate import check_responses, check_ratings, summarize
from scripts import check_install

ROOT = Path(__file__).resolve().parents[1]


class PackageTests(unittest.TestCase):
    def test_package_tree_hash_is_stable_and_content_sensitive(self):
        tree_hash = getattr(check_install, 'tree_hash', None)
        self.assertTrue(callable(tree_hash), 'installer needs a package tree hash')
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / 'first'
            second = Path(directory) / 'second'
            first.mkdir()
            second.mkdir()
            (first / 'SKILL.md').write_text('version 0.1.4\n')
            (second / 'SKILL.md').write_text('version 0.1.4\n')
            self.assertEqual(tree_hash(first), tree_hash(second))
            (second / 'SKILL.md').write_text('version 0.1.5\n')
            self.assertNotEqual(tree_hash(first), tree_hash(second))

    def test_packages_are_independent(self):
        for name in ('asd-ste100', 'asd-stv100'):
            with tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / name
                shutil.copytree(ROOT / 'skills' / name, path)
                self.assertEqual(validate_skill(path), [])

    def test_missing_reference_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'asd-ste100'
            shutil.copytree(ROOT / 'skills/asd-ste100', path)
            (path / 'references/interaction.md').unlink()
            self.assertTrue(any('interaction.md' in e for e in validate_skill(path)))

    def test_name_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'wrong-name'
            shutil.copytree(ROOT / 'skills/asd-ste100', path)
            self.assertTrue(any('directory' in e for e in validate_skill(path)))

    def test_external_dependency_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'asd-ste100'
            shutil.copytree(ROOT / 'skills/asd-ste100', path)
            with (path / 'SKILL.md').open('a') as handle:
                handle.write('\n[dependency](../../shared.md)\n')
            self.assertTrue(any('escapes' in e for e in validate_skill(path)))

    def test_shared_contracts_match(self):
        self.assertEqual((ROOT / 'skills/asd-ste100/references/interaction.md').read_bytes(),
                         (ROOT / 'skills/asd-stv100/references/interaction.md').read_bytes())


class EvaluationTests(unittest.TestCase):
    def test_reader_missing_field_is_rejected(self):
        packet = [{'candidate': 'x', 'questions': [{'field': 'target', 'choices': ['staging', 'not_stated']}]}]
        with self.assertRaises(ValueError):
            validate_answers([{'candidate': 'x', 'answers': {}}], packet)

    def test_reader_invalid_choice_is_rejected(self):
        packet = [{'candidate': 'x', 'questions': [{'field': 'target', 'choices': ['staging', 'not_stated']}]}]
        with self.assertRaises(ValueError):
            validate_answers([{'candidate': 'x', 'answers': {'target': 'production'}}], packet)

    def binding_fixture(self, directory):
        cases = []
        packet = []
        key = {}
        for language in ('en', 'vi'):
            case = {'id': language + '01', 'language': language, 'split': 'development',
                    'prompt': 'Original request', 'requirements': ['Keep the condition']}
            cases.append(case)
            for arm in ('baseline', 'guided'):
                candidate = language + arm
                response = arm + ' response'
                (directory / f'{arm}-{language}.json').write_text(json.dumps([{'id': case['id'], 'response': response}]))
                packet.append({'candidate': candidate, 'prompt': case['prompt'],
                               'requirements': case['requirements'], 'response': response})
                key[candidate] = {k: case[k] for k in ('id', 'language', 'split')}
                key[candidate]['arm'] = arm
        return cases, packet, key

    def test_changed_prompt_invalidates_ratings(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            cases, packet, key = self.binding_fixture(path)
            cases[0]['prompt'] = 'Changed request'
            with self.assertRaises(ValueError):
                evaluator.validate_binding(packet, key, path, cases)

    def test_changed_raw_response_invalidates_ratings(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            cases, packet, key = self.binding_fixture(path)
            (path / 'guided-en.json').write_text(json.dumps([{'id': 'en01', 'response': 'Replacement'}]))
            with self.assertRaises(ValueError):
                evaluator.validate_binding(packet, key, path, cases)

    def test_prepare_cannot_reuse_ratings_for_changed_responses(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            for language in ('en', 'vi'):
                ids = [c['id'] for c in evaluator.read(ROOT / 'evaluation/cases.json') if c['language'] == language]
                for arm in ('baseline', 'guided'):
                    evaluator.write(path / f'{arm}-{language}.json', [{'id': i, 'response': 'Original'} for i in ids])
            evaluator.prepare(path)
            evaluator.write(path / 'ratings-en.json', [])
            rows = evaluator.read(path / 'guided-en.json')
            rows[0]['response'] = 'Changed'
            evaluator.write(path / 'guided-en.json', rows)
            with self.assertRaises(ValueError):
                evaluator.prepare(path)

    def test_empty_requirements_cannot_pass(self):
        row = {'candidate': 'x', 'requirement_scores': [], 'critical_errors': [],
               'metrics': {k: 2 for k in ('intent', 'ambiguity', 'terminology', 'readability', 'actionability', 'naturalness', 'conciseness')},
               'rationale': 'Nothing to check.'}
        with self.assertRaises(ValueError):
            check_ratings([row], [{'candidate': 'x', 'requirements': []}])

    def test_missing_response_fails(self):
        with self.assertRaises(ValueError):
            check_responses([], ['en01'])

    def test_duplicate_response_fails(self):
        with self.assertRaises(ValueError):
            check_responses([{'id': 'en01', 'response': 'a'}] * 2, ['en01'])

    def test_empty_response_fails(self):
        with self.assertRaises(ValueError):
            check_responses([{'id': 'en01', 'response': ' '}], ['en01'])

    def test_missing_ratings_fail(self):
        with self.assertRaises(ValueError):
            check_ratings([], [{'candidate': 'x', 'requirements': ['keep the condition']}])

    def test_partial_requirement_cannot_pass(self):
        row = {'candidate': 'x', 'requirement_scores': [2, 1], 'critical_errors': [],
               'metrics': {k: 2 for k in ('intent', 'ambiguity', 'terminology', 'readability', 'actionability', 'naturalness', 'conciseness')},
               'rationale': 'One condition is unclear.'}
        check_ratings([row], [{'candidate': 'x', 'requirements': ['a', 'b']}])
        report = summarize([row], {'x': {'language': 'en', 'arm': 'guided', 'id': 'en01', 'split': 'development'}})
        self.assertEqual(report['en-guided']['complete_cases'], 0)

    def test_critical_error_cannot_pass(self):
        row = {'candidate': 'x', 'requirement_scores': [2], 'critical_errors': ['Wrong target'],
               'metrics': {k: 2 for k in ('intent', 'ambiguity', 'terminology', 'readability', 'actionability', 'naturalness', 'conciseness')},
               'rationale': 'Wrong target despite quoted condition.'}
        report = summarize([row], {'x': {'language': 'en', 'arm': 'guided', 'id': 'en01', 'split': 'development'}})
        self.assertEqual(report['en-guided']['complete_cases'], 0)


if __name__ == '__main__':
    unittest.main()
