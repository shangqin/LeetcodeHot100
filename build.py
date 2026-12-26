from course import (load, title, meta, file, chapter, chapters, order, diff, root, url, version, asset, download, P, re, json)
import sys
import study
from draw import illustration
from notes import hints
from html import escape as e
D=load()
css=P("learn.css").read_text()+P("paper.css").read_text()
reader=P('reader.js').read_text()
fit=P('fit.js').read_text()
logo=re.search('<svg width="32".*?</svg>',P('lessons/sample.html').read_text()).group()
pdf=download if '--pages' in sys.argv else f'pdf/{asset}'
def page(name,body,js='',book=False):
 return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(name)} · HOT 100 C++ 算法讲义 {version}</title><style>{css}</style></head><body>{body}<script>{js}</script></body></html>'''
def bar(right):
 return f'<header class="top"><div class="wrap"><a class="brand" href="index.html">{logo} HOT 100 <small>C++ 算法讲义</small></a><div class="actions">{right}</div></div></header>'
def icon(x):
 return f'<em class="{meta[x]["difficulty"]}">{diff(x)}</em>'
def cells(s,sep):
 rows=s.split('~')
 matrix=len(rows)>1 and len({len(a.split(sep)) for a in rows})==1
 out='<div class="grid'+(' matrix' if matrix else '')+'">'
 for row in rows:
  tokens=row.split(sep)
  out+=f'<div class="cells" style="--cols:{len(tokens)};--wide:{len(tokens)*4.5}em">'
  for t in tokens:
   t=t.strip()
   cl='on' if t.startswith('*') else 'gap' if t in ('·','_','∅','空') else ''
   out+=f'<span class="val {cl}">{e(t[1:] if cl=="on" else t)}</span>'
  out+='</div>'
 return out+'</div>'
def highlight(code):
 def token(m):
  t=m[0]
  cl='cm' if t.startswith('//') else 'kw' if t in 'if while return static class public private struct void for else using do break continue const auto true false nullptr new delete'.split() else 'fn' if '(' in t or t[0] in "'\"" else 'ty'
  return f'<span class="{cl}">{e(t)}</span>'
 return re.sub(r"""//.*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|\b(?:if|while|return|static|class|public|private|struct|void|for|else|using|do|break|continue|const|auto|true|false|nullptr|new|delete|vector|int|long|double|char|short|size_t|pair|bool|queue|stack|deque|string|array|map|set|list|TreeNode|ListNode|Solution|unordered_map|unordered_set|priority_queue)\b""",token,e(code,quote=False)).replace('&amp;','&')
def h(i,name,anchor):
 return f'<h2 id="{anchor}"><b class="num">{i:02}</b>{e(name)}</h2>'
def walkthrough(steps):
 rows=[]
 for i,(label,grid,msg) in enumerate(steps,1):
  rows.append(f'<div class="walkstep"><strong>{i:02}　{e(label)}</strong><div>{cells(grid,",")}<p>{e(msg)}</p></div></div>')
 return '<div class="walk">'+''.join(rows)+'</div>'

def method(x,w,i):
 prose=h(i,w.name,f'q{x}m{i}')+''.join('<p>'+e(t)+'</p>' for t in w.ps)
 diagram='<h3 class="walktitle">跟着示例走一遍</h3>'+walkthrough(w.diagram) if w.diagram else ''
 code=f'''<div class="ref"><div class="line"><span>C++17　·　解法 {i:02}</span><button class="copy">复制代码</button></div><pre tabindex="0"><code>{highlight(w.code)}</code></pre></div><div class="cost"><div class="sizes"><span>时间　<b>{e(w.time)}</b></span><span>额外空间　<b>{e(w.space)}</b></span></div><p>{e(w.why)}</p></div>'''
 return prose,diagram,code
def lesson(d):
 x=d.x;ci,cn=chapter[x];n=len(d.ways)
 intro=f'''<div id="q{x}"><div class="unit">第 {ci:02} 章　{cn}</div><h1><span>{x}.</span>{title(x)}</h1><div class="meta">{icon(x)}<span>考点　{e(d.tags.replace("、"," · "))}</span></div><p>{e(d.task)}</p><div class="example"><div class="io">{e(d.example)}</div>{illustration(x,d.picture) or cells(d.picture,"|")}<p>{e(d.explain)}</p></div></div>'''
 body=[]
 used=set()
 for i,w in enumerate(d.ways,1):
  prose,diagram,code=method(x,w,i)
  guide=next((v for v in hints(w.code) if v not in used),None)
  if guide:
   used.add(guide)
   code+='<div class="guide"><strong>C++ 阅读提示　</strong>'+guide+'</div>'
  caption=f'<h3 class="print">解法 {i:02}　{e(w.name)}</h3>'
  if i==1:
   # Keep a tall example and a multi-row diagram on separate A4 pages.
   if x in {46,79,200}:
    body.extend([intro,prose+diagram])
   elif x in {4,21,226,543,437,337,124,78}:
    body.append(intro+prose)
    code=diagram+code
   else:
    body.append(intro+prose+diagram)
   body.append(caption+code)
  elif i<n or len(w.code.splitlines())>24:
   body.extend([prose+diagram,caption+code])
  else:
   body.append(prose+code)
 walk=h(n+1,d.heading,f'q{x}trace')
 frames=dots=''
 for i,(label,grid,msg) in enumerate(d.steps,1):
  pic=cells(grid,',')
  frames+=f'<div class="frame"><h3>{i} / {len(d.steps)}　{e(label)}</h3>{pic}<p>{e(msg)}</p></div>'
  dots+=f'<button class="dot" aria-label="第 {i} 步"></button>'
 walk+=f'<div class="stage"><div aria-live="polite">{frames}</div><div class="controls"><span>{dots}</span><button id="prev">上一步</button><button id="next" class="primary">下一步 →</button></div></div><div class="print">{walkthrough(d.steps)}</div>'
 if x in {155,160,200,79,300,64,70,416}:
  body.append(walk)
  walk=''
 rows=''.join(f'<tr><td>{i:02}　{e(w.name)}</td><td>{e(w.time)}</td><td>{e(w.space)}</td></tr>' for i,w in enumerate(d.ways,1))
 walk+=f'<h3>解法对照</h3><table><thead><tr><th>思路</th><th>时间</th><th>额外空间</th></tr></thead><tbody>{rows}</tbody></table>'
 walk+='<h3>怎样选择解法？</h3><p class="tradeoff">'+e(d.conclusion)+'</p>'
 walk+='<div class="note"><strong>易错点　</strong>'+e(d.trap)+'</div>'
 walk+=h(n+2,'合上代码，自己推一遍',f'q{x}quiz')
 questions=answers=''
 for i,(q,a) in enumerate(d.qs,1):
  walk+=f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>'
  questions+=f'<p><b>{i}.</b>　{e(q)}</p>';answers+=f'<p><b>{i}　</b>{e(a)}</p>'
 walk+=f'<div class="print quiz">{questions}<div class="solution">{answers}</div></div>'
 body.append(walk)
 sheets=''
 for i,b in enumerate(body,1):
  sheets+=f'''<article class="sheet" id="p{x}-{i}"><div class="phead"><span><b>HOT 100</b>　{ci:02}　{cn}</span><span>{x}. {title(x)}</span></div><div class="content">{b}</div><div class="pfoot"><a href="{url(x)}">原题　{url(x)[8:]}</a><span>本题 {i} / {len(body)}　　<b class="folio">C++17</b></span></div></article>'''
 return sheets
def link(x):return f'{x}. {title(x)}'
def site(d,sheets):
 x=d.x;ci,cn=chapter[x];idx=order.index(x)
 nav=f'<a href="#q{x}">题意与示例</a>'
 for i,(t,k) in enumerate([(f'解法 {j+1}',f'm{j+1}') for j in range(len(d.ways))]+[('分步图解','trace'),('动手自测','quiz')],1):
  nav+=f'<a href="#q{x}{k}"><b>{i:02}</b>{t}</a>'
 prev=order[idx-1]
 nxt=order[idx+1] if idx+1<len(order) else None
 before=f'<a href="{file(prev)}">← {link(prev)}</a>'
 after=f'<a href="{file(nxt)}">{link(nxt)} →</a>' if nxt else '<a href="index.html">返回目录 ↑</a>'
 side=f'<aside><a class="crumb" href="index.html#c{ci}">← {cn}</a><nav>{nav}</nav><a class="quick" href="index.html"><small>题目顺序</small>第 {idx+1} 题　/　100</a>'
 if nxt:side+=f'<a class="quick" href="{file(nxt)}"><small>下一题</small>{link(nxt)} →</a>'
 side+='</aside>'
 top=bar(f'<a href="index.html">目录</a><a href="{url(x)}" target="_blank" rel="noopener">原题 ↗</a><button class="primary" onclick="window.print()">打印本题</button>')
 content=top+'<div class="shell">'+side+'<main>'+sheets+f'<p class="help">代码按力扣 C++17 接口编写。每次选择一种解法，平台提供标准库和题目约定的节点定义。<a href="{pdf}">下载全书 PDF {version} ↗</a></p><div class="tail">{before}{after}</div></main></div>'
 (root/file(x)).write_text(study.detail(page(link(x),content,reader+fit), x))
def sample():
 s=P('lessons/sample.html').read_text()
 for i in range(1,7):
  s=s.replace(f'两数之和　·　{i} / 6',f'本题 {i} / 6　　<b>{i+5:03}</b>')
 P('tmp/numbered.html').write_text(s)
 s=P('lessons/sample.html').read_text()
 s=s.replace('C++ 算法讲义</title>',f'C++ 算法讲义 {version}</title>').replace('<div class="foot">',f'<div class="foot"><a href="{pdf}">PDF {version} ↓</a>')
 s=s.replace('class="brand" href="#start"','class="brand" href="index.html"').replace('<div class="tools">','<div class="tools"><a href="index.html">目录</a>').replace('<a href="#start">回到顶部 ↑</a>',f'<a href="{file(448)}">下一题　448 →</a>')
 (root/file(1)).write_text(study.detail(s, 1))
def art():
 bars=[41,68,32,90,75,125,58,154,104,189]
 s='<svg viewBox="0 0 320 226" role="img" aria-label="柱状数组与扫描路径">'
 for i,y in enumerate(bars):
  x=6+i*31
  fill='#edb883' if i==5 else '#007466' if i in (3,7,9) else '#c4e6dd'
  s+=f'<rect x="{x}" y="{201-y}" width="24" height="{y}" rx="4" fill="{fill}"/><text x="{x+12}" y="218" text-anchor="middle" font-size="11" font-family="Menlo,monospace" fill="#527070">{i}</text>'
 s+='<path d="M18 148H49V121H111V98H173V64H235V36H297V5" stroke="#184150" fill="none" stroke-dasharray="4 4" stroke-width="1.7"/>'
 return s+'</svg>'
def home():
 easy,mid,hard=[sum(diff(x)==k for x in order) for k in ('简单','中等','困难')]
 labels={'task':'题意与示例','pairs':'双重循环','sort':'排序与双指针','twice':'两遍哈希表','once':'一遍哈希表','cost':'最优性与取舍','quiz':'动手自测'}
 for x,d in D.items():
  labels.update({f'q{x}':'题意与示例', f'q{x}trace':d.heading, f'q{x}quiz':'动手自测'})
  labels.update({f'q{x}m{i}':w.name for i,w in enumerate(d.ways,1)})
 opts=nav=blocks=''
 for i,(name,group) in enumerate(chapters,1):
  opts+=f'<option value="c{i}">{name}</option>'
  nav+=f'<a href="#c{i}"><b>{i:02}</b>{name}</a>'
  blocks+=f'<section class="topic" id="c{i}"><div class="row"><h2><span class="num">{i:02}</span>{name}</h2><small>{len(group)} 题</small></div>'
  for x in group:
   tags=D[x].tags if x in D else '枚举、排序、双指针、哈希表'
   blocks+=f'<div class="entry" data-level="{diff(x)}" data-id="{x}" title="{e(name+" "+meta[x]["title"])}"><a class="lesson-link" href="{file(x)}"><span class="id">{x}</span><strong>{title(x)}</strong><span class="tags">{e(tags)}</span>{icon(x)}</a>{study.controls(x)}</div>'
  blocks+='</section>'
 body=bar(f'<a href="https://leetcode.cn/problem-list/2cktkvj/" target="_blank" rel="noopener">力扣题单 ↗</a><a href="{pdf}" class="btn">PDF {version} ↓</a>')
 body+=f'''<main class="home"><div class="hero"><div><div class="unit">14 个专题　 /　 {easy} 简单　 {mid} 中等　 {hard} 困难</div><h1>从第一种解法开始</h1><p id="welcome">用同一组数据走过不同解法，看看哪一步省了时间，哪一步省了空间。按章学习，或从一道你正想解决的题开始。</p><div class="resume-line"><a class="btn" id="resume" href="{file(1)}">从两数之和开始 →</a><span id="resume-detail"></span></div></div>{study.SUMMARY}</div>
<div class="filters"><input id="search" type="search" placeholder="搜索题号、题名或知识点" aria-label="搜索题目"><select id="subject" aria-label="专题"><option value="">全部专题</option>{opts}</select><select id="level" aria-label="难度"><option value="">全部难度</option><option>简单</option><option>中等</option><option>困难</option></select>{study.FILTERS}<button id="clear">重置</button><output>100 / 100</output></div>
<div class="homegrid"><aside><nav>{nav}</nav></aside><div>{blocks}<p id="empty" hidden>没有匹配的题目。请更换关键词或重置筛选。</p><p class="help">题号与难度来自力扣热题 HOT 100 题单 2cktkvj。讲解与例题为独立编写。会员题 253 采用自编的会议排期问题。每道题可单独打印。</p></div></div></main>'''
 (root/'index.html').write_text(study.enhance(page('学习目录',body+study.DIALOG,reader), labels))
def front(pages,total):
 cover=f'<article class="sheet"><div class="phead"><b>HOT 100　 /　 C++17</b><span>算法学习讲义　　 {version}</span></div><div class="content">'
 cover+='<h1 class="booktitle">力扣热题 100 讲</h1><h2 style="margin:0;color:#006e63">从第一种解法开始</h2>'
 cover+='<div style="display:flex;align-items:center;gap:10mm;margin:10mm 0 7mm"><div style="flex:1"><p>从一组具体的输入出发，先写出能算对的方法，再找出重复的工作。每次改进都可以回到原来的例子，看看哪些操作可以省掉。</p><p>先手算，再读代码。试着解释循环里的变量各自代表什么，最后用反例检查自己的推理。</p></div><div style="width:44%">'+art()+'</div></div>'
 cover+=f'<div class="cost"><div class="sizes"><b>100 道题</b><b>{sum(len(d.ways) for d in D.values())+4} 份 C++17 实现</b><b>{total} 页</b></div></div><h3>专题导览</h3><div class="coverlist">'
 for i,(cn,group) in enumerate(chapters,1):
  cover+=f'<a><b>{i:02}</b>{cn}<span style="float:right">{pages[group[0]]}</span></a>'
 cover+='</div><p style="font-size:9pt;color:#526879;margin-top:9mm">根据力扣题单 2cktkvj 编排。题意以教学语言重述，会员题 253 使用自编例题。代码按力扣接口独立提交，默认提供标准库、标准命名空间和题目约定的节点类型。</p></div><div class="pfoot"><a href="https://leetcode.cn/problem-list/2cktkvj/">leetcode.cn/problem-list/2cktkvj/</a><b>001</b></div></article>'
 for i in range(4):
  cover+=f'<article class="sheet"><div class="phead"><b>HOT 100　 /　 学习目录</b><span>题号　　 题名　　 专题　　 难度　　 起始页</span></div><div class="content">'
  for j,x in enumerate(order[i*25:i*25+25]):
   ci,cn=chapter[x]
   first=' first' if not j or chapter[order[i*25+j-1]][0]!=ci else ''
   cover+=f'<div class="tocrow{first}"><b>{x}</b><span>{title(x)}</span><small>{ci:02} {cn}</small>{icon(x)}<b>{pages[x]}</b></div>'
  cover+=f'</div><div class="pfoot"><span>第 {i*25+1} — {i*25+25} 题　 /　 共 100 题</span><b>{i+2:03}</b></div></article>'
 return cover
def build():
 root.mkdir(exist_ok=True)
 P('tmp').mkdir(exist_ok=True)
 sample();home()
 pages={1:6};p=12;book='';expected={}
 for x,d in D.items():
  sheets=lesson(d);site(d,sheets)
  expected[file(x)]=[w.code for w in d.ways]
  pages[x]=p
  for k in range(sheets.count('class="sheet"')):
   sheets=sheets.replace('class="folio">C++17',f'class="folio">{p:03}',1);p+=1
  book+=sheets
 P('tmp/pages.json').write_text(json.dumps(pages))
 P('tmp/expect.json').write_text(json.dumps(expected))
 chunks=re.findall(r'<article class="sheet".*?</article>',book,re.S)
 assert len(chunks)==p-12
 paths=[]
 for i,part in enumerate([front(pages,p-1)]+[''.join(chunks[j:j+24]) for j in range(0,len(chunks),24)]):
  path=f'tmp/part{i:02}'
  P(path+'.html').write_text(page('力扣热题 100 讲',part,fit))
  paths.append(path)
 P('tmp/paths.json').write_text(json.dumps(paths))
 print(p-1,'pages')
if __name__=='__main__':build()
