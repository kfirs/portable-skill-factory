#!/usr/bin/env python3
"""Read-only conventional-path bootstrap inventory; never install or run commands."""
import argparse
import hashlib
import json
from itertools import islice
from pathlib import Path
import re

CLIENTS = {"codex": ".agents/skills", "cursor": ".cursor/skills", "claude": ".claude/skills"}
INTENTS = ("orientation", "index", "design", "risk", "concept", "performance")
MAX_BYTES = 65536
MAX_SKILLS = 256
NAME = re.compile(r"[a-z][a-z0-9-]{0,63}")


def path_status(root, relative):
    path = root
    for part in Path(relative).parts:
        path = path / part
        if path.is_symlink():
            return "symlink-uninspected"
    if path.is_file():
        return "file"
    if path.is_dir():
        return "directory"
    return "missing" if not path.exists() else "unsupported"


def skill_inventory(root, relative, scope):
    state = path_status(root, relative)
    if state != "directory":
        return [], state
    directory = root / relative
    records = []
    try:
        entries = sorted(islice(directory.iterdir(), MAX_SKILLS + 1), key=lambda p: p.name)
    except OSError:
        return [], "unavailable"
    if len(entries) > MAX_SKILLS:
        return [], "limit"
    for entry in entries:
        if entry.is_symlink():
            records.append({"scope": scope, "package": entry.name, "state": "symlink-uninspected"})
            continue
        if not entry.is_dir():
            continue
        file = entry / "SKILL.md"
        record = {"scope": scope, "package": entry.name}
        try:
            if file.is_symlink() or not file.is_file() or file.stat().st_size > MAX_BYTES:
                raise ValueError("uninspected")
            with file.open("rb") as inp:
                data = inp.read(MAX_BYTES + 1)
            if len(data) > MAX_BYTES:
                raise ValueError("limit")
            lines = data.decode("utf-8").splitlines()
            if not lines or lines[0] != "---" or "---" not in lines[1:]:
                raise ValueError("frontmatter")
            header = lines[1:lines.index("---", 1)]
            # Recognize only simple, explicit top-level YAML keys. A malformed
            # second name (or quoted duplicate) must not disappear from the count.
            # Complex YAML is outside this read-only inventory's parser.
            names = []
            for line in header:
                if not line.strip() or line.lstrip().startswith("#") or line[0].isspace():
                    continue
                field = re.fullmatch(r"""(?:([A-Za-z0-9_-]+)|'([A-Za-z0-9_-]+)'|"([A-Za-z0-9_-]+)")[ \t]*:[ \t]*(.*)""", line)
                if not field:
                    raise ValueError("unsupported-frontmatter")
                key = next(x for x in field.groups()[:3] if x is not None)
                if key == "name":
                    names.append(field.group(4))
            if len(names) != 1:
                raise ValueError("name")
            value = names[0].strip()
            if value.startswith(("'", '"')):
                if len(value) < 2 or value[-1] != value[0]:
                    raise ValueError("name")
                value = value[1:-1]
            if not NAME.fullmatch(value):
                raise ValueError("name")
            record.update(name=value, state="observed", skill_md_sha256=hashlib.sha256(data).hexdigest())
        except (OSError, UnicodeError, ValueError):
            record["state"] = "invalid-or-uninspected"
        records.append(record)
    # Skill content and names only, never report body text or credential material.
    return records, "observed"


def inspect(repo, clients, intents, home=None):
    repo = Path(repo).resolve(strict=True)
    if not repo.is_dir():
        raise ValueError("repo must be directory")
    if home is not None:
        home = Path(home).resolve(strict=True)
        if not home.is_dir():
            raise ValueError("home must be directory")
    observed = {path: path_status(repo, path) for path in (
        "AGENTS.md", "CLAUDE.md", ".cursor/rules", "README.md", "agents-output/capabilities/index.md",
        "agents-output/repository-index", ".repo-index.toml", "scripts/generate_index.py",
        ".github/pull_request_template.md", ".githooks/pre-commit")}
    selected = {"okf-capabilities"} if "orientation" in intents else set()
    if "performance" in intents:
        selected.add("performance-journey-validation")
    if "index" in intents and not any(observed[x] != "missing" for x in (
        "agents-output/repository-index", ".repo-index.toml", "scripts/generate_index.py")):
        selected.add("repo-index-factory")
    result = {
        "mode": "read-only inventory; review existing project instructions and custom locations",
        "observed_project_paths": observed,
        "selected_shared_candidates": sorted(selected),
        "project_templates": {
            name: "review real project evidence and existing specialization before adapting"
            for name in ("design", "risk", "concept") if name in intents
        },
        "index": ("reuse-or-review-partial" if any(observed[x] != "missing" for x in (
            "agents-output/repository-index", ".repo-index.toml", "scripts/generate_index.py"))
            else "only delegate factory if warranted by scope and real project structure"),
        "clients": {},
        "writes": [],
        "discovery": "static paths only; invoke actual client to verify",
    }
    for client in sorted(set(clients)):
        relative = CLIENTS[client]
        local, local_state = skill_inventory(repo, relative, "project")
        personal, personal_state = (skill_inventory(home, relative, "user") if home else ([], "unverified"))
        skills = local + personal
        decisions = {}
        for name in sorted(selected):
            matches = [x for x in skills if x.get("name") == name]
            uncertain = (local_state not in {"observed", "missing"}
                         or personal_state not in {"observed", "missing"}
                         or any(x["state"] != "observed" for x in skills))
            collision = any(x["package"] == name and x.get("name") != name for x in skills)
            if collision:
                decision = "review-package-name-conflict; preserve"
            elif len(matches) > 1:
                decision = "review-duplicate-or-specialization; preserve"
            elif uncertain:
                decision = "inspect-unverified-scope-before-install; preserve"
            elif len(matches) == 1:
                decision = "reuse; verify full package and actual invocation"
            else:
                decision = "missing-conventional-copy; install only within explicit scope"
            decisions[name] = decision
        result["clients"][client] = {
            "project_scope": local_state, "user_scope": personal_state,
            "skills": skills, "decisions": decisions,
        }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--client", action="append", choices=CLIENTS, required=True)
    parser.add_argument("--intent", action="append", choices=INTENTS, required=True)
    parser.add_argument("--home", type=Path, help="Explicit authorized directory to inspect known user skill metadata")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.repo, args.client, args.intent, args.home), indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Inventory unavailable: {type(exc).__name__}\n")


if __name__ == "__main__":
    main()
