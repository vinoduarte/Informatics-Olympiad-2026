teste = 1
while True:
    n = int(input())
    if n == 0:
        break
    ingressos = list(map(int, input().split()))

    for i in range(len(ingressos)):
        if (ingressos[i] == i+1):
            print("Teste %d" % teste)
            print(ingressos[i])
            print()
            teste += 1