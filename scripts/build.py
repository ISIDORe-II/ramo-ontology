"""Build the RAMO OWL vocabulary and its class-specific SHACL exchange profile."""
import json,sys
from pathlib import Path
from rdflib import Graph, Namespace, URIRef, Literal, BNode, RDF, RDFS, OWL, SKOS, XSD
from rdflib.collection import Collection
from linkml_runtime.utils.schemaview import SchemaView
from linkml_runtime.linkml_model import SchemaDefinition
from linkml_runtime.loaders import json_loader
SH=Namespace('http://www.w3.org/ns/shacl#')
DCT=Namespace('http://purl.org/dc/terms/')
def build(src,out):
    s=json.loads(Path(src).read_text(encoding='utf8'))
    schema=json_loader.loads(json.dumps(s),target_class=SchemaDefinition); view=SchemaView(schema)
    ns=s['prefixes']; R=Namespace(ns['ramo']); o=Graph(); h=Graph()
    for graph in [o,h]:
        for prefix,base in ns.items():graph.bind(prefix,Namespace(base))
    def iri(t):
        if t.startswith(('http://','https://')):return URIRef(t)
        p,k=t.split(':',1);return URIRef(ns[p]+k)
    def term(c):return iri(s['classes'][c]['class_uri'])
    def string(g,n,p,t):g.add((n,p,Literal(t,lang='en')))
    root=URIRef(s['id']);o.add((root,RDF.type,OWL.Ontology));o.add((root,DCT.license,URIRef(s['license'])))
    o.add((root,OWL.versionInfo,Literal(s['version'])));string(o,root,DCT.title,s['title']);string(o,root,DCT.description,s['description'])
    def annotate(n,v):
        string(o,n,RDFS.label,v['title']);string(o,n,RDFS.comment,v['description'])
        for key,p in [('exact_mappings',SKOS.exactMatch),('close_mappings',SKOS.closeMatch),('related_mappings',SKOS.relatedMatch),('narrow_mappings',SKOS.narrowMatch),('broad_mappings',SKOS.broadMatch)]:
            for t in v.get(key,[]):o.add((n,p,iri(t)))
    def rdf_list(g,key,vals):
        head=BNode(key);Collection(g,head,vals);return head
    types={'string':XSD.string,'boolean':XSD.boolean,'decimal':XSD.decimal,'datetime':XSD.dateTime,'date':XSD.date,'uri':XSD.anyURI,'timestampWithOffset':XSD.dateTimeStamp}
    kinds={}
    for c,v in s['classes'].items():
        n=term(c)
        if str(n).startswith(str(R)):
            o.add((n,RDF.type,OWL.Class));annotate(n,v)
            if 'is_a' in v:o.add((n,RDFS.subClassOf,term(v['is_a'])))
        # Emit a named constraint per class. Applying a shape never changes an external ontology's domain.
        # Only RAMO classes are automatic targets. External-class profiles are reached from RAMO data.
        shape=URIRef(str(R)+'shapes/'+c);h.add((shape,RDF.type,SH.NodeShape))
        if str(n).startswith(str(R)):h.add((shape,SH.targetClass,n))
        if v.get('is_a'):h.add((shape,SH.node,URIRef(str(R)+'shapes/'+v['is_a'])))
        for k in v.get('slots',[]):
            u=view.induced_slot(k,c);p=iri(u.slot_uri);rng=str(u.range)
            kind=OWL.ObjectProperty if rng in s['classes'] or rng=='externalIri' else OWL.DatatypeProperty
            kinds.setdefault(p,set()).add(kind)
            prop=BNode(c+'_'+k);h.add((shape,SH.property,prop));h.add((prop,SH.path,p))
            if u.required:h.add((prop,SH.minCount,Literal(1)))
            if not u.multivalued:h.add((prop,SH.maxCount,Literal(1)))
            if rng=='externalIri':h.add((prop,SH.nodeKind,SH.IRI))
            elif rng in s['classes']:
                if rng=='Thing':h.add((prop,SH.nodeKind,SH.BlankNodeOrIRI))
                else:
                    h.add((prop,SH['class'],term(rng)))
                    # Do not impose a local account/profile on all users of the external vocabulary.
                    if rng in ('Interval','Instant','Person','UserAccount','Role','Permission','Quotation','Invoice','Criterion','File','ExternalRelatedReference') and s['classes'][rng].get('slots'):
                        h.add((prop,SH.node,URIRef(str(R)+'shapes/'+rng)))
            elif rng=='date_or_datetime':
                parts=[BNode(c+'_'+k+'_'+str(i)) for i in range(2)]
                for b,t in zip(parts,[XSD.date,XSD.dateTime]):h.add((b,SH.datatype,t))
                h.add((prop,SH['or'],rdf_list(h,c+'_'+k+'_dates',parts)))
            else:h.add((prop,SH.datatype,types[rng]))
            if k=='fundingFallback' or (c,k)==('UserAccount','status'):
                enum='FundingFallbackChoice' if k=='fundingFallback' else 'ManagedAccountState'
                vals=[iri(z['meaning']) for z in s['enums'][enum]['permissible_values'].values()]
                h.add((prop,SH['in'],rdf_list(h,c+'_'+k+'_values',vals)))
    # A dated (issued) assessment has an issuer; a draft can be retained without either.
    issued=URIRef(str(R)+'shapes/AccessEvaluation')
    draft,final=BNode('undatedDraft'),BNode('issuedEvaluation')
    for node,path,predicate,count in [(draft,DCT.issued,SH.maxCount,0),(final,R.issuedBy,SH.minCount,1)]:
        ps=BNode(str(node)+'Field');h.add((node,SH.property,ps));h.add((ps,SH.path,path));h.add((ps,predicate,Literal(count)))
    h.add((issued,SH['or'],rdf_list(h,'draftOrIssued',[draft,final])))
    for k,v in s['slots'].items():
        n=iri(v['slot_uri'])
        if str(n).startswith(str(R)):
            assert len(kinds[n])==1,(n,kinds[n])
            o.add((n,RDF.type,next(iter(kinds[n]))));annotate(n,v)
            if 'inverse' in v:o.add((n,OWL.inverseOf,iri(s['slots'][v['inverse']]['slot_uri'])))
            # Domain/range are only global when all actual uses justify them. Publish contextual ranges on restrictions.
    for c,v in s['classes'].items():
        n=term(c)
        if not str(n).startswith(str(R)):continue
        for k,u in v.get('slot_usage',{}).items():
            rng=u['range'];p=iri(s['slots'][k]['slot_uri'])
            if rng in s['classes'] and rng!='Thing':
                rest=BNode(c+'_'+k);o.add((n,RDFS.subClassOf,rest));o.add((rest,RDF.type,OWL.Restriction));o.add((rest,OWL.onProperty,p));o.add((rest,OWL.allValuesFrom,term(rng)))
    for name,e in s['enums'].items():
        scheme=R[name];o.add((scheme,RDF.type,SKOS.ConceptScheme))
        for key,z in e['permissible_values'].items():
            n=iri(z['meaning']);o.add((n,RDF.type,SKOS.Concept));o.add((n,SKOS.inScheme,scheme))
            string(o,n,SKOS.prefLabel,key if name=='FundingFallbackChoice' else z['title']);string(o,n,SKOS.definition,z['description'])
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    for graph,name in [(o,'ramo.owl.ttl'),(h,'ramo.shacl.ttl')]:
        path=out/name;path.write_text(graph.serialize(format='turtle').rstrip()+'\n',encoding='utf-8')
        from rdflib.compare import isomorphic
        assert isomorphic(graph,Graph().parse(str(path),format='turtle'))
    return s,o,h
if __name__=='__main__':build(sys.argv[1],sys.argv[2])
