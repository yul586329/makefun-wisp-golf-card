var m={}
for c in lower(read_input()?){if is_letter(c){m=update(m,c,0,fn(v){v+1})}}
for e in sort_by(entries(m),fn(e){pad_left(str(9999-e[1]),4,"0")+e[0]}){print("{e[0]} {e[1]}")}
