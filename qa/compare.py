import sys
from pathlib import Path
from rdflib import Graph
from rdflib.compare import isomorphic
for name in ['owl/ramo.owl.ttl','subsidiary_models/shacl/ramo.shacl.ttl']:
    a,b=[Graph().parse(Path(p)/name) for p in sys.argv[1:]]
    assert isomorphic(a,b),name+' differs from the reviewed build'
print('Both RDF graphs match.')
