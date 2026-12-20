x = input ("digite uma palavra: ")

if ("a" in x):
   print ("possuiu A")
else :
    print ("não possui A")
c=0
for l in x:
 if (l == "a"):
        c=c+1
print ("numero de caracteres:" , len(x))
print ("numero de 'a': " , c)
