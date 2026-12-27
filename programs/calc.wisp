for l in read_lines()?{var i=0
fn num(){var n=0
while i<len(l) and is_digit(l[i]){n=n*10+parse_int(l[i])?
i=i+1}
return n}
fn fac(){if l[i]=="("{i=i+1
let v=expr()
i=i+1
return v}
return num()}
fn term(){var v=fac()
while i<len(l) and l[i]=="*"{i=i+1
v=v*fac()}
return v}
fn expr(){var v=term()
while i<len(l) and (l[i]=="+" or l[i]=="-"){let op=l[i]
i=i+1
let w=term()
v=if op=="+"{v+w}else{v-w}}
return v}
print(expr())}
