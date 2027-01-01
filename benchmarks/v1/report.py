"""Recalculate the token table from completed JSONL runs. No network calls."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
cases = json.loads((HERE / 'cases.json').read_text(encoding='utf-8'))
raw = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'runs.jsonl'
data = {}
for line in raw.read_text(encoding='utf-8').splitlines():
    row = json.loads(line)
    key = row['case'], row['active']
    assert key not in data and type(row['active']) is bool
    turns = row['turns']
    assert len(turns) == (2 if key[0] in {'smart-file-reader','tool-optimizer','smart-debugging'} else 1)
    totals = [sum(t['usage'][k] for t in turns) for k in ('input_tokens','output_tokens','cached_input_tokens')]
    assert 0 <= totals[2] <= totals[0] and all(t['answer'].strip() for t in turns)
    data[key] = totals + [totals[0]+totals[1]]
assert set(data) == {(case[0],active) for case in cases for active in (False,True)}
print('| Навык | Вход A → B | Выход A → B | Всего A → B | Изменение |')
print('| --- | ---: | ---: | ---: | ---: |')
def show(name,a,b):
    cells = ' | '.join(f'{a[k]} → {b[k]}' for k in [0,1,3])
    print(f'| {name} | {cells} | {b[3]-a[3]:+} |')
for name,*_ in cases:
    show(name, data[name,False], data[name,True])
a,b = [[sum(data[row[0],active][k] for row in cases) for k in range(4)] for active in [False,True]]
show('**Итого**',a,b)
print()
for k,label in enumerate(['Вход','Выход','Кэш во входе','Сумма']):
    print(f'{label} {a[k]} → {b[k]} ({(b[k]/a[k]-1)*100:+.2f} %)' if a[k] else f'{label} 0 → {b[k]}')
print('Пар с меньшим расходом в B',sum(data[row[0],True][3] < data[row[0],False][3] for row in cases))
