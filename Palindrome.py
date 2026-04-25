palavra = list(input())
lista = []
print(palavra)
for i in range(len(palavra)-1, -1, -1):
    lista.append(palavra[i])
    
print(lista)
    
if (lista == palavra):
    print('true')
else:
    print('false')