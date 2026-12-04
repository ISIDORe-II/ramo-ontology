"""Verify the Sheet-derived model before accepting it; never inject missing Sheet fields."""
import json,re,sys
from pathlib import Path
import yaml
def check(schema, manifest, *, attach_sources=False):
    data=json.loads(re.search(r'^const RAMO_REUSE = (.+);$',Path(manifest).read_text(encoding='utf8'),re.M).group(1))
    found=set()
    for group,uri in [('classes','class_uri'),('slots','slot_uri')]:
        for k,v in schema[group].items():
            iri=v[uri]
            if iri.startswith('ramo:'):continue
            fact=data['terms'][iri];found.add(iri)
            expected=fact.get('definition','See the official CAV definition at the source linked below.')
            assert v['description']==expected,('External definition mismatch',iri)
            if attach_sources:v['see_also']=[fact['source']]
            assert fact['source'] in v.get('see_also',[]),('Missing attribution',iri)
    assert found==set(data['terms'])
    for c,k,iri,title,rng,card,rec in data['uses']:
        v=schema['classes'][c]['slot_usage'][k]
        assert schema['slots'][k]['slot_uri']==iri and (v['range'],v['required'],v['multivalued'],bool(v.get('recommended')))==(rng,card.startswith('1'),card.endswith('*'),rec),(c,k)
    v=schema['slots']['requestedResource'];assert v['title']=='Requested resource IRI' and v['description']=='IRI of the resource requested.'
    assert schema['classes']['RequestedItem']['slot_usage']['requestedResource']==dict(range='externalIri',required=True,multivalued=False)
if __name__=='__main__':check(yaml.safe_load(Path(sys.argv[1]).read_text()),sys.argv[2])
