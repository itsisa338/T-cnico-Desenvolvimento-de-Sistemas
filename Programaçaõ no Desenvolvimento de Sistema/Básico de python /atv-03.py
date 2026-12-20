x = input ("insira um numero: ")
y = []
while ( x != 0):
  y.append (float(x))
  x = float (input ("insira outro valor: "))
c = 0
p = 0
for n in y:
  if (n > 5):
    c=c+1
  if (n % 2 != 1):
    p=p+1
print ("quantidade de numeros maiores que 5: " , c)
print ("quantidade de numeros pares: " , p)
    

