import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from math import sqrt

#função que gera os 6 scatterplots com todas as medidas permutadas 2 a 2
#recebe como parametro o intervalo onde está armazenado os dados de cada grupo no arquivo
#a matriz onde estão os dados e as medidas que vc quer usar pra fazer o scatter
def scatteres(n_1, n_2, n_3, matriz, indice_1, indice_2):
    for i in range(n_1):
        a = plt.scatter(matriz[i][indice_1], matriz[i][indice_2], color='crimson', s=15)
    for j in range(n_1, n_2):
        b = plt.scatter(matriz[j][indice_1],matriz[j][indice_2], color='gold', s=15)
    for k in range(n_2, n_3):
        c = plt.scatter(matriz[k][indice_1], matriz[k][indice_2], color='purple', s=15)
    plt.legend((a, b, c),
           ('Grupo 1', 'Grupo 2', 'Grupo 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
    plt.xlabel('Característica' + str(indice_1 + 1))
    plt.ylabel('Característica' + str(indice_2 + 1))           
    plt.savefig("scatterplot" + str(indice_1 + 1) + "e" + str(indice_2 + 1))
    plt.clf()  

#separação dos 25 primeiros valores de cada grupo, deve-se especificar o par de características utilizadas
#v1 armazena as 25 do grupo 1, v2 as 25 do grupo 2, e v3 as 25 do grupo 3
def amostras(matriz, caract_1, caract_2, v1, v2, v3):
    for i in range(25):
        v1.append(matriz[i][caract_1])
        v1.append(matriz[i][caract_2])
        v2.append(matriz[i + 50][caract_1])
        v2.append(matriz[i + 50][caract_2])
        v3.append(matriz[i + 100][caract_1]) 
        v3.append(matriz[i + 100][caract_2])    
    return ''

#separa os outros 25 de teste de cada categoria em um outro vetor
def teste(matriz, caract_1, caract_2, vetor):
    for i in range(25, 50):
        vetor.append(matriz[i][caract_1])
        vetor.append(matriz[i][caract_2])
    for j in range(75, 100):
        vetor.append(matriz[j][caract_1])
        vetor.append(matriz[j][caract_2]) 
    for k in range(125, 150):
        vetor.append(matriz[k][caract_1])
        vetor.append(matriz[k][caract_2]) 
    return ''

#define as distancias entre cada um dos 75 e as amostras
def distancias(vetor, v1, v2, v3):
    dt_grupos = []
    #varre os valores de teste
    for k in range(0, 150, 2):
        d_1, d_2, d_3 = [], [], []
        #varre as amostras
        for i in range(0, 50, 2):
            d_1.append(abs(sqrt((v1[i] - vetor[k])**2 + (v1[i + 1] - vetor[k + 1])**2)))
            d_2.append(abs(sqrt((v2[i] - vetor[k])**2 + (v2[i + 1] - vetor[k + 1])**2)))   
            d_3.append(abs(sqrt((v3[i] - vetor[k])**2 + (v3[i + 1] - vetor[k + 1])**2)))
        #variavel que armazena a menor distância a cada uma das amostras, e depois verifica qual é a menor de todas        
        a = [min(d_1), min(d_2), min(d_3)]
        #armazena se o menor valor foi relativo à distancia da amostra 1 2 ou 3
        dt_grupos.append(a.index(min(a)) + 1)   
    return print(dt_grupos)


df = pd.read_csv("iris.data", sep=',', header=None)
#armazenando os dados em uma matriz
valores = df.to_numpy()
#vetores utilizados nas funções 
amostra_1, amostra_2, amostra_3, valores_teste = [], [], [], []

scatteres(50, 100, 150, valores, 0, 1) 
scatteres(50, 100, 150, valores, 0, 2) 
scatteres(50, 100, 150, valores, 0, 3) 
scatteres(50, 100, 150, valores, 1, 2) 
scatteres(50, 100, 150, valores, 1, 3) 
scatteres(50, 100, 150, valores, 2, 3)  

#amostras(valores, 0, 1, amostra_1, amostra_2, amostra_3)
#teste(valores, 0, 1, valores_teste)
#distancias(valores_teste, amostra_1, amostra_2, amostra_3)

#amostras(valores, 0, 2, amostra_1, amostra_2, amostra_3)
#teste(valores, 0, 2, valores_teste)
#distancias(valores_teste, amostra_1, amostra_2, amostra_3)

#amostras(valores, 0, 3, amostra_1, amostra_2, amostra_3)
#teste(valores, 0, 3, valores_teste)
#distancias(valores_teste, amostra_1, amostra_2, amostra_3)

#amostras(valores, 1, 2, amostra_1, amostra_2, amostra_3)
#teste(valores, 1, 2, valores_teste)
#distancias(valores_teste, amostra_1, amostra_2, amostra_3)

#amostras(valores, 1, 3, amostra_1, amostra_2, amostra_3)
#teste(valores, 1, 3, valores_teste)
#distancias(valores_teste, amostra_1, amostra_2, amostra_3)

amostras(valores, 2, 3, amostra_1, amostra_2, amostra_3)
teste(valores, 2, 3, valores_teste)
distancias(valores_teste, amostra_1, amostra_2, amostra_3)