from chapters import chapters,order
import re,json
from pathlib import Path as P
from types import SimpleNamespace as Obj
meta={int(q['questionFrontendId']):q for q in json.load(open('list.json'))}
assert set(meta)==set(order) and len(order)==100
version=P('VERSION').read_text().strip()
assert re.fullmatch(r'v[0-9]+(?:[.][0-9]+)+',version)
asset=f'LeetcodeHot100-{version}.pdf'
download=f'https://github.com/shangqin/LeetcodeHot100/releases/download/{version}/{asset}'
root=P('output')
chapter={x:(i+1,title) for i,(title,group) in enumerate(chapters) for x in group}
title=lambda x:meta[x]['translatedTitle']
url=lambda x:'https://leetcode.cn/problems/'+meta[x]['titleSlug']+'/'
file=lambda x:f"{x:03}-{meta[x]['titleSlug']}.html"
diff=lambda x:{'EASY':'简单','MEDIUM':'中等','HARD':'困难'}[meta[x]['difficulty']]
def parse(x):
 s=P(f'lessons/{x}.txt').read_text().strip()
 parts=re.split(r'^@',s,flags=re.M)
 intro=parts.pop(0).strip().splitlines()
 assert len(intro)==5,intro[:1]
 tails=parts[-1].split('\n!',1)
 parts[-1],tail=tails
 ways=[]
 for p in parts:
  intro1,info=p.split('\n#',1)
  name,*paras=intro1.strip().splitlines()
  cost,code=info.strip().split('\n',1)
  t,space,why=cost.split('|',2)
  ways.append(Obj(name=name,ps=paras,time=t,space=space,why=why,code=code.strip()))
 tail,_,test=tail.partition('\n=')
 trace,trap,*questions=tail.strip().split('\n?')
 heading,*steps=trace.splitlines()
 steps=[z.split('|',2) for z in steps if z]
 qs=[a.split('|',1) for a in questions]
 assert len(ways)>=2 and len(steps)>=3 and len(qs)>=2 and all(len(z)==3 for z in steps) and all(len(z)==2 for z in qs),(len(ways),len(steps),qs)
 return Obj(x=x,tags=intro[0],task=intro[1],example=intro[2],explain=intro[3],picture=intro[4],ways=ways,heading=heading,steps=steps,trap=trap,qs=qs,test=test)
def load():
 data={}
 for x in order[1:]:
  data[x]=parse(x)
 return data
if __name__=='__main__':
 data=load()
 print(len(data),sum(len(d.ways) for d in data.values()))
 print('missing', [x for x in order[1:] if x not in data], 'no tests',[x for x,d in data.items() if not d.test])
 print('longest',sorted((len(w.code.splitlines()),x) for x,d in data.items() for w in d.ways)[-12:])
