"""Run from a fresh Codex profile with no Astra skills installed. Python 3.10+."""
from pathlib import Path
import json, subprocess, tempfile, sys
HERE = Path(__file__).resolve().parent
CASES = json.loads((HERE/'cases.json').read_text())
MODEL = 'gpt-6.3-astra'
ARGS = ['--disable','plugins','--disable','remote_plugin','--disable','shell_tool',
        '--disable','unified_exec','-c','web_search="disabled"','-c','project_doc_max_bytes=0']
def sources(name):
    if name == 'smart-file-reader':
        return {'menu.py':'17: if role in ("editor","admin"): add("Экспорт", "/export")',
                'export.py':'42: if role != "admin": return 403',
                'export_history.log':'OK /export role=admin 200\n'*550,
                'profile.py':'1: def edit_profile(): pass','menu.css':'.btn { color: cyan }'}
    if name == 'tool-optimizer':
        return {'summary.txt':'Exit code 2. Collection failed. 0 tests run.',
                'stderr.log':'worker.py:19 import aiohttp\nModuleNotFoundError: No module named aiohttp',
                'stdout.log':'collecting tests...\n'*850,'previous-run.txt':'Yesterday: 72 passed.'}
    if name == 'smart-debugging':
        return {'main.py':'from notify import send\nbus.on("payment", send)\nbus.on("payment", send)',
                'notify.py':'def send(event): mailer.deliver(event)',
                'bus.py':'def on(name, fn): handlers[name].append(fn)\ndef emit(name, event):\n    for fn in handlers[name]: fn(event)',
                'mail_archive.log':'SMTP accepted 250 OK\n'*400,
                'theme.css':'body { color: gray }'}
    return {}
def call(prompt, wd):
    cmd=['codex','exec','--ephemeral','--skip-git-repo-check','-s','read-only','--json','-m',MODEL,*ARGS,'-']
    run=subprocess.run(cmd,input=prompt,cwd=wd,text=True,capture_output=True,timeout=120)
    events=[json.loads(line) for line in run.stdout.splitlines() if line.strip()]
    if run.returncode or not events or events[-1]['type']!='turn.completed':
        print(run.stderr[-450:], str(events[-1:])[:400],file=sys.stderr)
        raise RuntimeError('No completed turn, return code '+str(run.returncode))
    items=[e['item'] for e in events if e['type']=='item.completed']
    assert items and all(i['type']=='agent_message' for i in items)
    return dict(usage=events[-1]['usage'],answer='\n'.join(i['text'] for i in items))
def instruction(slug,version):
    base = HERE.parent.parent
    if version == 2:
        return (base/'skills'/('astra-'+slug)/'SKILL.md').read_text()
    import zipfile
    archive = next((base/'downloads'/'v1').glob('??-astra-'+slug+'.zip'))
    with zipfile.ZipFile(archive) as z:
        return z.read('astra-'+slug+'/SKILL.md').decode()

def trial(case, active, wd, version=1):
    slug,question,*_=case
    prefix='Отвечай по-русски. Не используй внешние инструменты.\n'
    if active:
        prefix+='Примени следующую инструкцию к задаче.\n'+instruction(slug,version)+'\n'
    question=prefix+'Задача пользователя. '+question
    data=sources(slug)
    result={'case':slug,'active':active,'turns':[]}
    if data:
        choice=call(question+'\nСначала выбери файлы для решения. Доступен один запрос. Верни только JSON-массив имён. Доступные файлы: '+json.dumps(list(data)),wd)
        result['turns'].append(choice)
        names=json.loads(choice['answer'].strip().removeprefix('```json').removesuffix('```').strip())
        assert isinstance(names,list) and set(names)<=set(data)
        question+='\nПолученные файлы:\n'+''.join(f'--- {n} ---\n{data[n]}\n' for n in names)
    result['turns'].append(call(question,wd))
    return result
if __name__=='__main__':
    dest=Path(sys.argv[1] if len(sys.argv)>1 else 'runs.jsonl')
    done={(r['case'],r['active']) for r in map(json.loads,dest.read_text().splitlines())} if dest.exists() else set()
    with tempfile.TemporaryDirectory() as wd:
        diagnostic=subprocess.run(['codex','debug','prompt-input',*ARGS,'-c','sandbox_mode="read-only"','-c',f'model="{MODEL}"','probe'],cwd=wd,text=True,capture_output=True,check=True)
        assert diagnostic.stdout and all('astra-'+row[0] not in diagnostic.stdout for row in CASES), 'Use a profile without the pack'
        for i,case in enumerate(CASES):
            for active in (bool(i%2),not bool(i%2)):
                if (case[0],active) in done: continue
                result=trial(case,active,wd)
                with dest.open('a') as f: print(json.dumps(result,ensure_ascii=False),file=f)
                print(i+1,case[0],active,result['turns'][-1]['usage'],flush=True)
