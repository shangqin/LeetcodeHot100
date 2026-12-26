from html import escape
def illustration(x,pic):
 shapes=[]
 def line(a,b,c,d,arrow=False,col='#608491'):
  shapes.append(f'<path d="M{a} {b}L{c} {d}" fill="none" stroke="{col}" stroke-width="2" '+('marker-end="url(#arrow)"' if arrow else '')+'/>')
 def label(a,b,s,c='#193b4d',fs=15):
  shapes.append(f'<text x="{a}" y="{b}" fill="{c}" text-anchor="middle" font-size="{fs}" font-weight="600">{escape(str(s))}</text>')
 def node(a,b,s,r=16):
  hi=s.startswith('*')
  c='#006e63' if hi else '#436477'
  shapes.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{"#d9f2e9" if hi else "white"}" stroke="{c}" stroke-width="{2.4 if hi else 1.6}"/>')
  label(a,b+5,s.strip('*'),c)
 def rect(a,b,w,h,color):
  shapes.append(f'<rect x="{a}" y="{b}" width="{w}" height="{h}" rx="2" fill="{color}"/>')
 w,h=440,150
 if x in (42,84,11,739,121):
  arr={42:[3,0,2,0,4,1,2],84:[2,4,4,1,3],11:[1,5,2,4,3],739:[72,70,70,73,71],121:[8,5,9,2,6,7]}[x]
  base=68 if x==739 else 0
  dx=380/len(arr);dy=99/(max(arr)-base)
  if x==11:rect(30+1.5*dx,122-3*dy,3*dx,3*dy,'#b8e0f6')
  for i,t in enumerate(arr):
   a=30+i*dx;top=122-(t-base)*dy
   if x==42:
    u=min(max(arr[:i+1]),max(arr[i:]))-t
    if u:
     rect(a+1,top-u*dy,dx-2,u*dy,'#abd6ed');label(a+dx/2,top-u*dy/2+5,'+'+str(u))
   color='#007469' if (x==84 and i in (1,2) or x==11 and i in (1,4) or x==121 and i in (3,5) or x==739 and i==3) else '#8faeb7'
   if x==11:rect(a+dx/2-4,top,8,122-top,color)
   elif x==121:
    if i:line(a-dx/2,122-arr[i-1]*dy,a+dx/2,top)
    rect(a+dx/2-4,top-4,8,8,color)
   else:rect(a+1,top,dx-2,122-top,color)
   label(a+dx/2,141,t)
  line(28,122,412,122)
  if x==11:label(258,94,'3 × 3 = 9')
  if x==84:label(182,75,'2 × 4 = 8','white')
 elif x in (104,226,94,101,543,102,98,538,105,114,236,437,337,124,297,96):
  rows=[r.split('|') for r in pic.split('~')]
  h=48*len(rows);w=390
  def xy(i,j):
   if x==543:return [[(250,24)],[(177,72)],[(98,120),(255,120)],[(52,168),(144,168),(210,168),(301,168)]][i][j]
   return (w*(j+.5)/(2**i),24+i*48)
  for i,r in enumerate(rows):
   for j,t in enumerate(r):
    if i and t!='·':line(*xy(i-1,j//2),*xy(i,j))
  for i,r in enumerate(rows):
   for j,t in enumerate(r):
    if t!='·':node(*xy(i,j),t)
 elif x in (141,142,160,207,208):
  if x==160:
   h=122
   line(70,30,117,30,True);line(134,30,205,55,True);line(134,92,205,66,True);line(225,61,306,61,True)
   for a,b,t in [(70,30,'1'),(135,30,'2'),(135,92,'7'),(225,61,'*8'),(325,61,'*9')]:node(a,b,t)
   label(36,35,'A');label(36,97,'B')
  elif x==207:
   w=310;h=164
   line(83,26,143,68,True);line(227,26,167,68,True);line(155,81,155,120,True)
   for a,b,t in [(83,26,'*0'),(227,26,'*1'),(155,81,'2'),(155,139,'3')]:node(a,b,t)
  elif x==208:
   h=120
   line(65,60,131,60);line(131,60,204,60);line(204,60,291,25);line(204,60,291,95)
   for a,b,t in [(65,60,'根'),(131,60,'t'),(204,60,'e'),(291,25,'*a'),(291,95,'*n')]:node(a,b,t)
  else:
   h=106;seq='ABCD' if x==141 else 'ABCDE';entry=1 if x==141 else 2
   for i in range(1,len(seq)):line(55+(i-1)*82,32,55+i*82-19,32,True)
   right=55+82*(len(seq)-1);dest=55+82*entry
   shapes.append(f'<path d="M{right} 32 V85 H{dest} V52" stroke="#006e63" stroke-width="2" fill="none" marker-end="url(#arrow)"/>')
   for i,c in enumerate(seq):node(55+i*82,32,('*' if i==entry else '')+c)
 elif x in (56,253):
  spans=[(1,5),(2,3),(5,8),(7,9),(11,11)] if x==56 else [(1,6),(2,4),(4,8),(7,9)]
  w=448;h=33+len(spans)*24
  for j in range(1,12 if x==56 else 10):
   line(j*37,24,j*37,h-4,False,'#dde8ea');label(j*37,15,j)
  for j,(a,b) in enumerate(spans):
   y=36+j*24;rect(a*37,y-4,(b-a)*37,8,'#007469')
   for i in [a,b]:shapes.append(f'<circle cx="{i*37}" cy="{y}" r="5" stroke="#006e63" stroke-width="2" fill="{"white" if i==b and x==253 else "#006e63"}"/>')
 else:return ''
 return f'<svg class="drawing" viewBox="0 0 {w} {h}" style="width:min(100%,{w/16}em)" role="img" aria-label="{escape(pic.replace("*","").replace("~","；"))}"><defs><marker id="arrow" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6Z" fill="#436477"/></marker></defs>'+''.join(shapes)+'</svg>'
