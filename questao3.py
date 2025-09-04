# questao3.py
frase = input("Digite uma frase: ").lower()
palavras = frase.split()
frequencia = {}

for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

for palavra, cont in frequencia.items():
    print(f"{palavra}: {cont}")
