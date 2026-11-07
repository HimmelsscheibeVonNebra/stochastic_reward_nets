#!/usr/bin/env python3
"""Extract the supplied runtime without executing the unrelated storage example."""
import hashlib,json,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
archive=ROOT/'src/srn_model/tools/SRN-실행환경.zip'
target=ROOT/'src/srn_model/tools/extracted/environment'
target.mkdir(parents=True,exist_ok=True)
with zipfile.ZipFile(archive) as z:
    for item in z.infolist():
        name=item.filename.replace('\\','/')
        rel=Path(name)
        if rel.is_absolute() or '..' in rel.parts:raise ValueError(name)
        p=target/rel
        if item.is_dir():p.mkdir(parents=True,exist_ok=True)
        else:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(item))
(target/'archive_provenance.json').write_text(json.dumps(dict(archive=str(archive),
    sha256=hashlib.sha256(archive.read_bytes()).hexdigest()),indent=2)+'\n')
print(target/'Mercury6.2.jar')
