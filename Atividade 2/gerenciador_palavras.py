contadores = {
    "comuns": 0,
    "palindromos": 0,
    "comeca_com_a": 0,
    "palavras_longas": 0
}
entrada = input("Digite palavras separadas por espaço: ")
palavras = entrada.split()
for palavra in palavras:
    msg = []
    if palavra.lower().startswith("a"):
        contadores["comeca_com_a"] += 1
        msg.append("Começa com A")
    if palavra.lower() == palavra[::-1].lower():
        contadores["palindromos"] += 1
        msg.append("É palíndromo")
    if len(palavra) > 7:
        contadores["palavras_longas"] += 1
        msg.append("Palavra longa")
    else:
        contadores["comuns"] += 1
        msg.append("Palavra comum")
    
    print(f"{palavra} -> {', '.join(msg)}\n")
    print("|| Resumo ||")
for chave, valor in contadores.items():
    print(f"{chave.replace('_', ' ').capitalize()}: {valor}")