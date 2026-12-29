import random
import numpy as np
import math
import matplotlib.pyplot as plt

aux = []
#gerando a distribuição de pontos circular
plt.figure(figsize=(10,10))
for i in range(4000):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    if math.sqrt(x**2 + y**2) <= 1:
        #essa matriz armazena os pontos pra eu usar depois sem bagunçar os gráficos
        aux.append([x, y])
        plt.scatter(x, y, color='crimson', s=8)

plt.savefig('figura3')
plt.clf()

#definindo o campo vetorial
def transf(val):
    val = - ((val)**2)*np.sign(val)/2
    return val

#plotando o campo vetorial
x, y = np.meshgrid(np.linspace(-1,1,10), np.linspace(-1,1,10))
plt.quiver (x, y, transf(x), transf(y))
plt.savefig('campo vetorial') 
plt.clf()

#aplicar o campo nos pontos
for j in range(len(aux)):
    x = aux[j][0]
    y = aux[j][1]
    plt.scatter(x + transf(x), y + transf(y), color='crimson')
plt.savefig('transformação')    
