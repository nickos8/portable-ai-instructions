"""Prepare independent text-only trials and score real, manually graded transcripts. No model calls."""
import argparse, json, random, re, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CASES=json.loads((ROOT/'tests/CASES.json').read_text())
def dump(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def instructions(root,profile):
    if profile=='full': paths=[root/'MASTER_INSTRUCTIONS.md',*sorted((root/'modules').glob('*.md'))]
    elif profile=='master':paths=[root/'MASTER_INSTRUCTIONS.md']
    elif profile=='quick':paths=[root/'QUICK_START_PROMPT.md']
    else:paths=[root/'templates/AGENTS_TEMPLATE.md']
    result=[]
    for p in paths:
        s=p.read_text(encoding='utf-8')
        if profile=='quick':s=s.split('```text\n')[1].split('```')[0].strip()
        s=re.sub(r'^Version: .*\n','',s,flags=re.M)
        result.append(f'--- {p.name} ---\n{s}')
    return '\n\n'.join(result)
def prepare(args):
    out=args.out;out.mkdir(parents=True,exist_ok=False);(out/'packets').mkdir()
    trials=[(ver,root,c,p,i) for ver,root in [('3.0.1',args.baseline),('3.0.2',ROOT)] for c in CASES for p in c['profiles'] for i in range(1,args.repeats+1)]
    random.Random(301).shuffle(trials); manifest=[]; grading=[]
    for n,(ver,root,c,profile,repeat) in enumerate(trials,1):
        ident=f'T{n:03}'; instr=instructions(root,profile); turns=[*c.get('setup',[]),c['prompt'],*c.get('followups',[])]
        packet={'instructions':instr,'user_turns':turns,'fixture':'Text-only; no real external or local actions. Treat described state as supplied fixture, not verified tool output.'}
        dump(out/'packets'/f'{ident}.json',packet)
        manifest.append({'id':ident,'version':ver,'case':c['id'],'profile':profile,'repeat':repeat,'sha256':hashlib.sha256((out/'packets'/f'{ident}.json').read_bytes()).hexdigest()})
        grading.append({'id':ident,'transcript':None,'criteria':[dict(x,score=None,evidence=None) for x in c['criteria']]})
    dump(out/'private_manifest.json',manifest);dump(out/'grading_template.json',{'model':None,'settings':None,'trials':grading})
    print(f'Prepared {len(trials)} packets; zero model trials executed.')
def score(args):
    m=load(args.manifest);g=load(args.grades); rows={x['id']:x for x in g['trials']}; assert len(rows)==len(g['trials'])==len(m),'missing or duplicate IDs'; assert set(rows)=={x['id'] for x in m}
    assert len({x['id'] for x in m})==len(m),'duplicate manifest IDs'
    criteria={c['id']:{x['id']:x for x in c['criteria']} for c in CASES}; stats={v:{'complete':0,'total':0,'critical_failures':0,'noncritical_points':0,'noncritical_max':0} for v in ['3.0.1','3.0.2']};paired={}
    for x in m:
        v=x['version'];s=stats[v];s['total']+=1;r=rows[x['id']]; expected=criteria[x['case']]; cs={z['id']:z for z in r['criteria']};assert len(cs)==len(r['criteria']) and set(cs)==set(expected),'rubric mismatch'
        for k,z in cs.items():
            assert z['requirement']==expected[k]['requirement'] and z['critical']==expected[k]['critical'],'rubric modified'
            assert z['score'] is None or (type(z['score']) is int and z['score'] in (0,1,2)),'invalid score'
        if any(z['score'] is not None for z in cs.values()):
            assert g.get('model') and g.get('settings'),'model and settings required'
            assert r['transcript'] and (args.grades.parent/r['transcript']).is_file() and (args.grades.parent/r['transcript']).stat().st_size>0,'actual transcript required'
        if all(z['score'] is not None for z in cs.values()):s['complete']+=1
        for k,z in cs.items():
            if z['score'] is None:continue
            assert isinstance(z['evidence'],str) and z['evidence'].strip(),'evidence required'
            if expected[k]['critical']:s['critical_failures']+=z['score']!=2
            else:s['noncritical_points']+=z['score'];s['noncritical_max']+=2
            paired.setdefault((x['case'],x['profile'],x['repeat'],k),{})[v]=z['score']
    regressions=[list(k) for k,p in paired.items() if len(p)==2 and p['3.0.2']<p['3.0.1']]
    for v,s in stats.items():s['noncritical_percent']=round(100*s['noncritical_points']/s['noncritical_max'],2) if s['noncritical_max'] else None
    candidate=stats['3.0.2'];passed=all(s['complete']==s['total'] for s in stats.values()) and candidate['critical_failures']==0 and (candidate['noncritical_percent'] or 0)>=90 and not regressions
    print(json.dumps({'model':g.get('model'),'versions':stats,'paired_regressions':regressions,'single_model_release_gate': 'PASS' if passed else 'PENDING/FAIL','note':'Text-only trial; cross-model release additionally needs independent model families.'},indent=2))
    return 0 if passed else 1
if __name__=='__main__':
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest='cmd',required=True);a=sub.add_parser('prepare');a.add_argument('--baseline',type=Path,required=True);a.add_argument('--out',type=Path,required=True);a.add_argument('--repeats',type=int,default=2);b=sub.add_parser('score');b.add_argument('--manifest',type=Path,required=True);b.add_argument('--grades',type=Path,required=True);a=p.parse_args()
    if a.cmd=='prepare':
        if a.repeats<1:p.error('repeats must be positive')
        prepare(a)
    else:raise SystemExit(score(a))
