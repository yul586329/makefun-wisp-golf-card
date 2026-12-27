let ls=read_lines()?
let n=parse_int(ls[0])?
for i in range(1,n+1){var o=""
for r in slice(ls,1){let p=split(r," ")
if i%parse_int(p[0])?==0{o=o+p[1]}}
print(if o==""{str(i)}else{o})}
