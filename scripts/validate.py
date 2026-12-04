"""Validate portable skill packages and local Markdown references."""
from pathlib import Path
import argparse
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml


def validate_skill(path):
    path = Path(path).resolve()
    errors = []
    entry = path / "SKILL.md"
    if not entry.is_file():
        return ["Missing SKILL.md"]
    text = entry.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if len(parts) != 3 or parts[0].strip():
        return ["Invalid YAML frontmatter delimiters"]
    try:
        metadata = yaml.safe_load(parts[1])
    except yaml.YAMLError as error:
        return [f"Invalid YAML: {error}"]
    if not isinstance(metadata, dict):
        return ["Frontmatter must be a mapping"]
    permitted = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
    errors.extend(f"Unsupported field: {key}" for key in metadata.keys() - permitted)
    name = metadata.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("Invalid name")
    if name != path.name:
        errors.append("Name must match directory")
    description = metadata.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        errors.append("Invalid description")
    for key in ("license", "allowed-tools"):
        if key in metadata and not isinstance(metadata[key], str):
            errors.append(f"{key} must be a string")
    compatibility = metadata.get("compatibility")
    if compatibility is not None and (not isinstance(compatibility, str) or not 1 <= len(compatibility) <= 500):
        errors.append("Invalid compatibility")
    extra = metadata.get("metadata", {})
    if not isinstance(extra, dict) or any(not isinstance(k, str) or not isinstance(v, str) for k, v in extra.items()):
        errors.append("metadata must map strings to strings")
    if not parts[2].strip():
        errors.append("Empty skill body")
    if len(text.splitlines()) >= 500:
        errors.append("Project limit: entrypoint must stay below 500 lines")
    for required in ("LICENSE", "NOTICE.md"):
        if not (path / required).is_file():
            errors.append(f"Missing package {required}")
    for file in path.rglob("*"):
        if file.is_symlink():
            errors.append(f"Package symlink is not self-contained: {file.relative_to(path)}")
        if not file.is_file() or file.suffix != ".md":
            continue
        content = file.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", content):
            target = target.strip("<>")
            if urlsplit(target).scheme or target.startswith("#"):
                continue
            relative = unquote(target.split("#", 1)[0])
            resolved = (file.parent / relative).resolve()
            if not resolved.is_relative_to(path):
                errors.append(f"Reference escapes package: {target}")
            elif not resolved.is_file():
                errors.append(f"Missing reference: {target} from {file.relative_to(path)}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    paths = args.paths or sorted((root / "skills").iterdir())
    failed = False
    for path in paths:
        errors = validate_skill(path)
        print(f"{path.name}: " + ("PASS" if not errors else "; ".join(errors)))
        failed |= bool(errors)
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
