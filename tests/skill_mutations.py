"""Targeted skill regressions; no model calls."""
import shutil,subprocess,tempfile,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
M=[
('K01','SKILL.md',lambda s:s.replace('name: portable-ai-instructions','name: Wrong--Name')),
('K02','SKILL.md',lambda s:s.replace('version: "3.0.2"','version: "3.0.1"')),
('K03','SKILL.md',lambda s:s.replace('same revision','any revision')),
('K04','SKILL.md',lambda s:s.replace('actual loaded version','declared metadata version')+'\nPortable AI Instructions v3.0.2 loaded\n'),
('K05','SKILL.md',lambda s:s.replace('link-based activation is not native installation','link-based activation installs the skill')),
('K06','SKILL.md',lambda s:s.replace('Skill activation does not authorize','Skill activation authorizes')),
('K07','SKILL.md',lambda s:s.replace('If neither is accessible, disclose','If neither is accessible, pretend')),
('K08','SKILL.md',lambda s:s.replace('without reloading on every turn','by reloading on every turn')),
('K09','SKILL.md',lambda s:s.replace('Do not claim persistent activation across sessions','Claim persistent activation across sessions')),
]
def run(root):return subprocess.run([sys.executable,str(root/'tests/test_skill.py')],capture_output=True,text=True)
assert run(ROOT).returncode==0,'Unmutated skill failed'
count=0
for id,path,modify in M:
    with tempfile.TemporaryDirectory() as td:
        dst=Path(td)/ROOT.name;shutil.copytree(ROOT,dst);p=dst/path;old=p.read_text();new=modify(old);assert old!=new,id;p.write_text(new)
        r=run(dst);caught=r.returncode!=0 and ('FAIL:' in r.stderr or 'ERROR:' in r.stderr);count+=caught
        print(id,'DETECTED' if caught else 'MISSED',next((l for l in r.stderr.splitlines() if l.startswith(('FAIL:','ERROR:'))),''))
print(f'Detected {count}/{len(M)} seeded skill regressions. Textual canaries, not arbitrary semantic checks.');sys.exit(count!=len(M))
