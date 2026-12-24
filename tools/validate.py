"""Offline checks for structure, SHA-256 manifest, local links, and worked example trace."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT=Path(__file__).resolve().parents[1]
REQUIRED=("README.md","README.en.md","Design/README.md","Design/GUIA-MESTRE.md",
          "Design/METODOS.md","Design/GATES.md","DEV/README.md","Release/README.md",
          "examples/README.md","examples/design/requisitos.csv","examples/design/trace.csv",
          "examples/release/gates.json","examples/evidence/TEST-RESULT.txt","SECURITY.md",
          "modules/cad-mecanica/README.md","modules/cad-mecanica/example/Release/MANIFESTO.csv")
STATUS={"ACEITO","BLOQUEADO","PLANEJADO","REJEITADO","EM EXECUÇÃO","ACEITO COM CONDIÇÃO"}
def files(root):
    return {p.relative_to(root).as_posix():p for p in root.rglob("*")
            if p.is_file() and p.relative_to(root).as_posix()!="SHA256SUMS.txt"
            and not any(part in {"__pycache__",".git"} for part in p.relative_to(root).parts)
            and not p.name.endswith(".pyc")}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def validate(root):
    errors=[]
    # Reject symbolic links before opening files or hashing their contents.
    # Path.rglob() does not recurse into directory symlinks by default.
    for path in root.rglob("*"):
        rel=path.relative_to(root)
        if any(part in {"__pycache__", ".git"} for part in rel.parts):
            continue
        if path.is_symlink():
            errors.append("symbolic link not permitted: "+rel.as_posix())
    if errors:
        return errors,0
    current=files(root)
    for name in REQUIRED:
        if name not in current: errors.append("missing: "+name)
    manifest=root/"SHA256SUMS.txt"
    if not manifest.is_file():errors.append("manifest missing")
    else:
        expected={}
        for i,line in enumerate(manifest.read_text(encoding="utf-8").splitlines(),1):
            m=re.fullmatch(r"([0-9a-f]{64})  (.+)",line)
            if not m:errors.append(f"manifest line {i} invalid");continue
            if m[2] in expected:errors.append("manifest duplicate: "+m[2])
            expected[m[2]]=m[1]
        if set(expected)!=set(current):errors.append("manifest inventory differs")
        for name,val in expected.items():
            if name in current and digest(current[name])!=val:errors.append("hash mismatch: "+name)
    for name,path in current.items():
        if path.suffix==".md":
            s=path.read_text(encoding="utf-8")
            for link in re.findall(r'\]\(([^\s)]+)\)|(?:src|href)="([^"]+)"',s):
                target=next((x for x in link if x),"")
                target=unquote(target.split("#",1)[0])
                if not target or re.match(r"^(?:https?://|mailto:)",target):continue
                if target.startswith("/") or ":" in target:
                    errors.append("unsupported local reference: "+name);continue
                target_path=(path.parent/target).resolve()
                if not target_path.is_relative_to(root.resolve()) or not target_path.exists():
                    errors.append("broken link: "+name+" -> "+target)
    try:
        with (root/"examples/design/requisitos.csv").open(newline="",encoding="utf-8") as f: req=list(csv.DictReader(f))
        with (root/"examples/design/trace.csv").open(newline="",encoding="utf-8") as f: trace=list(csv.DictReader(f))
        ids={x["id"] for x in req}
        if len(ids)!=len(req): errors.append("duplicate requirement ID")
        tests=(root/"examples/tests/test_telemetry.py").read_text(encoding="utf-8")
        if {x["requirement_id"] for x in trace}!=ids:errors.append("trace coverage differs")
        for row in trace:
            target=(root/row["evidence_path"]).resolve()
            valid_evidence=target.is_relative_to(root.resolve()) and target.is_file()
            if not valid_evidence:errors.append("trace evidence missing or outside repository")
            if row["test_id"].replace("-","_") not in tests:errors.append("trace test absent")
            if row["status"] not in STATUS:errors.append("invalid trace status")
            if row["status"]=="ACEITO" and valid_evidence and not re.search(r"^test_"+re.escape(row["test_id"].replace("-","_"))+r"_[^\n]+[.][.][.] ok$", target.read_text(encoding="utf-8"),re.M):errors.append("accepted trace missing test result")
        gates=json.loads((root/"examples/release/gates.json").read_text())
        if [x["id"] for x in gates["gates"]]!=[f"G{i}" for i in range(7)]:errors.append("invalid gate sequence")
        for g in gates["gates"]:
            if g["decision"] not in STATUS:errors.append("invalid gate status")
            if g["decision"]=="ACEITO":
                evidence=(root/(g["evidence"] or "")).resolve()
                if not evidence.is_relative_to(root.resolve()) or not evidence.is_file():errors.append("accepted gate without evidence")
        if any(g["decision"]=="ACEITO" for g in gates["gates"] if g["id"] in {"G5","G6"}):
            errors.append("educational example cannot assert production gates")
    except (OSError,ValueError,KeyError,TypeError) as e:
        errors.append("malformed example metadata: "+type(e).__name__)
    # The CAD extension is deliberately documentary; no machine-ready artifacts.
    cad="modules/cad-mecanica/"
    if any(n.lower().endswith((".nc",".gcode",".tap",".stl",".dwg",".dxf",".sldprt",".sldasm")) for n in current if n.startswith(cad)):
        errors.append("unexpected CAD or fabrication payload")
    try:
        with (root/(cad+"example/Release/MANIFESTO.csv")).open(newline="",encoding="utf-8") as f:
            planned=list(csv.DictReader(f))
        if not planned or any(x["status"]!="PLANEJADO" or x["approver"] or x["sha256"] for x in planned):
            errors.append("CAD documentary example must not claim release")
    except (OSError,ValueError,KeyError): 
        errors.append("CAD manifest malformed")
    return errors,len(current)
if __name__=="__main__":
    errors,count=validate(ROOT)
    if errors:
        print("\n".join(errors),file=sys.stderr)
        raise SystemExit(1)
    print(f"PASS: {count} files; manifest, structure, local links, trace and gates verified")
