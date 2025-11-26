import random

try:
    # Abre o arquivo e lê todas as linhas
    arquivo = open("/Users/alunoifal/Desktop/Novapasta/10112025/arquivo.txt", 'r')
    linhas = arquivo.readlines()

    # Remove espaços e quebras de linha
    palavras = [linha.strip() for linha in linhas if linha.strip() != ""]

    if not palavras:
        print("O arquivo está vazio.")
    else:
        # Escolhe uma palavra aleatória
        palavra_secreta = random.choice(palavras).lower()
        letras_descobertas = ['_'] * len(palavra_secreta)
        tentativas = []

        print("Bem-vindo ao jogo da forca!")
        print("Adivinhe a palavra secreta:")
        print(" ".join(letras_descobertas))

        # Loop do jogo
        while '_' in letras_descobertas:
            letra = input("\nDigite uma letra: ").lower()

            if len(letra) != 1 or not letra.isalpha():
                print("Digite apenas uma letra válida.")
                continue

            if letra in tentativas:
                print("Você já tentou essa letra.")
                continue

            tentativas.append(letra)

            if letra in palavra_secreta:
                print(f"Boa! A letra '{letra}' existe na palavra.")
                for i, l in enumerate(palavra_secreta):
                    if l == letra:
                        letras_descobertas[i] = letra
            else:
                print(f"A letra '{letra}' não existe na palavra.")

            print(" ".join(letras_descobertas))

        print("\n🎉 Parabéns! Você descobriu a palavra secreta:", palavra_secreta)

except FileNotFoundError:
    print('Arquivo não existe.')

          
     

