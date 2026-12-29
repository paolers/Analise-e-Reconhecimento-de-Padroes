import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import random 
import statistics as st

#derivada e integral numérica dos sinais
def derivadas(vetor):
    dt =  []
    for i in range(0, len(vetor) - 1):
        dt.append(vetor[i + 1] - vetor[i])
    print('Média derivada: ' , st.mean(dt))    
    print('Desvio padrão derivada: ' , st.stdev(dt))        
    return dt    

def integral(vetor):
    int, dt = [], 1
    for i in range(len(vetor)):
        int.append(vetor[i]*dt) 
    print('Média integral: ', st.mean(int))    
    print('Desvio padrão integral: ' , st.stdev(int))    
    return int       

#entropia dos sinais
def entropy(vetor):
    entropia, aux = 0, []
    for j in range(len(vetor[0])):
        for i in range(1, len(vetor[0])):
            p_i = vetor[i][j]
            if p_i > 0:
                entropia -= p_i*np.log2(p_i)
            aux.append(entropia) 
    print('Média Entropia: ' , st.mean(aux))
    print('Desvio padrão entropia: ' , st.stdev(aux))                   
    return(entropy)
  
#espectro de potencias
def espectro_de_potencias(sinal, nome):
    transf = np.fft.fft(sinal)
    pot = abs(transf)**2
    plt.figure(figsize=(25, 10)) 
    plt.stem(pot)
    plt.ylabel("Amplitude")
    plt.savefig('potencias' + nome)
    return(pot)

def novo_automato(vetor):
    aux = []
    for item in vetor:
        item = item - st.mean(vetor)
        aux.append(item)
    return aux    

