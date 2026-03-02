t=int(input("Enter time in seconds"))
m=t//60
s=t%60
h=m//60
m=m%60
print(h,":",m,":",s)