import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from math import sqrt
import statistics as sp

def standart(vetor):
    vetor_aux = []
    vetor_aux_2 = []
    for i in range(len(vetor)):
        for j in range(len(vetor[i])):
            vetor_aux.append(vetor[i][j])
    for k in range(len(vetor_aux)):
        vetor_aux[k] = (vetor_aux[k] - sp.mean(vetor_aux))/sp.stdev(vetor_aux) 
    for b in range(0, len(vetor_aux), 4):
        vetor_aux_2.append([vetor_aux[i],vetor_aux[i + 1],vetor_aux[i + 2],vetor_aux[i + 3]])           
    return vetor_aux_2      

#separação dos 25 primeiros valores de cada grupo, deve-se especificar o par de características utilizadas
#v1 armazena as 25 do grupo 1, v2 as 25 do grupo 2, e v3 as 25 do grupo 3
v1, v2, v3 = [], [], []
def amostras(matriz, v1, v2, v3):
    for i in range(25):
        v1.append(matriz[0][i])
        v1.append(matriz[1][i])
        v2.append(matriz[0][i + 50])
        v2.append(matriz[1][i + 50])
        v3.append(matriz[0][i + 100]) 
        v3.append(matriz[1][i + 100])    
    return v1, v2, v3

#separa os outros 25 de teste de cada categoria em um outro vetor
vetor_teste = []
def teste(matriz, vetor):
    for i in range(25, 50):
        vetor.append(matriz[0][i])
        vetor.append(matriz[1][i])
    for j in range(75, 100):
        vetor.append(matriz[0][j])
        vetor.append(matriz[1][j]) 
    for k in range(125, 150):
        vetor.append(matriz[0][k])
        vetor.append(matriz[1][k]) 
    return vetor

#define as distancias entre cada um dos 75 e as amostras
def distancias(vetor, v1, v2, v3):
    dt_grupos = []
    #varre os valores de testev1, v2, v3 = [], [], []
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

#leitura dos dados
df = pd.read_csv("iris.data", sep=',', header=None)
df.drop(df.columns[[4]], axis=1, inplace=True)
valores = df.to_numpy()
valores = valores.T

#matriz de covariância
matriz = np.cov(valores)
eigenvalues, eigenvectors = np.linalg.eig(matriz)

#ordenando os autovetores
idx = eigenvalues.argsort()[::-1]   
eigenvalues = eigenvalues[idx]
eigenvectors = eigenvectors[:,idx]
valores = valores.T
print('Autovetores:')
print(eigenvectors)
print('Autovalores:')
print(eigenvalues)

for i in range(50):
    a = plt.scatter((valores@eigenvectors[:, :2]).T[0][i], (valores@eigenvectors[:, :2]).T[1][i], c='red')
    b = plt.scatter((valores@eigenvectors[:, :2]).T[0][i + 50], (valores@eigenvectors[:, :2]).T[1][i + 50], c='purple')
    c = plt.scatter((valores@eigenvectors[:, :2]).T[0][i + 100], (valores@eigenvectors[:, :2]).T[1][i + 100], c='yellow')
    plt.legend((a, b, c),
           ('Grupo 1', 'Grupo 2', 'Grupo 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
plt.savefig('pcairis')
plt.clf()
matriz_pca = (valores@eigenvectors[:, :2]).T

amostras(matriz_pca, v1, v2, v3)
teste(matriz_pca, vetor_teste)
distancias(vetor_teste,v1, v2, v3)
