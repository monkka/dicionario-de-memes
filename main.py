meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
    "STALKEAR": "investigar a vida de alguém online",
    "CRINGE": "algo vergonhoso ou constrangedor",
    "VDD": "abreviação da palavra 'verdade'",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "HATER": "pessoa que está constantemente criticando os outros",
    "VLW": "abreviação da palavra 'valeu'"
}

word = input("Digite uma palavra moderna que você não entende (em letras maiúsculas): ")

if word in meme_dict.keys():
    print(f"Significado de {word}: {meme_dict[word]}")
else:
    print("Essa palavra não foi encontrada.")
    
    resposta = input("Deseja adicionar o significado dela? (S/N): ").upper()
    
    if resposta == "S":
        significado = input(f"Digite o significado para '{word}': ")
        meme_dict[word] = significado
        print(f"Sucesso! A palavra '{word}' foi adicionada.")
    elif resposta =="N":
        print('Obrigada por usar nosso app')
    else:
        print("Você não digitou um comando válido")

