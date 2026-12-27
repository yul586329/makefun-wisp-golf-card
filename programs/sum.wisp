var s=0
var c=0
for l in read_lines()?{match parse_int(l){ok(v)=>{s=s+v}
_=>{c=c+1}}}
print("{s} {c}")
