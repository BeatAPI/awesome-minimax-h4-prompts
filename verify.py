import csv,json,pathlib,re
p=pathlib.Path
a=json.loads(p('data/baselines.json').read_text())
b=list(csv.DictReader(open('data/baselines.csv')))
w=list(csv.DictReader(open('data/watch.csv')))
t=p('README.md').read_text()
assert a==b and len(a)==12 and len(w)==4
assert len(set(v['source'] for v in a+w))==16
assert all(v['model']=='MiniMax H3' and v['prompt'] in t and v['preview'] in t for v in a)
assert all(v['source'].startswith('https://x.com/') and v['source'] in t for v in a+w)
assert t.split('](')[1].startswith('https://beatapi.io/minimax-h4-api)')
assert p('assets/cover.webp').read_bytes()[8:12]==b'WEBP'
print('12 H3 baselines, 4 H4 discussions, no H4 output claims')
