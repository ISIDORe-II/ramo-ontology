"""Generate the exchange and implementation files from one reviewed LinkML YAML source."""
from pathlib import Path
import subprocess, sys, tempfile, shutil, json, yaml, ast
from build import build
from linkml_runtime.utils.schemaview import SchemaView
def generate(src, dest):
    src=Path(src).resolve(); dest=Path(dest)
    schema=yaml.safe_load(src.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as t:
        temp=Path(t); js=temp/'schema.json'; js.write_text(json.dumps(schema),encoding='utf-8')
        build(js,temp/'rdf')
        for f,d in [('ramo.owl.ttl','models/owl'),('ramo.shacl.ttl','models/subsidiary_models/shacl')]:
            target=dest/d;target.mkdir(parents=True,exist_ok=True);shutil.copyfile(temp/'rdf'/f,target/f)
    docs=dest/'docs';docs.mkdir(parents=True,exist_ok=True)
    subprocess.run(['gen-doc','--subfolder-type-separation','--directory',str(docs),str(src)],check=True)
    assert (docs/'index.md').stat().st_size>100 and (docs/'classes/AccessRequest.md').is_file()
    for tool, target in [('gen-json-schema','jsonschema/ramo.schema.json'),('gen-jsonld-context','jsonld/ramo.context.jsonld'),('gen-graphql','graphql/ramo.graphql'),('gen-python','python/ramo.py')]:
        path=dest/'models/subsidiary_models'/target;path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('w',encoding='utf-8') as out:subprocess.run([tool,str(src)],stdout=out,check=True)
        data=path.read_text(encoding='utf-8')
        if tool=='gen-python':
            data='\n'.join(l for l in data.split('\n') if not l.startswith('# Generation date:'))
            path.write_text(data,encoding='utf-8');ast.parse(data)
        if tool=='gen-graphql': assert 'type AccessRequest' in data
        if tool=='gen-jsonld-context':
            # LinkML derives global coercion from global slots. RAMO ranges are class-specific.
            # Bind a string to an RDF IRI only when every use of its slot agrees.
            doc=json.loads(data);ctx=doc['@context']; usages={}
            for c in schema['classes'].values():
                for k,u in c.get('slot_usage',{}).items():usages.setdefault(k,set()).add(u['range'])
            for k,ranges in usages.items():
                binding=ctx[k]; binding={'@id':binding} if isinstance(binding,str) else binding
                binding['@id']=schema['slots'][k]['slot_uri'];ctx[k]=binding
                if all(t in schema['classes'] or t=='externalIri' for t in ranges):binding['@type']='@id'
            path.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
            from rdflib import Graph,URIRef
            test={'@context':ctx,'@id':'urn:example:item','requestedResource':'urn:external:offer'}
            assert (URIRef(test['@id']),URIRef(schema['id']+'requestedResource'),URIRef(test['requestedResource'])) in Graph().parse(data=json.dumps(test),format='json-ld')
        if tool=='gen-json-schema':assert 'AccessRequest' in json.loads(data).get('$defs',{})
    # GitHub Pages serves this directory; Markdown remains readable on the staging branch.
    index=docs/'index.md'
    title,rest=index.read_text(encoding='utf-8').split('\n',1)
    landing='\nVersion: **'+schema['version']+'**. [OWL/Turtle](../models/owl/ramo.owl.ttl) · [SHACL](../models/subsidiary_models/shacl/ramo.shacl.ttl) · [LinkML YAML](../models/ramo_schema.yaml).\n'
    index.write_text(title+'\n'+landing+rest,encoding='utf-8')
    (docs/'_config.yml').write_text('title: RAMO\nmarkdown: kramdown\nplugins:\n  - jekyll-relative-links\n',encoding='utf-8')
if __name__=='__main__':generate(*sys.argv[1:])
