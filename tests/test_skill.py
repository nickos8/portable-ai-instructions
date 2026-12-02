"""Static skill checks; no AI invocation. Requires PyYAML."""
import json,re,unittest
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
VERSION=json.loads((ROOT/'tests/CONTRACT.json').read_text())['version']
class Skill(unittest.TestCase):
    def setUp(self):
        raw=(ROOT/'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(raw.startswith('---\n'))
        _,front,self.body=raw.split('---',2)
        self.meta=yaml.safe_load(front)
    def test_metadata(self):
        self.assertEqual(set(self.meta),{'name','description','metadata'})
        name=self.meta['name'];self.assertRegex(name,r'^[a-z0-9]+(?:-[a-z0-9]+)*$');self.assertLessEqual(len(name),64)
        self.assertEqual(name,ROOT.name)
        self.assertTrue(1<=len(self.meta['description'].strip())<=1024)
        self.assertTrue(all(isinstance(x,str) and isinstance(y,str) for x,y in self.meta['metadata'].items()))
    def test_version_alignment(self):
        self.assertEqual(self.meta['metadata']['version'],VERSION)
        for name in ['MASTER_INSTRUCTIONS.md','QUICK_START_PROMPT.md','README.md']:
            self.assertIn('Version: '+VERSION+' (proposed)',(ROOT/name).read_text())
    def test_refs(self):
        for name in ['MASTER_INSTRUCTIONS.md','QUICK_START_PROMPT.md']:
            self.assertIn(name,self.body);self.assertTrue((ROOT/name).is_file())
        for p in (ROOT/'modules').glob('*.md'): self.assertIn('modules/'+p.name,(ROOT/'MASTER_INSTRUCTIONS.md').read_text())
        self.assertEqual(len(list((ROOT/'modules').glob('*.md'))),8)
    def test_short_entrypoint(self): self.assertLess(len(self.body.splitlines()),500)
    def test_no_privilege_escalation(self):
        self.assertRegex(self.body,r'(?is)(activation|activating).*does not authorize.*installation.*(remote|Git)')
        self.assertNotIn('allowed-tools',self.meta)
    def test_missing_core(self):
        self.assertRegex(self.body,r'(?is)if .*MASTER_INSTRUCTIONS\.md.*inaccessible.*QUICK_START_PROMPT\.md')
        self.assertRegex(self.body,r'(?is)if neither is accessible,\s*disclose\b')
    def test_no_persistence_claim(self): self.assertRegex(self.body,r'(?is)do not claim persistent activation across\s+sessions')
    def test_revision_consistency(self):
        self.assertIn('same revision',self.body)
        self.assertIn('version mismatch',self.body)
    def test_truthful_confirmation(self):
        self.assertIn('actual loaded version',self.body)
        self.assertNotRegex(self.body,r'Portable AI Instructions v\d+\.\d+\.\d+ loaded')
    def test_link_vs_install(self):
        self.assertIn('link-based activation is not native installation',self.body)
        self.assertIn('Do not install or change configuration',self.body)
    def test_lazy_module(self): self.assertRegex(self.body,r'(?is)(relevant|only necessary) modules.*(needed|requires|on demand)')
    def test_already_active(self): self.assertIn('without reloading on every turn',self.body)
if __name__=='__main__':unittest.main(verbosity=2)
