import pandas as pd
import matplotlib.pyplot as plt
import statistics as sp
import random

#função que calcula algumas medidas estatísticas de cada arquivo com precisão de 5 casas decimais
def estatisticas(lista):
    medias, dsvpadrao = [], []
    medias.append("%.5f" %sp.mean(lista))
    dsvpadrao.append("%.5f" %sp.pstdev(lista))
    print(medias, dsvpadrao)
    return ''

#função que normaliza os valores da matriz 200x200 para a escala de cor ir de 0 ao max
def valor_absoluto (matriz, x, y):
    for linha in range(x):
        for coluna in range(y):
            if matriz[linha][coluna] < 0:
                matriz[linha][coluna] = abs(matriz[linha][coluna])
    return ''

#função que gera gráficos
def plotagems(dados, nome):
    plt.plot(dados)
    plt.savefig('grafico' + nome)
    #clearfigure, comando que evita sobreposição dos gráficos
    plt.clf()

#função que gera a imagem em niveis de cinza
def cinzas(matriz, nome):
    plt.imshow(matriz, cmap=plt.get_cmap('Greys'))		
    cbar = plt.colorbar()
    cbar.set_label('Paleta de cores')
    plt.savefig("heatmap_" + nome)
    plt.clf()    

#leitura dos arquivos e plotagem dos gráficos
for x in range(1, 21):
    nome_arquivo = "dados_ " + str(x)
    df = pd.read_csv(nome_arquivo, sep=' ', skiprows=[0], header=None)
    #proporções da figura
    plt.figure(figsize=(20, 10))
    fig, axs = plt.subplots(4, 5)
    for i in range(5):
        for j in range(4):
            axs[j, i].plot(df[0], df[1])
    #plt.plot(df[0], df[1])
    plt.savefig('arquivos')
    plt.clf() 
    estatisticas(df[1])
    plt.hist(df[1], bins=100)
    plt.savefig("histograma" + str(x))
    plt.clf()

#gerando 500 dados similares aos analisados e tirando as estatisticas
dados_1, dados_2 = [], []
for k in range(500):
    dados_1.append(random.uniform(-0.5, 0.5))
    dados_2.append(random.normalvariate(0, 1))

#estatisticas, gráfico e histograma dos valores uniformes
print('Média e desvio padrão dos valores uniformes gerados:')
estatisticas(dados_1)
plotagems(dados_1, 'uniforme')
plt.hist(dados_1, bins=100)
plt.savefig("histograma uniforme")
plt.clf()

#gráfico e histograma dos valores normais
plotagems(dados_2, 'normal')
plt.hist(dados_2, bins=100)
plt.savefig("histograma normal")
plt.clf()

nx, ny = 200, 200
#gerando as matrizes que contêm a distribuição uniforme e normal, respectivamente
u, n = [], []
for i in range(nx):
	u.append([0]*ny)
	n.append([0]*ny)
	for j in range(ny):
		u[i][j] = random.uniform(-0.5, 0.5)
		n[i][j] = random.normalvariate(0, 1)

#aplicando a normalização em cada uma delas
valor_absoluto(u, nx, ny)
valor_absoluto(n, nx, ny)

#gerando a imagem em níveis de cinza de cada uma delas
cinzas(u, 'uniforme')
cinzas(n, 'normal')

   

