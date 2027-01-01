"""One v2 pass reusing the v1 fixtures, prompt and CLI settings."""
from pathlib import Path
import sys, subprocess, tempfile, json
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'v1'))
from run import CASES, ARGS, MODEL, trial

def check(wd):
    diag = subprocess.run(['codex','debug','prompt-input',*ARGS,'-c','sandbox_mode="read-only"','-c',f'model="{MODEL}"','probe'],cwd=wd,text=True,capture_output=True,check=True)
    if not diag.stdout or any('astra-'+row[0] in diag.stdout for row in CASES):
        raise RuntimeError('Use a clean Codex profile without the pack')

if __name__ == '__main__':
    dest = Path(sys.argv[1] if len(sys.argv)>1 else 'new-synthetic.jsonl')
    done = {json.loads(line)['case'] for line in dest.read_text().splitlines()} if dest.exists() else set()
    with tempfile.TemporaryDirectory() as wd:
        check(wd)
        for case in CASES:
            if case[0] in done: continue
            result = trial(case,True,wd,version=2)
            with dest.open('a') as f: print(json.dumps(result,ensure_ascii=False),file=f)
            print(case[0],flush=True)
