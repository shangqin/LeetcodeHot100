from course import P, root, file, order, asset
from zipfile import ZipFile,ZIP_DEFLATED
archive=P('hot100-offline.zip')
files=[root/'index.html']+[root/file(x) for x in order]+[root/'pdf'/asset]
with ZipFile(archive,'w',compression=ZIP_DEFLATED,compresslevel=6) as z:
 for f in files:z.write(f,'hot100/'+str(f.relative_to(root)))
with ZipFile(archive) as z:
 assert z.testzip()==None
 assert len(z.namelist())==102
 z.extractall('tmp/offline')
 for f in files:
  target=P('tmp/offline/hot100')/f.relative_to(root)
  assert target.read_bytes()==f.read_bytes()
print(archive,archive.stat().st_size)
