"""Check this collection's pinned bundle contract, not agent behavior or full YAML.

Use Claude Code's strict validator separately for YAML and upstream schema checks.
No network calls, shell execution, writes, or dependency installation occur here.
"""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

SKILLS = (
    'academic-assignment-support', 'assessment-evidence-audit',
    'assignment-export-verification', 'completed-assignment-cleanup',
)
RESOURCES = {
    'academic-assignment-support': ('references/standing-ai-use-rules.md', 'templates/AI-DISCLAIMER.md'),
    'assessment-evidence-audit': ('references/filesystem-and-share-evidence.md',),
    'assignment-export-verification': ('references/document-inspection.md',),
    'completed-assignment-cleanup': (),
}
PACKAGE_FILES = {'.claude-plugin/plugin.json', 'README.md', 'LICENSE'}
FORBIDDEN_COMPONENTS = (
    'hooks', 'mcpServers', 'lspServers', 'permissions', 'agents', 'commands',
    'skills', 'dependencies',
)
FOREIGN_TOOLS = re.compile(r'\b(?:read_file|search_files|vision_analyze|skill_view|web_extract|web_search|write_file)\b')
PRIVATE_PATH = re.compile(r'/home/[^/\s]+/|/Users/[^/\s]+/|[A-Za-z]:\\Users\\[^\\\s]+\\')


def check_bundle(repo_root: Path, scope: str = 'all') -> list[str]:
    """Return repo-relative diagnostics for the chosen structural scope."""
    if scope not in ('package', 'all', *SKILLS):
        raise ValueError(f'Unknown scope: {scope}')
    repo_root = Path(repo_root).resolve()
    bundle = repo_root / 'claude-code-skills'
    errors = []

    def label(path):
        return str(path.relative_to(repo_root))

    def text(path):
        if path.is_symlink():
            errors.append(f'{label(path)}: symlink not allowed')
            return ''
        try:
            return path.read_text(encoding='utf-8')
        except (OSError, UnicodeError) as exc:
            errors.append(f'{label(path)}: missing or unreadable ({type(exc).__name__})')
            return ''

    def document(path):
        value = text(path)
        try:
            parsed = json.loads(value)
            if not isinstance(parsed, dict):
                raise ValueError('object required')
            return parsed
        except (ValueError, TypeError):
            errors.append(f'{label(path)}: invalid JSON object')
            return {}

    if scope in ('package', 'all'):
        manifest = document(bundle / '.claude-plugin/plugin.json')
        for field, expected in [('name', 'college-skills'), ('version', '0.1.0'), ('license', 'MIT')]:
            if manifest.get(field) != expected:
                errors.append(f'plugin.json: {field} must be {expected}')
        for field in FORBIDDEN_COMPONENTS:
            if field in manifest:
                errors.append(f'plugin.json: {field} is not allowed in this skills-only package')
        catalog = document(repo_root / '.claude-plugin/marketplace.json')
        if catalog.get('name') != 'user19576-college-skills':
            errors.append('marketplace.json: wrong marketplace name')
        entries = catalog.get('plugins')
        if not isinstance(entries, list) or len(entries) != 1 or not isinstance(entries[0], dict):
            errors.append('marketplace.json: exactly one plugin entry required')
        elif entries[0].get('name') != 'college-skills' or entries[0].get('source') != './claude-code-skills':
            errors.append('marketplace.json: plugin name/source mismatch')
        if isinstance(entries, list):
            for entry in entries:
                if isinstance(entry, dict):
                    for field in FORBIDDEN_COMPONENTS:
                        if field in entry:
                            errors.append(f'marketplace.json: {field} cannot extend this skills-only package')
        if text(bundle / 'LICENSE') != text(repo_root / 'LICENSE'):
            errors.append('claude-code-skills/LICENSE: complete MIT terms differ from root')
        text(bundle / 'README.md')
        # Only the planned documentation/license/skills files may ship in this plugin.
        allowed = PACKAGE_FILES | {
            f'skills/{name}/{rel}' for name in SKILLS for rel in ('SKILL.md', *RESOURCES[name])
        }
        for path in sorted(bundle.rglob('*')):
            if path.is_file() or path.is_symlink():
                if path.relative_to(bundle).as_posix() not in allowed:
                    errors.append(f'{label(path)}: unexpected package file')
                if path.is_symlink():
                    errors.append(f'{label(path)}: symlink not allowed')
                elif path.suffix in ('.md', '.json'):
                    if PRIVATE_PATH.search(text(path)):
                        errors.append(f'{label(path)}: private path')

    names = SKILLS if scope == 'all' else ((scope,) if scope in SKILLS else ())
    for name in names:
        folder = bundle / 'skills' / name
        skill = folder / 'SKILL.md'
        body = text(skill)
        front = re.match(r'\A---\r?\n(.*?)\r?\n---\r?\n(.+)', body, re.S)
        if not front:
            errors.append(f'{label(skill)}: frontmatter/body missing')
        else:
            header = front.group(1)
            for field, expected in [('name', name), ('license', 'MIT')]:
                if not re.search(rf'^{field}:\s*[\"\x27]?{re.escape(expected)}[\"\x27]?\s*$', header, re.M):
                    errors.append(f'{label(skill)}: {field} mismatch')
            if not re.search(r'^description:\s*[\"\x27]?Use when\b', header, re.M):
                errors.append(f'{label(skill)}: triggering description missing')
            manual = bool(re.search(r'^disable-model-invocation:\s*true\s*$', header, re.M))
            if manual != (name == 'completed-assignment-cleanup'):
                errors.append(f'{label(skill)}: manual invocation mode mismatch')
            for field in ('allowed-tools', 'disallowed-tools', 'hooks', 'model', 'context', 'agent', 'shell'):
                if re.search(rf'^{field}:', header, re.M):
                    errors.append(f'{label(skill)}: {field} is not allowed')
        instructions = front.group(2) if front else ''
        if RESOURCES[name] and '${CLAUDE_SKILL_DIR}' not in instructions:
            errors.append(f'{label(skill)}: installed resource base ${{CLAUDE_SKILL_DIR}} missing')
        for rel in RESOURCES[name]:
            text(folder / rel)
        for path in sorted(folder.rglob('*.md')):
            value = text(path)
            if FOREIGN_TOOLS.search(value):
                errors.append(f'{label(path)}: foreign tool instruction/name')
            if PRIVATE_PATH.search(value):
                errors.append(f'{label(path)}: private path')
            # Check this bundle's explicit inline skill IDs, not arbitrary prose.
            for reference in re.findall(r'`(/?[A-Za-z0-9_-]+(?::[A-Za-z0-9_-]+)?)`', value):
                target = reference.lstrip('/')
                if ':' in target:
                    namespace, sibling = target.split(':', 1)
                    if namespace == 'college-skills' and sibling not in SKILLS:
                        errors.append(f'{label(path)}: unknown bundled skill {reference}')
                    elif sibling in SKILLS and namespace != 'college-skills':
                        errors.append(f'{label(path)}: invalid sibling skill namespace {reference}')
                elif target in SKILLS:
                    errors.append(f'{label(path)}: missing sibling skill namespace for {reference}')
            navigable = re.sub(r'(?s)```.*?```|`[^`\n]*`', '', value)
            for target in re.findall(r'!?\[[^\]]*\]\(([^\s)]+)(?:\s+[^)]*)?\)', navigable):
                if urlsplit(target).scheme or target.startswith('#'):
                    continue
                resolved = (path.parent / unquote(target.split('#', 1)[0])).resolve()
                if not resolved.is_relative_to(folder.resolve()) or not resolved.is_file():
                    errors.append(f'{label(path)}: invalid resource link {target}')
        if name == 'academic-assignment-support':
            rel = 'references/standing-ai-use-rules.md'
            original = text(repo_root / 'skills' / name / rel)
            copied = text(folder / rel)
            quote = lambda s: '\n'.join(line for line in s.splitlines() if line.startswith('>'))
            if not quote(original) or quote(original) != quote(copied):
                errors.append(f'{label(folder / rel)}: policy quotation differs')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scope', choices=('package', *SKILLS, 'all'), default='all')
    args = parser.parse_args()
    errors = check_bundle(Path(__file__).resolve().parents[1], args.scope)
    if errors:
        print('\n'.join(errors))
        return 1
    print(f'PASS: {args.scope} structural contract (not runtime qualification)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
