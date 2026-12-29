import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import statistics as sp
import random

#FUNÇÕES QUE EXTRAEM AS MEDIDAS

#plotagem dos splitsignals de cada um dos símbolos
def split_signals(vetor, valor, nome):
    split = []
    for i in range (len(vetor)):
        if vetor[i] == int(valor):
            split.append(1)
        else:
            split.append(0)
    plt.figure(figsize=(25, 10))        
    plt.stem(split)        
    plt.savefig('splitsignal' + str(valor) + nome)
    plt.clf()
    return split

#calcula a frequencia relativa de cada splitsignal
def freq_relativa(vetor):
    cont = 0
    for item in vetor:
        if item == 1:
            cont += 1
    fr = cont/len(vetor)
    return fr       

#função que calcula o tamanho de cada burst
def scanbursts(vetor):
    bursts = [] 
    tam = 0
    for item in vetor:
        if item == 1:
            tam += 1
        else:
            if tam !=0:
                bursts.append(tam)
                tam = 0            
    return bursts

#função que calcula a distância entre cada burst
def distancias_burst(vetor):
    distancias = []   
    cont = 0
    for item in vetor:
        if item == 0:
            cont += 1
        elif cont !=0:
            distancias.append(cont)
            cont = 0
    return distancias 

#media e desvio padrão das medidas envolvendo burst
def estatisticas_burst(vetor):
    media = "%.2f" %sp.mean(vetor)
    dp = "%.2f" %sp.stdev(vetor)
    return media, dp



