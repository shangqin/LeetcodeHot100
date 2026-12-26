from course import P, json, order, chapters, title, version, asset, root
from pypdf import PdfWriter,PdfReader
from pypdf.annotations import Link
pages={int(k):v for k,v in json.loads(P('tmp/pages.json').read_text()).items()}
rects=json.loads(P('tmp/rect.json').read_text())
assert len(rects)==114
out=PdfWriter()
files=json.loads(P('tmp/paths.json').read_text())
for f in files[:1]+['tmp/sample']+files[1:]:
 r=PdfReader(f+'.pdf')
 assert len(r.pages)==(6 if f=='tmp/sample' else P(f+'.html').read_text().count('<article class="sheet"')),f
 out.append(r,import_outline=False)
assert len(out.pages)==len(json.loads(P('tmp/metrics.json').read_text()))+6
def go(src,box,dest):
 a=out.pages[src].mediabox
 out.add_annotation(page_number=src,annotation=Link(rect=tuple(float(z)*float(d) for z,d in zip(box,[a.width,a.height]*2)),target_page_index=dest-1))
out.add_outline_item('专题导览',0)
out.add_outline_item('题目目录',1)
for i,(name,group) in enumerate(chapters):
 go(0,rects[i],pages[group[0]])
 ch=out.add_outline_item(f'{i+1:02}　{name}',pages[group[0]]-1)
 for x in group:
  out.add_outline_item(f'{x}. {title(x)}',pages[x]-1,parent=ch)
for i,x in enumerate(order):
 go(1+i//25,rects[i+14],pages[x])
 for pi in range(pages[x]-1,pages[order[i+1]]-1 if i<99 else len(out.pages)):
  go(pi,(.075,.918,.46,.974),2+i//25)
out.add_metadata({'/Title':f'力扣热题 100 讲 · C++17 算法讲义 {version}','/Subject':f'14 个专题，100 道题，{4+sum(map(len,json.loads(P("tmp/expect.json").read_text()).values()))} 份实现','/Author':'HOT 100 学习手册'})
target=root/'pdf'/asset
target.parent.mkdir(exist_ok=True,parents=True)
out.write(target)
r=PdfReader(target)
print('pages',len(r.pages),'outlines',len(r.outline),'size',target.stat().st_size)
for i,x in enumerate(order):
 p=r.pages[1+i//25]
 links=[a.get_object() for a in p['/Annots'] if '/Dest' in a.get_object()]
 assert len(links)==25
 assert links[i%25]['/Dest'][0].idnum==r.pages[pages[x]-1].indirect_reference.idnum
assert all(abs(float(p.mediabox.width)-595)<1 and abs(float(p.mediabox.height)-842)<1 for p in r.pages)
