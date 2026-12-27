let ls=read_lines()?
var g=slice(ls,1)
let h=len(g)
let w=len(g[0])
for _ in range(parse_int(ls[0])?){var o=[]
for y in range(h){var r=""
for x in range(w){var c=0
for dy in [-1,0,1]{for dx in [-1,0,1]{let a=x+dx
let b=y+dy
if (dx!=0 or dy!=0) and a>=0 and a<w and b>=0 and b<h and g[b][a]=="#"{c=c+1}}}
r=r+if c==3 or (c==2 and g[y][x]=="#"){"#"}else{"."}}
o=push(o,r)}
g=o}
for r in g{print(r)}
