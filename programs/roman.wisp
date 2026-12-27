let v={I:1,V:5,X:10,L:50,C:100,D:500,M:1000}
var s=0
for l in read_lines()?{for i in range(len(l)){let a=v[l[i]]
s=s+if i+1<len(l) and a<v[l[i+1]]{0-a}else{a}}}
var o=""
for p in [[1000,"M"],[900,"CM"],[500,"D"],[400,"CD"],[100,"C"],[90,"XC"],[50,"L"],[40,"XL"],[10,"X"],[9,"IX"],[5,"V"],[4,"IV"],[1,"I"]]{while s>=p[0]{o=o+p[1]
s=s-p[0]}}
print(o)
