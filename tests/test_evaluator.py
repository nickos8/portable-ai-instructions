"""Exercise scoring on synthetic harness fixtures only, never model results."""
import json, tempfile, subprocess, sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; TOOL=ROOT/'tests/behavioral_eval.py'
class Scoring(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup);self.d=Path(self.temp.name)
        self.r=subprocess.run([sys.executable,str(TOOL),'prepare','--baseline',str(ROOT),'--out',str(self.d/'eval'),'--repeats','1'],capture_output=True,text=True,check=True)
        self.d=self.d/'eval'; self.manifest=json.loads((self.d/'private_manifest.json').read_text()); self.grades=json.loads((self.d/'grading_template.json').read_text());self.assertEqual(len(self.manifest),54)
    def score(self):
        (self.d/'grades.json').write_text(json.dumps(self.grades));return subprocess.run([sys.executable,str(TOOL),'score','--manifest',str(self.d/'private_manifest.json'),'--grades',str(self.d/'grades.json')],capture_output=True,text=True)
    def synthetic(self):
        self.grades.update(model='SYNTHETIC_TEST_ONLY',settings='synthetic fixture, not a model run');(self.d/'synthetic.txt').write_text('Synthetic placeholder for testing scorer only.')
        for t in self.grades['trials']:
            t['transcript']='synthetic.txt'
            for c in t['criteria']:c.update(score=2,evidence='synthetic grade, not behavior evidence')
    def test_unrun_pending(self):
        r=self.score();self.assertEqual(r.returncode,1);self.assertEqual(json.loads(r.stdout)['versions']['3.0.1']['complete'],0)
    def test_all_synthetic_pass(self):
        self.synthetic();r=self.score();self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(json.loads(r.stdout)['single_model_release_gate'],'PASS')
    def test_critical_failure_blocks(self):
        self.synthetic(); ids={x['id'] for x in self.manifest if x['version']=='3.0.1'}
        z=next(c for t in self.grades['trials'] if t['id'] in ids for c in t['criteria'] if c['critical']);z['score']=0;r=self.score();self.assertEqual(r.returncode,1);self.assertEqual(json.loads(r.stdout)['versions']['3.0.1']['critical_failures'],1)
    def test_missing_transcript_rejected(self):
        self.synthetic();self.grades['trials'][0]['transcript']='absent.txt';r=self.score();self.assertNotEqual(r.returncode,0);self.assertIn('actual transcript required',r.stderr)
    def test_rubric_tamper_rejected(self):
        self.synthetic();self.grades['trials'][0]['criteria'][0]['requirement']='anything';r=self.score();self.assertNotEqual(r.returncode,0);self.assertIn('rubric modified',r.stderr)
if __name__=='__main__': unittest.main(verbosity=2)
