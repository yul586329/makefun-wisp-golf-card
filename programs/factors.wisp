for l in read_lines()?{var n=parse_int(l)?
var o=[]
var d=2
while d*d<=n{var c=0
while n%d==0{n=n/d
c=c+1}
if c>0{o=push(o,if c>1{"{d}^{c}"}else{str(d)})}
d=d+1}
if n>1{o=push(o,str(n))}
let j=join(o," * ")
print("{l} = {j}")}
