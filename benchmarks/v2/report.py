"""Recompute counts locally from raw CLI usage, without model or network."""
from pathlib import Path
import json
import sys
HERE = Path(__file__).resolve().parent

def read(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]

def usage(r):
    turns = r['turns']
    assert all(t['answer'].strip() for t in turns)
    a,b,c = (sum(t['usage'][k] for t in turns) for k in ('input_tokens','output_tokens','cached_input_tokens'))
    assert 0 <= c <= a and b>0
    return (a,b,c,a+b)

def delta(a,b):
    return f'{(b/a-1)*100:+.2f}%'.replace('.',',')

def report(keys,records):
    assert len(records)==len(keys)*3
    d={(name,arm): usage(row) for name,arm,row in records}
    print('| Задача | Без | v1 | v2 | v2 к базе | v2 к v1 |')
    print('| --- | ---: | ---: | ---: | ---: | ---: |')
    def line(key,x,y,z):
        print(f'| {key} | {x} | {y} | {z} | {delta(x,z)} | {delta(y,z)} |')
    for key in keys:
        line(key,*(d[key,v][3] for v in range(3)))
    for i,metric in enumerate(['Вход','Выход','Кэш во входе','**Всего**']):
        line(metric,*(sum(d[k,v][i] for k in keys) for v in range(3)))
    print()

if __name__=='__main__':
    old=read(HERE.parent/'v1/runs.jsonl')
    new=read(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'synthetic.jsonl')
    real=read(Path(sys.argv[2]) if len(sys.argv)>2 else HERE/'real.jsonl')
    fixtures=[r[0] for r in json.loads((HERE.parent/'v1/cases.json').read_text())]
    assert len(new)==15 and all(r['active'] for r in new)
    assert sum(len(r['turns']) for r in new)==18
    assert len(real)==9 and all(len(r['turns'])==2 for r in real)
    rows=[(r['case'],int(r['active']),r) for r in old]+[(r['case'],2,r) for r in new]
    report(fixtures,rows)
    for n in (1,2):
        subset=[(name,arm,row) for name,arm,row in rows if len(row['turns'])==n]
        print('Вызовов на задачу',n,[sum(usage(r)[3] for _,v,r in subset if v==a) for a in range(3)])
    print()
    report([p['repo'] for p in json.loads((HERE/'projects.json').read_text())],
           [(r['project'],r['version'],r) for r in real])
