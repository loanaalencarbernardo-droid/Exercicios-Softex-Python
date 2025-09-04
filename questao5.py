entrada = input("Digite um nome ou expressão: ").lower()
stopwords = ["de", "da", "do", "das", "dos", "e"]

palavras = entrada.split()
acronimo = ""

for palavra in palavras:
    if palavra not in stopwords:
        acronimo += palavra[0].upper()

print(f"Acrônimo: {acronimo}")