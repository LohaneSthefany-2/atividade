numeros=[]
for i in range(6):
    num=int(input(f"digite o {i+1}° numero: "))
    numeros.append(num)
posição=int(input("digite a posiçao que queira saber: "))
if posição in numeros:
  print(numeros.index(posição))
else:
    print("a posiçao desejada não está na lista.")
    
