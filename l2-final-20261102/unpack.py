"""Verify and unpack this portable multipart L2_final snapshot with Python 3 stdlib."""
import hashlib,json,pathlib,tarfile
root=pathlib.Path(__file__).resolve().parent
info=json.loads((root/'parts.json').read_text(encoding='utf-8'))
target=root/info['archive_name']
whole=hashlib.sha256()
if not target.exists():
    temporary=root/(info['archive_name']+'.partial')
    with temporary.open('wb') as out:
        for part in info['parts']:
            path=root/part['name']; data=path.read_bytes()
            if len(data)!=part['bytes'] or hashlib.sha256(data).hexdigest()!=part['sha256']:
                raise SystemExit('Missing/corrupt part: '+part['name'])
            whole.update(data);out.write(data)
    if whole.hexdigest()!=info['archive_sha256']:
        raise SystemExit('Archive hash mismatch')
    temporary.replace(target)
else:
    with target.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):whole.update(block)
    if whole.hexdigest()!=info['archive_sha256']:raise SystemExit('Existing archive hash mismatch')
destination=root/info['extract_dir']
if destination.exists():
    raise SystemExit(info['extract_dir']+'/ already exists. Move it away first.')
with tarfile.open(target,'r:gz') as t:
    members=t.getmembers()
    for m in members:
        p=pathlib.PurePosixPath(m.name)
        if p.is_absolute() or '..' in p.parts or not (m.isfile() or m.isdir()) or p.parts[0]!=info['extract_dir']:
            raise SystemExit('Unsafe archive member: '+m.name)
    t.extractall(root,members=members,**({"filter":"data"} if hasattr(tarfile,"data_filter") else {}))
n=sum(1 for p in destination.rglob('*') if p.is_file())
if n!=info['files']:raise SystemExit('File count mismatch: %d != %d'%(n,info['files']))
print('Ready:',destination,'Books:',info['books'],'Units:',info['units'],'Files:',n)
