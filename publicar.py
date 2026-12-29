#!/usr/bin/env python3
"""Uso: python3 publicar.py edicao.json
Confere a edição, grava edicoes/AAAA-MM-DD.json e atualiza edicoes/indice.json."""
import json,re,sys
from datetime import date
from pathlib import Path
P=Path(__file__).resolve().parent/'edicoes'
d=json.loads(Path(sys.argv[1]).read_text('utf-8'));erros=[]
try: assert re.fullmatch(r'\d{4}-\d\d-\d\d',d['data']);date.fromisoformat(d['data'])
except Exception: sys.exit('ERRO: "data" deve ser AAAA-MM-DD')
def nota(n,onde):
    for k in('titulo','texto'):
        if not isinstance(n.get(k),str) or not n[k].strip():erros.append(f'{onde}: falta {k}')
    f=n.get('fontes') or []
    if not f or any(not str(x.get('url','')).startswith('https://') for x in f):erros.append(f'{onde}: fonte ausente ou sem https')
nota(d.get('manchete') or {},'manchete')
for s in('local','dia','especiais'):
    if not isinstance(d.get(s),list):erros.append(f'{s}: deve ser lista');continue
    for i,n in enumerate(d[s],1):nota(n,f'{s} {i}')
if erros:sys.exit('ERRO:\n'+'\n'.join(erros))
P.mkdir(exist_ok=True)
(P/f"{d['data']}.json").write_text(json.dumps(d,ensure_ascii=False,indent=1),'utf-8')
dias=sorted((p.stem for p in P.glob('????-??-??.json')),reverse=True)
(P/'indice.json').write_text(json.dumps({'edicoes':dias}),'utf-8')
print('OK',d['data'],'|',1+sum(len(d[s])for s in('local','dia','especiais')),'notícias |',len(dias),'edições')
