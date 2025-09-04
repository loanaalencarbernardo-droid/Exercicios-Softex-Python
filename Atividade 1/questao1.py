# questao1.py
frase = input("Digite uma frase: ")

vogais = "aeiou"
cont_vogais = 0
cont_consoantes = 0

for letra in frase.lower():
    if letra.isalpha():
        if letra in vogais:
            cont_vogais += 1
        else:
            cont_consoantes += 1

print(f"Vogais: {cont_vogais} | Consoantes: {cont_consoantes}")
