print("A\tB\tA&B\tA|B\tA^B")
for a in [0,1]:
    for b in [0,1]:
        print(a,"\t",b,"\t",a&b,"\t",a|b,"\t",a^b)