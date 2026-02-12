# 1. Abrir o arquivo nomes.txt
with open ('nomes.txt', 'r', encoding="utf-8" ) as arquivo_nomes:
    # 2 Ler o Documento
    nomes= arquivo_nomes.readlines()

    print(nomes)

    # 3 Percorrer o arquivo
#    for nome in nomes:
#        print(nome.strip())
with open ("nomes_padronizados.txt", "w", encoding="utf-8") as arquivo_saida:
    # 3. percorrer o nomes
    for nome in nomes:
        # 4. Escrever a linha com o nome convertido
        # STRIP -> Remove linhas vazias
        # UPPER -> TORNA TUDO CAIXA ALTA
        arquivo_saida.write(nome.upper())

print("arquivo criado com sucesso!")