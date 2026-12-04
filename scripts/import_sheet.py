"""Import a recalculated RAMO workbook into a public LinkML schema. Never publish the workbook."""
import csv,json,tempfile
from pathlib import Path
from openpyxl import load_workbook
from schemasheets.schemamaker import SchemaMaker
from linkml_runtime.utils.schemaview import SchemaView
b=load_workbook('source.xlsx',data_only=True); rows=list(b['CompleteList'].values)[2:]
import re,yaml,sys
from fingerprint import signature
request=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert signature(b)==request['public_input_sha256'], "The live source no longer matches the queued revision."
with tempfile.TemporaryDirectory() as d:
    files=[]
    for tab in ('Prefixes','Schema','DataTypes','CompleteList','ClassesDetails','PropertiesDetails','PropertiesDomains','EnumeratedValues','AllowedValues'):
        p=Path(d)/(tab+'.tsv')
        with p.open('w',newline='',encoding='utf8') as f:csv.writer(f,delimiter='\t').writerows(r for r in b[tab].values if any(v not in (None,'') for v in r))
        files.append(str(p))
    native=SchemaMaker().create_schema(files); view=SchemaView(native)
    assert native.license=='https://creativecommons.org/publicdomain/zero/1.0/'
    for r in rows:
        if r[0] and r[1]:
            slot=view.induced_slot(r[1],r[0])
            assert slot.slot_uri==r[35],(r[0],r[1],slot.slot_uri,r[35])
meta=list(b['Schema'].values)[2]
assert str(meta[9])==request['schema_version'] and re.fullmatch(r'\d+\.\d+\.\d+',str(meta[9]))
assert str(meta[2])=='https://w3id.org/ramo/' and meta[0]=='RAMO'
prefix={r[1]:r[2] for r in list(b['Prefixes'].values)[2:] if r[1]}
prefix['linkml']='https://w3id.org/linkml/'
S=dict(id=prefix['ramo'],name='RAMO',title=meta[3],description=meta[4],version='0.1.0-alpha.1',license=meta[11],default_prefix='ramo',imports=['linkml:types'],prefixes=prefix,classes={},slots={},types={'externalIri':dict(typeof='uri',uri='rdfs:Resource',description='An external RDF IRI, not a string or a blank node.'),'date_or_datetime':dict(typeof='string',description='A calendar date or a date and time; see the RDF validation profile.'),'timestampWithOffset':dict(typeof='datetime',uri='xsd:dateTimeStamp')},enums={})
def mappings(r):
    return {k:list(dict.fromkeys(x for x in r[a:z] if x)) for k,a,z in [('exact_mappings',15,19),('close_mappings',19,24),('narrow_mappings',24,25),('broad_mappings',25,28),('related_mappings',28,32)] if any(r[a:z])}
def klass(k,uri,title,desc,parent=None):
    v=S['classes'][k]=dict(class_uri=uri,title=title,description=desc,slots=[],slot_usage={})
    if parent:v['is_a']=parent
    return v
def add(c,k,uri,title,desc,rng,card,extra=None,use=None):
    v=S['slots'].setdefault(k,dict(slot_uri=uri,title=title,description=desc))
    assert v['slot_uri']==uri,(k,uri)
    if extra:v.update(extra)
    u=dict(range=rng,required=card.startswith('1'),multivalued=card.endswith('*'))
    if use:u.update(use)
    assert k not in S['classes'][c]['slots']
    S['classes'][c]['slots'].append(k); S['classes'][c]['slot_usage'][k]=u
for r in rows:
    c,k=r[:2]
    if not c:continue
    if not k:
        v=klass(c,r[34],r[2],r[4],r[3]);v.update(mappings(r))
        if r[32] is True:v['abstract']=True
        continue
    uri,title,desc,rng,card=r[35],r[2],r[4],r[6] or r[7],r[5]
    e=mappings(r);u={}
    if r[13] in ('true',True):u['recommended']=True
    if r[14]:u['ifabsent']=r[14]
    if r[41]:e['inverse']=r[41]
    add(c,k,uri,title,desc,rng,card,e,u)
assert 'sender' in S['classes']['Message']['slots'] and 'recipientAccount' not in S['classes']['Message']['slots'], 'Update the authoring Sheet before staging.'
assert 'firstName' in S['classes']['Person']['slots'] and 'Instant' in S['classes']
for setname,k,meaning,desc,label,*_ in list(b['EnumeratedValues'].values)[2:]:
    if not setname:continue
    if setname=='FundingFallbackChoice':assert k==label.lower(),'Use human-readable funding choices in the source.'
    S['enums'].setdefault(setname,{'permissible_values':{}})['permissible_values'][k]=dict(meaning=meaning,description=desc,title=label)
# Keep contextual constraints on uses, not global domains on external IRIs.
for v in S['classes'].values():
    for k in ('slots','slot_usage'):
        if not v[k]:del v[k]
del S['types']['date_or_datetime']  # imported from linkml:types
S['version']=request['schema_version']+'-alpha.1'
from verify_reuse import check
check(S,Path(__file__).resolve().parents[1]/'Gscript/ExternalTerms.gs',attach_sources=True)
Path('ramo_schema.yaml').write_text(yaml.safe_dump(S,sort_keys=False,allow_unicode=True),encoding='utf8')
