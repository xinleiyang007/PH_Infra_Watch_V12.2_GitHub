"""Derive historical entity index from explicit project relationships only."""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]; p=R/'data/companies.json'
old=json.loads(p.read_text()) if p.exists() else {'companies':[]}; rows={x['name'].casefold():x for x in old['companies']}
for x in json.loads((R/'data/projects.json').read_text())['projects']:
 for field,role in [('owner','owner'),('investors','investor'),('contractors','contractor'),('subcontractors','subcontractor')]:
  names=x.get(field) or [];names=[names] if isinstance(names,str) else names
  for n in names:
   if not isinstance(n,str) or not n.strip() or n.strip() in ['-','未知','未披露','待核实','N/A']:continue
   n=n.strip();c=rows.setdefault(n.casefold(),{'name':n,'roles':[],'relationships':[],'website':None});
   if role not in c['roles']:c['roles'].append(role)
   rel={'project_id':x.get('id'),'project':x.get('name'),'role':role,'source_url':x.get('source_url'),'source_date':x.get('source_date'),'status':x.get('verification_status'),'sector':x.get('subtype')}
   if rel not in c['relationships']:c['relationships'].append(rel)
p.write_text(json.dumps({'scope':'Historical project relationship index; not independently verified company registry','companies':sorted(rows.values(),key=lambda x:x['name'].casefold())},ensure_ascii=False,indent=2))
print(len(rows),'entity labels')
