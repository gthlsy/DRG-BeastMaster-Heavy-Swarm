"""Restore the tracked 0.6.4 cooked mod assets from the verified release."""
from pathlib import Path
from hashlib import sha256
import re,struct,zlib
root=Path(__file__).resolve().parent
data=(root/'releases/BeastMaster_Praetorian_v0.6.4_Bulk_P.pak').read_bytes()
if sha256(data).hexdigest()!='041d5d733fdf123c575b486a032a78f6fb1e51407777dc9d1d7f98af35101ee2':
    raise ValueError('Expected the original v0.6.4 PAK')
dest=root/'assets/FSD/Content/GameElements/KPI/Perks/BeastMaster'
entries=re.findall(rb'([A-Za-z0-9_]+\.(?:uasset|uexp))\x00',data[49525:])
if len(set(entries))!=20:raise ValueError(entries)
offset=0
for name in entries:
    _,size,raw,method=struct.unpack_from('<QQQI',data,offset)
    offset+=73
    block=zlib.decompress(data[offset:offset+size])
    offset+=size
    if method!=1 or len(block)!=raw:raise ValueError(name)
    dest.mkdir(parents=True,exist_ok=True)
    path=dest/name.decode()
    if path.exists():
        if path.read_bytes()!=block:raise ValueError(f'Local edits in {path}')
    else:path.write_bytes(block)
print('Verified',len(entries),'files')
