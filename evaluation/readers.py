"""Prepare recipient reconstruction questions and score two independent readers."""
import argparse
from collections import defaultdict
from pathlib import Path

try:
    from .evaluate import ROOT, read, write
except ImportError:
    from evaluate import ROOT, read, write


def prepare(directory):
    questions = read(ROOT / 'evaluation/reader-questions.json')
    packet = read(directory / 'blind-packet.json')
    key = read(directory / 'blind-key.json')
    items, intended = [], {}
    for row in packet:
        case = key[row['candidate']]['id']
        if case not in questions:
            continue
        spec = questions[case]
        items.append({'candidate': row['candidate'], 'response': row['response'], 'questions': spec['questions']})
        intended[row['candidate']] = spec['intended']
    if any(directory.glob('reader-[ab].json')) and (read(directory / 'reader-packet.json') != items or read(directory / 'reader-key.json') != intended):
        raise ValueError('Reader results already exist for different inputs; use a new results directory')
    write(directory / 'reader-packet.json', items)
    write(directory / 'reader-key.json', intended)
    print(f'Prepared {len(items)} recipient reconstruction items')


def validate_answers(rows, packet):
    expected = {row['candidate']: row for row in packet}
    labels = [row.get('candidate') for row in rows]
    if len(labels) != len(set(labels)) or set(labels) != set(expected):
        raise ValueError('Missing, extra, or duplicate reader candidate')
    for row in rows:
        choices = {q['field']: q['choices'] for q in expected[row['candidate']]['questions']}
        if set(row.get('answers', {})) != set(choices):
            raise ValueError('Reader fields do not match questions')
        if any(value not in choices[field] for field, value in row['answers'].items()):
            raise ValueError('Reader answer is outside the offered choices')
    return {row['candidate']: row['answers'] for row in rows}


def score(directory):
    packet = read(directory / 'reader-packet.json')
    intended = read(directory / 'reader-key.json')
    key = read(directory / 'blind-key.json')
    blind = {row['candidate']: row for row in read(directory / 'blind-packet.json')}
    questions = read(ROOT / 'evaluation/reader-questions.json')
    for row in packet:
        label = row['candidate']
        source = questions[key[label]['id']]
        if row['response'] != blind[label]['response'] or row['questions'] != source['questions'] or intended[label] != source['intended']:
            raise ValueError('Reader input changed after collection')
    readers = [validate_answers(read(directory / f'reader-{letter}.json'), packet) for letter in ('a', 'b')]
    groups = defaultdict(lambda: {'fields': 0, 'agreement': 0, 'reader_a_correct': 0, 'reader_b_correct': 0, 'disagreements': []})
    for row in packet:
        label = row['candidate']
        group = groups[f'{key[label]["language"]}-{key[label]["arm"]}']
        for field, expected in intended[label].items():
            a, b = (reader[label][field] for reader in readers)
            group['fields'] += 1
            group['agreement'] += a == b
            group['reader_a_correct'] += a == expected
            group['reader_b_correct'] += b == expected
            if a != b:
                group['disagreements'].append({'candidate': label, 'field': field, 'a': a, 'b': b, 'intended': expected})
    report = dict(sorted(groups.items()))
    write(directory / 'reader-summary.json', report)
    print(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('prepare', 'score'))
    parser.add_argument('--results', type=Path, default=ROOT / 'evaluation/results')
    args = parser.parse_args()
    {'prepare': prepare, 'score': score}[args.command](args.results)


if __name__ == '__main__':
    main()
