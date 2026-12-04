"""Fingerprint the public input columns only. Same algorithm as the private Apps Script publisher."""
import hashlib,json
from openpyxl import load_workbook
SPECS={
    'Schema':([3,4,9,11],0),'Prefixes':([1,2],1),
    'CompleteList':([0,1,2,3,4,5,6,7,13,14,*range(15,35),35,41],0),
    'EnumeratedValues':([0,1,2,3,4],0)}
def signature(book):
    def val(v):
        if v is None:return ''
        if isinstance(v,bool):return 'true' if v else 'false'
        return str(v)
    tables=[]
    for name,(indices,gate) in SPECS.items():
        rows=list(book[name].values)[2:]; rows=rows[:1] if name=='Schema' else rows
        tables.append([name,[[val(r[i] if i<len(r) else None) for i in indices] for r in rows if r[gate] not in ('',None)]])
    return hashlib.sha256(json.dumps(tables,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
