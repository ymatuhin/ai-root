#!/usr/bin/env python3
"""Self-check script for ai-root rules, skills, and scripts."""

from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
MAX_AGENTS_LINES = 60
MAX_AGENTS_WORDS = 600


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        return {}
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == '---':
            end = idx
            break
    if end is None:
        return {}
    data: dict[str, str] = {}
    current_key = None
    for line in lines[1:end]:
        if re.match(r'^[A-Za-z0-9_-]+:', line):
            key, _, val = line.partition(':')
            current_key = key.strip()
            data[current_key] = val.strip().strip('"').strip("'")
        elif current_key and (line.startswith(' ') or line.startswith('\t')):
            extra = line.strip()
            data[current_key] = (data[current_key] + ' ' + extra).strip() if data[current_key] else extra
    return data


def _extract_table_skills(section_text: str) -> set[str]:
    return set(re.findall(r'^\| \[([a-z0-9-]+)\]\(\1/SKILL\.md\) \|', section_text, re.M))


def main() -> int:
    errors: list[str] = []
    notes: list[str] = []

    agents_md = ROOT / 'AGENTS.md'
    claude_md = ROOT / 'CLAUDE.md'
    agents_text = ''
    if not agents_md.is_file():
        errors.append('Missing AGENTS.md')
    else:
        agents_text = agents_md.read_text(encoding='utf-8')
        line_count = len(agents_text.splitlines())
        word_count = len(agents_text.split())
        if line_count > MAX_AGENTS_LINES:
            errors.append(f'AGENTS.md exceeds line budget: {line_count} > {MAX_AGENTS_LINES}')
        if word_count > MAX_AGENTS_WORDS:
            errors.append(f'AGENTS.md exceeds word budget: {word_count} > {MAX_AGENTS_WORDS}')
        notes.append(f'AGENTS.md budget OK ({line_count} lines, {word_count} words)')

    if not claude_md.is_symlink() or claude_md.resolve() != agents_md.resolve():
        errors.append('CLAUDE.md must be a symlink resolving to AGENTS.md')

    skills_dir = ROOT / 'skills'
    active_skills: dict[str, dict[str, str]] = {}
    for entry in sorted(skills_dir.iterdir()):
        if entry.name in {'README.md', 'CHANGELOG.md', 'LICENSE', '.DS_Store'}:
            continue
        if entry.is_symlink() and not entry.is_dir():
            errors.append(f'Broken skill symlink: {entry}')
            continue
        if not entry.is_dir():
            continue
        skill_md = entry / 'SKILL.md'
        if not skill_md.is_file():
            errors.append(f'Missing SKILL.md in {entry}')
            continue
        fm = parse_frontmatter(skill_md)
        if not fm.get('name') or not fm.get('description'):
            errors.append(f'Invalid frontmatter (missing name/description) in {skill_md}')
        active_skills[entry.name] = fm

    # Check modern-web-guidance vs call-modern-web-guidance priority
    mwg_fm = active_skills.get('modern-web-guidance', {})
    if mwg_fm.get('disable-model-invocation') != 'true':
        errors.append('skills/modern-web-guidance/SKILL.md must set disable-model-invocation: true')
    mwg_yaml = skills_dir / 'modern-web-guidance/agents/openai.yaml'
    if not mwg_yaml.is_file() or 'allow_implicit_invocation: false' not in mwg_yaml.read_text(encoding='utf-8'):
        errors.append('skills/modern-web-guidance/agents/openai.yaml must set allow_implicit_invocation: false')

    cmwg_fm = active_skills.get('call-modern-web-guidance', {})
    if cmwg_fm.get('disable-model-invocation') == 'true':
        errors.append('skills/call-modern-web-guidance/SKILL.md must remain auto-invocable')

    # Check every skill referenced in AGENTS.md ("Выбор навыков") exists
    if agents_text:
        section_match = re.search(r'## Выбор навыков(.*?)(?:\n## |\Z)', agents_text, re.S)
        if section_match:
            for ref in re.findall(r'^- `([a-z0-9-]+)` —', section_match.group(1), re.M):
                if ref not in active_skills:
                    errors.append(f'AGENTS.md references missing skill: {ref}')

    # Check skills/README.md sync, section placement, and counts
    skills_readme = skills_dir / 'README.md'
    if not skills_readme.is_file():
        errors.append('Missing skills/README.md')
    else:
        readme_text = skills_readme.read_text(encoding='utf-8')
        manual_skills = {name for name, fm in active_skills.items() if fm.get('disable-model-invocation') == 'true'}
        auto_skills = set(active_skills) - manual_skills

        auto_section = re.search(r'^### Автовызов \((\d+)\)(.*?)(?=^### |^## |\Z)', readme_text, re.M | re.S)
        manual_section = re.search(r'^### Ручные .*?\((\d+)\)(.*?)(?=^### |^## |\Z)', readme_text, re.M | re.S)
        total_match = re.search(r'^## Активные скиллы \((\d+)\)', readme_text, re.M)

        if not total_match or int(total_match.group(1)) != len(active_skills):
            errors.append(f'skills/README.md total count mismatch (expected {len(active_skills)})')
        if not auto_section or int(auto_section.group(1)) != len(auto_skills):
            errors.append(f'skills/README.md auto count mismatch (expected {len(auto_skills)})')
        if not manual_section or int(manual_section.group(1)) != len(manual_skills):
            errors.append(f'skills/README.md manual count mismatch (expected {len(manual_skills)})')

        if auto_section:
            listed_auto = _extract_table_skills(auto_section.group(2))
            if listed_auto != auto_skills:
                errors.append(
                    f'skills/README.md auto section mismatch: missing={sorted(auto_skills - listed_auto)}, '
                    f'extra={sorted(listed_auto - auto_skills)}'
                )
        if manual_section:
            listed_manual = _extract_table_skills(manual_section.group(2))
            if listed_manual != manual_skills:
                errors.append(
                    f'skills/README.md manual section mismatch: missing={sorted(manual_skills - listed_manual)}, '
                    f'extra={sorted(listed_manual - manual_skills)}'
                )
        notes.append(f'Skills catalog OK ({len(active_skills)} total: {len(auto_skills)} auto, {len(manual_skills)} manual)')

    # Check Python syntax in memory (read-only, no __pycache__ writes)
    for py_file in sorted((ROOT / 'scripts').glob('*.py')):
        try:
            compile(py_file.read_text(encoding='utf-8'), str(py_file), 'exec')
        except (SyntaxError, ValueError) as exc:
            errors.append(f'Syntax error in {py_file}: {exc}')

    # Check Codex execpolicy rules
    rules_file = ROOT / 'rules/codex/default.rules'
    codex_bin = shutil.which('codex')
    if not rules_file.is_file():
        errors.append('Missing rules/codex/default.rules')
    elif not codex_bin:
        notes.append('Codex execpolicy check skipped (codex CLI not found)')
    else:
        res = subprocess.run(
            [codex_bin, 'execpolicy', 'check', '--rules', str(rules_file), '--', 'git', 'fetch'],
            text=True,
            capture_output=True,
            check=False,
        )
        combined = (res.stdout + '\n' + res.stderr).lower()
        if res.returncode != 0 or 'allow' not in combined:
            errors.append(f'codex execpolicy check failed for git fetch: {combined.strip()}')
        else:
            notes.append('Codex execpolicy rules OK')

    for note in notes:
        print(f'OK: {note}')
    if errors:
        for err in errors:
            print(f'FAIL: {err}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
