# questao2.py
entrada = input("Digite uma palavra ou frase: ")
texto = entrada.replace(" ", "").lower()

if texto == texto[::-1]:
    print("É palíndromo")
else:
    print("Não é palíndromo")
