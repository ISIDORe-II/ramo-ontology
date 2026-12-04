import json,sys
from pathlib import Path
a,b=[json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:]]
assert a==b, "The authoring Sheet differs from the approved staging snapshot; review the semantic diff locally."
print("Native source matches staging.")
