let g=read_lines()?
let h=len(g)
let w=len(g[0])
var q=[]
var seen={}
var ans="stuck"
for y in range(h){for x in range(w){if g[y][x]=="S"{q=push(q,[x,y,0])
seen=put(seen,"{x},{y}",true)}}}
while len(q)>0{let c=q[0]
q=slice(q,1)
if g[c[1]][c[0]]=="E"{ans=str(c[2])
q=[]}else{for d in [[1,0],[-1,0],[0,1],[0,-1]]{let x=c[0]+d[0]
let y=c[1]+d[1]
if x>=0 and x<w and y>=0 and y<h and g[y][x]!="#" and not has(seen,"{x},{y}"){seen=put(seen,"{x},{y}",true)
q=push(q,[x,y,c[2]+1])}}}}
print(ans)
