import pandas as pd
import os

# Pega o caminho completo do script que está sendo executado
caminho_do_script = os.path.abspath(__file__)

# Pega o diretório onde o script está localizado
diretorio_do_script = os.path.dirname(caminho_do_script)

# Constrói o caminho completo para o arquivo CSV,
# garantindo que o Python o encontre
caminho_do_csv = os.path.join(diretorio_do_script, 'dados.csv')

try:
    # Tenta ler o arquivo CSV usando o caminho completo e seguro
    df = pd.read_csv(caminho_do_csv)
    print("DataFrame original:")
    print(df)
    print("-" * 30)

    # Filtrar os dados (quem tem mais de 28 anos, como no exemplo original)
    amigos_mais_de_28 = df[df['idade'] > 28]

    print("Pessoas com mais de 28 anos:")
    print(amigos_mais_de_28)

except FileNotFoundError:
    print(f"Erro: O arquivo '{caminho_do_csv}' não foi encontrado.")
    print("Verifique se o nome do arquivo está correto e se ele está na mesma pasta que o script.")