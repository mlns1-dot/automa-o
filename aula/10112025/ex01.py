import random 
  
letras_descobertas =[]
try:
     arquivo = open("/Users/alunoifal/Desktop/Novapasta/10112025/arquivo.txt", 'r')
     linha = arquivo
     linhas = arquivo.readlines()
     
     palavra_aleatoria = random.choice(linhas).strip()
     letras_descobertas.append("_")
    
    
     print('inicio do jogo')

     for i in range(0, len(palavra_aleatoria)):
       while("_" in letras_descobertas):
        is_acertou = False
        for i in range(0, len(palavra_aleatoria)):
         print(palavra_aleatoria[i], end="")
         print(palavra_aleatoria[i], end="")
         print()
         chute = input('Digite uma letra: ')
         for i in range(0, len(letras_descobertas)):
           if(chute == palavra_aleatoria[i]):
             is_acertou = True
             letras_descobertas[i]=chute
except FileExistsError as e:
 print('Erro no seu código')
     
     

