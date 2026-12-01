
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# 1. Carregar os dados
df = pd.read_csv('divulgacao redes sociais e podcast(in).csv')

# Conferir os dados carregados
print("Primeiras linhas do arquivo:")
print(df.head())

# 2. Analisar a relação entre as variáveis
sns.pairplot(
    df,
    kind='reg',
    plot_kws={'line_kws': {'color': 'red'}}
)

plt.suptitle(
    'Relação entre Investimento e Monetização',
    y=1.02
)

# Salvar o gráfico
plt.savefig('grafico.png', bbox_inches='tight')
plt.show()

# 3. Calcular a matriz de correlação
correlacao = df.corr(numeric_only=True)

print('\nMatriz de Correlação:')
print(correlacao)

# 4. Cálculo do exemplo (Retorno Líquido / ROI)

monetizacao_sem_pub = 300
monetizacao_com_pub = 350
investimento = 100

# Calcular retorno adicional
retorno_adicional = monetizacao_com_pub - monetizacao_sem_pub

# Calcular lucro líquido
lucro_liquido = retorno_adicional - investimento

# Calcular ROI em porcentagem
roi = (lucro_liquido / investimento) * 100

print(f'\nRetorno adicional: R$ {retorno_adicional:.2f}')
print(f'Investimento: R$ {investimento:.2f}')
print(f'Lucro líquido: R$ {lucro_liquido:.2f}')
print(f'ROI: {roi:.2f}%')


