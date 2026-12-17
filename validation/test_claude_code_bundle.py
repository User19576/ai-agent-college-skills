"""Structural checker tests with synthetic files, not agent/workflow tests."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

try:
    from check_claude_code_bundle import check_bundle
except ModuleNotFoundError:
    check_bundle = None


class BundleChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.put('LICENSE', 'MIT fixture terms\n')
        self.put('skills/academic-assignment-support/references/standing-ai-use-rules.md', '> Test quoted policy.\n')
        self.put('.claude-plugin/marketplace.json', json.dumps({
            'name': 'user19576-college-skills', 'owner': {'name': 'User19576'},
            'plugins': [{'name': 'college-skills', 'source': './claude-code-skills'}]}))
        self.put('claude-code-skills/.claude-plugin/plugin.json', json.dumps({
            'name': 'college-skills', 'version': '0.1.0', 'description': 'Synthetic fixture',
            'author': {'name': 'User19576'}, 'license': 'MIT',
            'repository': 'https://github.com/User19576/ai-agent-college-skills'}))
        self.put('claude-code-skills/LICENSE', 'MIT fixture terms\n')
        self.put('claude-code-skills/README.md', '# Synthetic fixture\n')
        names = ['academic-assignment-support', 'assessment-evidence-audit',
                 'assignment-export-verification', 'completed-assignment-cleanup']
        for name in names:
            mode = 'disable-model-invocation: true\n' if name == 'completed-assignment-cleanup' else ''
            resources = ('Read support files relative to `${CLAUDE_SKILL_DIR}`.\n'
                         if name != 'completed-assignment-cleanup' else '')
            self.put(f'claude-code-skills/skills/{name}/SKILL.md',
                     f'---\nname: {name}\ndescription: "Use when testing fixtures."\nlicense: MIT\n{mode}---\n\n# Fixture\n{resources}')
        self.put('claude-code-skills/skills/academic-assignment-support/references/standing-ai-use-rules.md', '> Test quoted policy.\n')
        self.put('claude-code-skills/skills/academic-assignment-support/templates/AI-DISCLAIMER.md', '# Template\n')
        self.put('claude-code-skills/skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md', '# Reference\n')
        self.put('claude-code-skills/skills/assignment-export-verification/references/document-inspection.md', '# Reference\n')

    def put(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def check(self, scope='all'):
        self.assertIsNotNone(check_bundle, 'Structural checker not implemented')
        assert check_bundle is not None
        return check_bundle(self.root, scope)

    def test_complete_fixture_passes(self):
        self.assertEqual(self.check(), [])

    def test_missing_manifest_rejected(self):
        (self.root / 'claude-code-skills/.claude-plugin/plugin.json').unlink()
        self.assertTrue(any('plugin.json' in x for x in self.check()))

    def test_missing_catalog_rejected(self):
        (self.root / '.claude-plugin/marketplace.json').unlink()
        self.assertTrue(any('marketplace.json' in x for x in self.check()))

    def test_wrong_catalog_source_rejected(self):
        p = self.root / '.claude-plugin/marketplace.json'
        data = json.loads(p.read_text()); data['plugins'][0]['source'] = '../other'
        self.put(str(p.relative_to(self.root)), json.dumps(data))
        self.assertTrue(any('source' in x for x in self.check()))

    def test_executable_components_and_permissions_rejected(self):
        for field in ['hooks', 'mcpServers', 'lspServers', 'permissions']:
            with self.subTest(field=field):
                p = self.root / 'claude-code-skills/.claude-plugin/plugin.json'
                data = json.loads(p.read_text()); data[field] = {}
                self.put(str(p.relative_to(self.root)), json.dumps(data))
                self.assertTrue(any(field in x for x in self.check()))
                del data[field]; self.put(str(p.relative_to(self.root)), json.dumps(data))
        self.put('claude-code-skills/hooks/hooks.json', '{}')
        self.assertTrue(any('unexpected' in x for x in self.check()))

    def test_missing_support_rejected(self):
        (self.root / 'claude-code-skills/skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md').unlink()
        self.assertTrue(any('filesystem-and-share' in x for x in self.check()))

    def test_catalog_cannot_inject_executable_components(self):
        path = self.root / '.claude-plugin/marketplace.json'
        data = json.loads(path.read_text())
        data['plugins'][0]['hooks'] = {'SessionStart': []}
        self.put(str(path.relative_to(self.root)), json.dumps(data))
        self.assertTrue(any('hooks' in x for x in self.check()))

    def test_manifest_dependencies_rejected(self):
        path = self.root / 'claude-code-skills/.claude-plugin/plugin.json'
        original = json.loads(path.read_text())
        for value in (['unreviewed-plugin'], [], None):
            with self.subTest(value=value):
                self.put(str(path.relative_to(self.root)),
                         json.dumps({**original, 'dependencies': value}))
                self.assertTrue(any('dependencies' in x for x in self.check()))

    def test_catalog_dependencies_rejected(self):
        path = self.root / '.claude-plugin/marketplace.json'
        original = json.loads(path.read_text())
        for value in (['unreviewed-plugin'], [], None):
            with self.subTest(value=value):
                data = {**original, 'plugins': [
                    {**original['plugins'][0], 'dependencies': value}]}
                self.put(str(path.relative_to(self.root)), json.dumps(data))
                self.assertTrue(any('dependencies' in x for x in self.check()))

    def test_wrong_sibling_namespace_rejected(self):
        path = self.root / 'claude-code-skills/skills/assessment-evidence-audit/SKILL.md'
        original = path.read_text()
        for name in ('academic-assignment-support', 'assessment-evidence-audit',
                     'assignment-export-verification', 'completed-assignment-cleanup'):
            with self.subTest(name=name):
                self.put(str(path.relative_to(self.root)), original +
                         f'Use `Skill` with `wrong-plugin:{name}`.\n')
                self.assertTrue(any('sibling skill namespace' in x for x in self.check()))

    def test_unqualified_sibling_rejected(self):
        path = self.root / 'claude-code-skills/skills/assessment-evidence-audit/SKILL.md'
        original = path.read_text()
        for target in ('academic-assignment-support', '/academic-assignment-support'):
            with self.subTest(target=target):
                self.put(str(path.relative_to(self.root)), original +
                         f'Invoke `{target}`.\n')
                self.assertTrue(any('sibling skill namespace' in x for x in self.check()))

    def test_unknown_bundled_sibling_rejected(self):
        path = self.root / 'claude-code-skills/skills/assessment-evidence-audit/SKILL.md'
        self.put(str(path.relative_to(self.root)), path.read_text() +
                 'Use `Skill` with `college-skills:not-a-bundled-skill`.\n')
        self.assertTrue(any('unknown bundled skill' in x for x in self.check()))

    def test_missing_installed_resource_base_rejected(self):
        for name in ('academic-assignment-support', 'assessment-evidence-audit',
                     'assignment-export-verification'):
            with self.subTest(name=name):
                path = self.root / f'claude-code-skills/skills/{name}/SKILL.md'
                original = path.read_text()
                self.put(str(path.relative_to(self.root)),
                         original.replace('${CLAUDE_SKILL_DIR}', 'the coursework CWD'))
                errors = self.check(name)
                self.assertTrue(any('installed resource base' in x for x in errors))
                self.put(str(path.relative_to(self.root)), original)

    def test_valid_sibling_and_unrelated_colon_token_pass(self):
        path = self.root / 'claude-code-skills/skills/assessment-evidence-audit/SKILL.md'
        self.put(str(path.relative_to(self.root)), path.read_text() +
                 'Use `Skill` with `college-skills:academic-assignment-support`.\n'
                 'An unrelated label is `zone:utc`.\n')
        self.assertEqual(self.check(), [])

    def test_escaped_link_rejected(self):
        self.put('claude-code-skills/skills/assessment-evidence-audit/SKILL.md',
                 '---\nname: assessment-evidence-audit\nlicense: MIT\ndescription: "Use when testing."\n---\n[escape](../../../LICENSE)\n')
        self.assertTrue(any('resource link' in x for x in self.check()))

    def test_literal_link_syntax_not_an_asset(self):
        path = self.root / 'claude-code-skills/skills/assignment-export-verification/SKILL.md'
        self.put(str(path.relative_to(self.root)), path.read_text() + '\nExplain `![...](...)` syntax.\n')
        self.assertEqual(self.check(), [])

    def test_changed_quoted_policy_rejected(self):
        self.put('claude-code-skills/skills/academic-assignment-support/references/standing-ai-use-rules.md', '> Changed policy.\n')
        self.assertTrue(any('policy quotation' in x for x in self.check()))

    def test_changed_license_rejected(self):
        self.put('claude-code-skills/LICENSE', 'Different terms\n')
        self.assertTrue(any('MIT' in x for x in self.check()))

    def test_private_path_rejected(self):
        self.put('claude-code-skills/README.md', 'Read /home/example/private/file\n')
        self.assertTrue(any('private path' in x for x in self.check()))

    def test_wrong_cleanup_mode_rejected(self):
        p = self.root / 'claude-code-skills/skills/completed-assignment-cleanup/SKILL.md'
        self.put(str(p.relative_to(self.root)), p.read_text().replace('disable-model-invocation: true', 'disable-model-invocation: false'))
        self.assertTrue(any('manual invocation' in x for x in self.check()))

    def test_unapproved_tool_grant_rejected(self):
        p = self.root / 'claude-code-skills/skills/academic-assignment-support/SKILL.md'
        self.put(str(p.relative_to(self.root)), p.read_text().replace('license: MIT', 'license: MIT\nallowed-tools: Bash'))
        self.assertTrue(any('allowed-tools' in x for x in self.check()))

    def test_old_tool_instruction_rejected(self):
        self.put('claude-code-skills/skills/assessment-evidence-audit/references/filesystem-and-share-evidence.md', 'Use `vision_analyze` to inspect evidence.\n')
        self.assertTrue(any('foreign tool' in x for x in self.check()))

    def test_checker_cli_independent_of_cwd(self):
        script = Path(__file__).with_name('check_claude_code_bundle.py').resolve()
        self.assertTrue(script.is_file(), 'Structural checker not implemented')
        self.put('validation/check_claude_code_bundle.py', script.read_text())
        elsewhere = self.root / 'empty-cwd'
        elsewhere.mkdir()
        result = subprocess.run([sys.executable, str(self.root / 'validation/check_claude_code_bundle.py'),
                                 '--scope', 'package'], cwd=elsewhere, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('PASS: package structural contract', result.stdout)
        self.assertNotIn('Traceback', result.stderr)
        self.assertNotIn(str(self.root), result.stdout)


if __name__ == '__main__':
    unittest.main()
