"""Validate actual generated Turtle with pySHACL. Input fixtures are synthetic."""
from pathlib import Path
from rdflib import Graph, Namespace, Literal, RDF, RDFS, OWL, SKOS, XSD
from pyshacl import validate
import sys
base=Path(sys.argv[1])
o=Graph().parse(base/'owl/ramo.owl.ttl');sh=Graph().parse(base/'subsidiary_models/shacl/ramo.shacl.ttl')
R=Namespace('https://w3id.org/ramo/');S=Namespace('http://rdfs.org/sioc/ns#');F=Namespace('http://xmlns.com/foaf/0.1/');T=Namespace('http://www.w3.org/2006/time#');E=Namespace('urn:example:')
assert (R.requestedResource,RDFS.label,Literal("Requested resource IRI",lang="en")) in o
assert (R.requestedResource,RDFS.comment,Literal("IRI of the resource requested.",lang="en")) in o
def fixture():
 g=Graph()
 for a,p in ((E.alex,E.alexPerson),(E.lee,E.leePerson)):
    g.add((a,RDF.type,S.UserAccount));g.add((a,S.account_of,p));g.add((p,RDF.type,F.Person));g.add((p,F.firstName,Literal('Alex' if p==E.alexPerson else 'Lee',datatype=XSD.string)));g.add((p,F.lastName,Literal('Example',datatype=XSD.string)))
 return g
def check(g,result):
 ok,_,detail=validate(g,shacl_graph=sh);assert ok==result,detail
def msg():
 g=fixture();g.add((E.notice,RDF.type,R.Message));g.add((E.notice,R.sender,E.alex));return g
check(msg(),True)
g=msg();g.add((E.notice,R.recipient,E.lee));check(g,True)
g=msg();g.remove((E.notice,R.sender,None));check(g,False)
g=msg();g.add((E.notice,R.sender,E.lee));check(g,False)
g=msg();g.set((E.notice,R.sender,E.alexPerson));check(g,False)
g=msg();g.add((E.notice,R.recipient,E.leePerson));check(g,False)
g=fixture();g.add((E.panel,RDF.type,R.EvaluationPanel));g.add((E.panel,Namespace('http://purl.org/dc/terms/').title,Literal('Synthetic panel',datatype=XSD.string)));g.add((E.panel,R.member,E.alex));check(g,True)
g.set((E.panel,R.member,E.alexPerson));check(g,False)
g=fixture();g.add((E.review,RDF.type,R.AccessEvaluation));g.add((E.review,R.evaluates,E.item));g.add((E.review,R.issuedBy,E.alex));check(g,True)
g.set((E.review,R.issuedBy,E.alexPerson));check(g,False)
g.remove((E.review,R.issuedBy,None));check(g,True)
g.add((E.review,Namespace('http://purl.org/dc/terms/').issued,Literal('2026-12-04T12:00:00Z',datatype=XSD.dateTime)));check(g,False)
g.add((E.review,R.issuedBy,E.alex));check(g,True)
g=Graph();g.add((E.item,RDF.type,R.RequestedItem));g.add((E.item,R.requestedResource,E.offer));g.add((E.item,R.fundingFallback,R.withdrawIfNotFunded));g.add((R.withdrawIfNotFunded,RDF.type,SKOS.Concept));check(g,True)
assert (R.withdrawIfNotFunded,SKOS.prefLabel,Literal('withdraw if not funded',lang='en')) in o and (R.withdrawIfNotFunded,RDF.type,SKOS.Concept) in o
assert (R.withdrawIfNotFunded,RDF.type,OWL.ObjectProperty) not in o
g.set((E.item,R.requestedResource,Literal('urn:example:offer')));check(g,False)
g=Graph();g.add((E.project,RDF.type,R.ProjectContext));D=Namespace('http://purl.org/dc/terms/')
g.add((E.project,D.title,Literal('A project',datatype=XSD.string)));g.add((E.project,D.description,Literal('Access objectives',datatype=XSD.string)));g.add((E.project,R.projectPeriod,E.period));g.add((E.period,RDF.type,T.Interval));g.add((E.period,T.hasBeginning,E.day));g.add((E.day,RDF.type,T.Instant));g.add((E.day,T.inXSDDate,Literal('2026-12-04',datatype=XSD.date)));check(g,True)
g.set((E.period,T.hasBeginning,Literal('2026-12-04',datatype=XSD.date)));check(g,False)
print('PASS: staging RDF + SHACL; 17 positive/negative fixture checks and named SKOS value assertions.')

# The direct external IRI and a structured external reference are two distinct uses.
V=Namespace('https://w3id.org/evorao/')
g=Graph();g.add((E.output,RDF.type,R.Output));g.add((E.output,R.externalReferenceRecord,E.ref))
g.add((E.ref,RDF.type,V.ExternalRelatedReference))
for key,val in [('reference','abc'),('referenceLabel','External record'),('referenceProviderPrefix','https://example.org/records/'),('referenceProviderName','Example provider')]:
 g.add((E.ref,V[key],Literal(val,datatype=XSD.string)))
check(g,True)
for key in ['reference','referenceLabel','referenceProviderPrefix','referenceProviderName']:
 old=next(g.triples((E.ref,V[key],None)));g.remove(old);check(g,False);g.add(old)
g=Graph();g.add((E.output,RDF.type,R.Output));g.add((E.output,R.externalReferenceIRI,E.other));check(g,True)
print('PASS: complete structured reference, four missing-field negatives and simple IRI.')
