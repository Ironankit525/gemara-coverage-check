"""Check these seven examples offline. Pass a path to the pinned Gemara checkout."""
import json
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
spec = Path(sys.argv[1]).resolve()
def vet(file, kind, reject=False):
    run = subprocess.run(["cue", "vet", "-c", "-d", "#" + kind, ".", str(file)],
                         cwd=spec, capture_output=True, text=True)
    if reject:
        if run.returncode == 0 or "_applicabilityValidation" not in run.stderr:
            raise SystemExit("Expected an applicability error. " + run.stderr)
        print("Rejected undeclared applicability group")
    elif run.returncode:
        raise SystemExit(run.stderr)

docs = {}
for file in sorted(root.glob("[1-7]-*.json")):
    doc = json.loads(file.read_text())
    kind = doc["metadata"]["type"]
    vet(file, kind)
    docs[doc["metadata"]["id"]] = doc
    print("Valid", kind)

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def entry(ref, name, collection):
    return (ref["reference-id"] == docs[name]["metadata"]["id"] and
            ref["entries"][0]["reference-id"] == docs[name][collection][0]["id"])

control = docs["CHECK"]["controls"][0]
ar = control["assessment-requirements"][0]
evaluation = docs["EVAL"]["evaluations"][0]
assessment = evaluation["assessment-logs"][0]
audit = docs["AUDIT"]["results"][0]
policy = docs["POL"]["imports"]["catalogs"][0]
require(entry(docs["THREAT"]["threats"][0]["capabilities"][0], "CAP", "capabilities"), "Capability link")
require(entry(control["guidelines"][0], "GUIDE", "guidelines"), "Guidance link")
require(entry(control["threats"][0], "THREAT", "threats"), "Threat link")
require(policy["reference-id"] == "CHECK" and policy["applicability"] == ar["applicability"] == assessment["applicability"], "Scope")
require(evaluation["control"] == {"reference-id":"CHECK", "entry-id":control["id"]}, "Control link")
require(assessment["requirement"] == {"reference-id":"CHECK", "entry-id":ar["id"]}, "Requirement link")
require(entry(audit["criteria-reference"], "CHECK", "controls"), "Criteria link")
require(audit["evidence"][0]["source"] == {"reference-id":"EVAL", "entry-id":ar["id"]}, "Audit evidence")
data = assessment["evidence"][0]["payload"]
require(data["inputs"] == [70.9, 71.0, 71.1], "Boundary inputs")
require([x >= 71 for x in data["inputs"]] == data["inclusive"], "Inclusive outcomes")
require([x > 71 for x in data["inputs"]] == data["strict"], "Strict outcomes")
require(data["inclusive"] != data["strict"] and assessment["result"] == "Failed", "Expected disagreement")
print("Selected example links and three comparison pairs verified")
with TemporaryDirectory() as temp:
    file = Path(temp) / "changed.json"
    changed = deepcopy(docs["CHECK"])
    changed["controls"][0]["assessment-requirements"][0]["applicability"] = ["sdk-px"]
    file.write_text(json.dumps(changed))
    vet(file, "ControlCatalog", reject=True)
    changed = deepcopy(docs["CHECK"])
    ref = changed["controls"][0]["threats"][0]
    ref["entries"][0]["reference-id"] = "T9"
    file.write_text(json.dumps(changed))
    vet(file, "ControlCatalog")
    require(not entry(ref, "THREAT", "threats"), "Expected missing threat")
    print("CUE accepted the external identifier. The separate lookup caught missing T9.")
