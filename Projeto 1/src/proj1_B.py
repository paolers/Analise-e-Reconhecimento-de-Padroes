import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import random
import seaborn as sb

#função que ajusta os valores da matriz gerada
#a função .to_numpy() transforma o dataframe em listas com strings, aqui
#transformo as strings em valores numéricos novamente, sendo inteiros
#os valores dos nós, e float os da matriz de probabilidade
def values(mat):
    for k in range (len(mat[0])):
        mat[0][k] = int(mat[0][k])
    for i in range(1, len(mat)):
        for item in mat:
            for j in range(len(item)):
                mat[i][j] = float(mat[i][j])
    return mat    
 
#lendo os arquivos contendo os dados, transformando em matriz
def dados(arquivo):
    matriz_grafo = []
    df = pd.read_csv(arquivo, sep='\n', header=None) 
    matriz_aux = df.to_numpy()
    for item in matriz_aux:
        matriz_grafo.append(item[0].split())
    values(matriz_grafo)   
    return matriz_grafo

#algoritmo Monte Carlo para N simulações
def randomwalks(grafo, N):
    #variável que armazena a  posição e os sinais gerados
    #como o grafo sempre começa com 0, o primeiro sinal gerado é 0
    current_node, sinais = 0, [0]
    for i in range(N):
        r = random.random()
        node = 0
        for j in range(0, len(grafo[0])):
            #encontrando onde o valor de r cai sanduichando o valor anterior com o próximo
            if node < r < grafo[j + 1][current_node] + node:
                current_node = j
                break
            else:
                node  += grafo[j + 1][current_node]
        sinais.append(grafo[0][current_node])
    return(sinais)

def frequencia(vetor, simbolo):
    c = 0
    for item in vetor:
        if item == simbolo:
            c +=1
    c = c/len(vetor)
    return c 

#plotagem das visualizações 2d
def twodim(vetor_1, vetor_2, nome):
    pattern = np.zeros((200, 200))
    for i in range(200):
        for j in range(200):
            val_1 = vetor_1[i]
            val_2 = vetor_2[j]
            if val_1 == 0 == val_2:
                pattern[i][j] = 0
            else:
                pattern[i][j] = 1

    pattern = np.array(pattern)
    fig = plt.figure(figsize=(20, 20))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.imshow(pattern, aspect='auto', interpolation='nearest')
    plt.savefig("grafo_" + nome + "_2d")
    plt.clf()

#plotagem das visualizações 1D
def plotagem(vetor, nome):
    vetor = np.array(vetor)
    fig = plt.figure(figsize=(17,8))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_axis_off()
    ax.imshow(vetor.reshape(1, -1), aspect='auto', interpolation='nearest')
    plt.savefig("grafo_" + nome)
    plt.clf()

#plotagem dos stepplots
def stepplots(vetor, nome):
    plt.figure(figsize=(25, 10))
    plt.step(np.arange(0,len(vetor)), vetor, where = 'post', color = 'black', linewidth = 1.0)
    plt.savefig('stepplot' + nome)
    plt.clf()

#interações para a geração do gráfico de densidade de frequência
automato_a = dados('grafo_a')
sinais_gerados_a = randomwalks(automato_a, 2000) 
plotagem(sinais_gerados_a, 'a')
stepplots(sinais_gerados_a, 'a')

automato_b = dados('grafo_b')
sinais_gerados_b = randomwalks(automato_b, 2000)
plotagem(sinais_gerados_b, 'b')
stepplots(sinais_gerados_b, 'b')

automato_c = dados('grafo_c')
sinais_gerados_c = randomwalks(automato_c, 2000)
plotagem(sinais_gerados_c, 'c')
stepplots(sinais_gerados_c, 'c')

automato_d = dados('grafo_d')
sinais_gerados_d = randomwalks(automato_d, 2000)
plotagem(sinais_gerados_d, 'd')
stepplots(sinais_gerados_d, 'd')


#plotagem da densidade de frequências pra cada autômato a b e c
plt.figure(figsize=(15, 10))
f_a, f_b, f_c = [], [], []
for i in range(500,2000, 250):
    f_a.append(frequencia(sinais_gerados_a[:i],1))
    f_b.append(frequencia(sinais_gerados_b[:i],1))
    f_c.append(frequencia(sinais_gerados_c[:i],1))
    a = sb.distplot(f_a, hist = False, kde = True, color = 'g')
    b = sb.distplot(f_b, hist = False, kde = True, color = 'darkblue')
    c = sb.distplot(f_c, hist = False, kde = True, color = 'tomato')     
plt.xlabel('f')
plt.xlim(0,1)
plt.ylabel('Densidade')
plt.savefig('densidades')

