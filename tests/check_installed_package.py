#!/usr/bin/env python3
"""Installed-session acceptance for the rule routers.

Installs this checkout as a local ACR package into a throwaway project for claude-code, codex and
antigravity (sharedSkills on), realizes it, and checks what an installed session actually reads:

  - `acr realize` and `acr check` succeed for all three adapters
  - the realized AGENTS.md stays within the Antigravity limit the publish rehearsal enforces
  - every rule's full contract, skills/hub-reference/rules/<rule>.md, is realized under each
    adapter's skill directory, identical to the source once ACR's path rewrite is undone
  - every hub-reference/rules path that AGENTS.md names resolves to a realized file, and each rule's
    Required Read path appears there

Usage:
    check_installed_package.py --acr PATH_TO_ACR [--package DIR]

Output: one line per failed check on stderr, then a summary line on stdout.
Exit 0 when every check passes, 1 when any check fails, 2 when acr itself cannot run.
Side effects: creates and removes a temporary directory; never writes inside the package.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

AGENTS_MD_LIMIT = 24_000
SKILL_DIRS = (".claude/skills", ".codex/skills", ".agents/skills")
REFERENCE_SKILL = "acr__jbaruch__hubitat-dev__hub-reference"


# ACR rewrites package-root paths (skills/<id>/...) to the installed skill directory.
INSTALLED_PATH = re.compile(r"\.(?:claude|codex|agents)/skills/acr__jbaruch__hubitat-dev__([\w-]+)/")


def unrewrite(text: str) -> str:
    return INSTALLED_PATH.sub(lambda m: f"skills/{m.group(1)}/", text)


def run(acr: str, project: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([acr, *args], cwd=project, capture_output=True, text=True)


def check(package: Path, project: Path, acr: str) -> list:
    failures = []
    subprocess.run(["git", "init", "-q"], cwd=project, check=True)
    init = run(acr, project, "init", "--agent", "claude-code", "--agent", "codex", "--agent",
               "antigravity", "--freshness", "none", "--non-interactive")
    if init.returncode != 0:
        return [f"acr init failed: {(init.stderr or init.stdout).strip()[:500]}"]
    # Antigravity realizes skills only through the shared skill surface.
    with (project / "agents.yaml").open("a") as manifest:
        manifest.write("sharedSkills: true\n")
    for args in (("install", str(package), "--non-interactive"), ("realize",), ("check",)):
        result = run(acr, project, *args)
        if result.returncode != 0:
            failures.append(f"acr {args[0]} failed: {(result.stderr or result.stdout).strip()[:500]}")
            return failures

    agents_md = project / "AGENTS.md"
    text = agents_md.read_text()
    size = len(text.encode())
    if size > AGENTS_MD_LIMIT:
        failures.append(f"AGENTS.md is {size} bytes; limit {AGENTS_MD_LIMIT}")

    rules = sorted(p.stem for p in (package / "rules").glob("*.md"))
    for rule in rules:
        source_path = package / "skills/hub-reference/rules" / f"{rule}.md"
        if not source_path.is_file():
            failures.append(f"rules/{rule}.md has no full contract at {source_path.relative_to(package)}")
            continue
        source = source_path.read_bytes()
        for skill_dir in SKILL_DIRS:
            realized = project / skill_dir / REFERENCE_SKILL / "rules" / f"{rule}.md"
            if not realized.is_file():
                failures.append(f"missing {realized.relative_to(project)}")
            elif unrewrite(realized.read_text()) != source.decode():
                failures.append(f"{realized.relative_to(project)} differs from the package source")
        if not re.search(rf"[\w./-]*{REFERENCE_SKILL}/rules/{re.escape(rule)}\.md", text):
            failures.append(f"AGENTS.md has no Required Read path for {rule}")

    for path in sorted(set(re.findall(rf"[\w./-]*{REFERENCE_SKILL}/rules/[\w-]+\.md", text))):
        if not (project / path).is_file():
            failures.append(f"AGENTS.md names {path}, which does not resolve")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Installed-session acceptance for the rule routers.")
    parser.add_argument("--acr", required=True, help="path to the acr binary")
    parser.add_argument("--package", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()
    package = Path(args.package).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            failures = check(package, Path(tmp), args.acr)
        except FileNotFoundError as e:
            print(f"cannot run acr or git: {e}", file=sys.stderr)
            return 2
    for failure in failures:
        print(failure, file=sys.stderr)
    print(f"installed-package acceptance: {'FAIL' if failures else 'OK'} ({len(failures)} failure(s))")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
