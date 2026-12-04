"""Prepare blinded evaluation packets and score completed, explicit ratings."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parents[1]
METRICS = ("intent", "ambiguity", "terminology", "readability", "actionability", "naturalness", "conciseness")


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def check_responses(rows, expected):
    ids = [row.get("id") for row in rows]
    if len(ids) != len(set(ids)) or set(ids) != set(expected):
        raise ValueError("Missing, extra, or duplicate response IDs")
    if any(not isinstance(row.get("response"), str) or not row["response"].strip() for row in rows):
        raise ValueError("Empty or invalid response")
    return {row["id"]: row["response"] for row in rows}


def check_ratings(rows, packet):
    expected = {row["candidate"]: row for row in packet}
    if not expected or len(expected) != len(packet) or any(not row.get('requirements') for row in packet):
        raise ValueError('Evaluation requires unique candidates and nonempty requirements')
    ids = [row.get("candidate") for row in rows]
    if len(ids) != len(set(ids)) or set(ids) != set(expected):
        raise ValueError("Missing, extra, or duplicate ratings")
    for row in rows:
        scores = row.get("requirement_scores", [])
        if len(scores) != len(expected[row["candidate"]]["requirements"]):
            raise ValueError("Every requirement needs a score")
        values = scores + list(row.get("metrics", {}).values())
        if set(row.get("metrics", {})) != set(METRICS):
            raise ValueError("Every quality dimension needs a score")
        if any(type(value) is not int or value not in (0, 1, 2) for value in values):
            raise ValueError("Scores must be integers 0, 1, or 2")
        if not isinstance(row.get("critical_errors"), list) or any(not isinstance(x, str) for x in row["critical_errors"]):
            raise ValueError("critical_errors must be a list of descriptions")
        if not isinstance(row.get("rationale"), str) or not row["rationale"].strip():
            raise ValueError("Ratings require evidence in rationale")


def summarize(rows, key):
    groups = defaultdict(list)
    for row in rows:
        source = key[row["candidate"]]
        groups[f'{source["language"]}-{source["arm"]}'].append(row)
    result = {}
    for group, members in sorted(groups.items()):
        scores = [score for row in members for score in row["requirement_scores"]]
        result[group] = {
            "cases": len(members),
            "complete_cases": sum(all(s == 2 for s in row["requirement_scores"]) and not row["critical_errors"] for row in members),
            "requirements_fully_preserved": sum(s == 2 for s in scores),
            "requirements_total": len(scores),
            "critical_cases": sum(bool(row["critical_errors"]) for row in members),
            "mean_quality_0_to_2": {metric: round(sum(row["metrics"][metric] for row in members) / len(members), 3) for metric in METRICS},
        }
    return result


def validate_binding(packet, key, directory, cases):
    """Reject ratings when their blinded inputs no longer match the raw run."""
    expected = {case['id']: case for case in cases}
    if len(expected) != len(cases):
        raise ValueError('Duplicate case IDs')
    sources = {}
    for language in ('en', 'vi'):
        ids = [c['id'] for c in cases if c['language'] == language]
        for arm in ('baseline', 'guided'):
            responses = check_responses(read(directory / f'{arm}-{language}.json'), ids)
            sources.update({(arm, ident): response for ident, response in responses.items()})
    labels = [row['candidate'] for row in packet]
    if len(labels) != len(set(labels)) or set(labels) != set(key):
        raise ValueError('Blinded candidate/key mismatch')
    seen = set()
    for row in packet:
        source = key[row['candidate']]
        ident, arm = source['id'], source['arm']
        case = expected.get(ident)
        if case is None or (arm, ident) in seen:
            raise ValueError('Invalid or repeated source mapping')
        seen.add((arm, ident))
        if any(source[field] != case[field] for field in ('language', 'split')):
            raise ValueError('Source metadata changed after blinding')
        if row['prompt'] != case['prompt'] or row['requirements'] != case['requirements']:
            raise ValueError('Prompt or requirements changed after blinding')
        if row['response'] != sources.get((arm, ident)):
            raise ValueError('Raw response changed after blinding')
    if seen != set(sources):
        raise ValueError('Incomplete blinded run')


def prepare(directory):
    cases = read(ROOT / "evaluation/cases.json")
    records = []
    for language in ("en", "vi"):
        selected = [case for case in cases if case["language"] == language]
        for arm in ("baseline", "guided"):
            responses = check_responses(read(directory / f"{arm}-{language}.json"), [case["id"] for case in selected])
            for case in selected:
                records.append({**case, "arm": arm, "response": responses[case["id"]]})
    random.Random(20261203).shuffle(records)
    packet, key = [], {}
    for index, row in enumerate(records):
        candidate = f"C{index + 1:03d}"
        packet.append({k: row[k] for k in ("prompt", "response", "requirements")} | {"candidate": candidate})
        key[candidate] = {k: row[k] for k in ("id", "arm", "language", "split")}
        key[candidate]["response_sha256"] = hashlib.sha256(row["response"].encode()).hexdigest()
    if any(directory.glob('ratings-*.json')):
        existing = directory / 'blind-packet.json'
        existing_key = directory / 'blind-key.json'
        if not existing.is_file() or not existing_key.is_file() or read(existing) != packet or read(existing_key) != key:
            raise ValueError('Ratings already exist for different inputs. Preserve this run and use a new results directory.')
    write(directory / "blind-packet.json", packet)
    write(directory / "blind-key.json", key)
    for language in ("en", "vi"):
        write(directory / f"blind-{language}.json", [row for row in packet if key[row["candidate"]]["language"] == language])
    print(f"Prepared {len(packet)} blinded responses")


def score(directory):
    packet = read(directory / "blind-packet.json")
    key = read(directory / "blind-key.json")
    validate_binding(packet, key, directory, read(ROOT / 'evaluation/cases.json'))
    rows = read(directory / "ratings-en.json") + read(directory / "ratings-vi.json")
    check_ratings(rows, packet)
    report = {"all": summarize(rows, key)}
    for split in ("development", "holdout"):
        report[split] = summarize([row for row in rows if key[row["candidate"]]["split"] == split], key)
    for row in packet:
        if hashlib.sha256(row["response"].encode()).hexdigest() != key[row["candidate"]]["response_sha256"]:
            raise ValueError("Response changed after blinding")
    report["token_counts"] = token_counts(packet, key)
    write(directory / "summary.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))


def token_counts(packet, key):
    try:
        import tiktoken
    except ImportError:
        return {"status": "not_measured", "reason": "Install the pinned tiktoken development dependency."}
    try:
        encoding = tiktoken.get_encoding("o200k_base")
    except (OSError, ValueError) as error:
        return {'status': 'not_measured', 'reason': f'Tokenizer resource unavailable: {type(error).__name__}'}
    totals = defaultdict(int)
    for row in packet:
        source = key[row["candidate"]]
        totals[f'{source["language"]}-{source["arm"]}'] += len(encoding.encode(row["response"]))
    skills = {}
    for name in ("asd-ste100", "asd-stv100"):
        base = ROOT / "skills" / name
        skills[name] = {
            "entrypoint_tokens": len(encoding.encode((base / "SKILL.md").read_text())),
            "all_reference_tokens": sum(len(encoding.encode(p.read_text())) for p in (base / "references").glob("*.md")),
        }
    return {"status": "measured", "tokenizer": f"tiktoken {tiktoken.__version__}", "encoding": "o200k_base",
            "scope": "Text token counts, not actual model billing; excludes chat wrappers and hidden reasoning.",
            "response_totals": dict(sorted(totals.items())), "skill_context": skills}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "score"))
    parser.add_argument("--results", type=Path, default=ROOT / "evaluation/results")
    args = parser.parse_args()
    {"prepare": prepare, "score": score}[args.command](args.results)


if __name__ == "__main__":
    main()
