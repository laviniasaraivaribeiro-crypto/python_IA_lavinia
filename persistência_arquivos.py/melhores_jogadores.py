
# 1. Abre o arquivo para leitura
arquivo = open("jogadores.txt", "r", encoding="utf-8")
linhas = arquivo.readlines()
arquivo.close()

# 2. Inicializa as variáveis
maior_pontuacao = 0
melhor_jogador = ""

# 3. Percorre todas as linhas
for linha in linhas:
    dados = linha.strip().split(",")

    nome = dados[0]
    pts = int(dados[1])

    # 4. Compara as pontuações
    if pts > maior_pontuacao:
        maior_pontuacao = pts
        melhor_jogador = nome

# 5. Exibe o resultado
print(f"Melhor jogador: {melhor_jogador} com {maior_pontuacao} pontos")

