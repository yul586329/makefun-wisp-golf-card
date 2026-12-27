let n=parse_int(read_lines()?[0])?
var g=[]
for i in range(n*n){g=push(g,0)}
var x=0
var y=0
var dx=1
var dy=0
for i in range(1,n*n+1){g=put(g,y*n+x,i)
var a=x+dx
var b=y+dy
if a<0 or a>=n or b<0 or b>=n or g[b*n+a]>0{let t=dx
dx=0-dy
dy=t
a=x+dx
b=y+dy}
x=a
y=b}
for r in range(n){var o=""
for c in range(n){o=o+pad_left(str(g[r*n+c]),len(str(n*n))+1)}
print(slice(o,1))}
