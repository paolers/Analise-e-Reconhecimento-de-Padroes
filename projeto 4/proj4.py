import random
import numpy as np
import math
import matplotlib.pyplot as plt

aux = []
#gerando a distribuição de pontos circular
plt.figure(figsize=(10,10))
plt.xlim([-1, 1])
plt.ylim([-1, 1])
for i in range(4000):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    if math.sqrt(x**2 + y**2) <= 1:
        #essa matriz armazena os pontos pra eu usar depois sem bagunçar os gráficos
        aux.append([x, y])
        plt.scatter(x, y, color='crimson', s=8)

plt.savefig('figura4')
plt.clf()


def fig4_x(val):
    #coeficientes de ajuste
    a, b = 0.075, 0.03
    #focos da transformação
    x_f, y_f = val + 0.25,  val + 0.25
    x_i, y_i = val - 0.25, val - 0.25
    
    campo = -(b)*(x_f*np.exp(-(x_f**2 + y_f**2)*2/(2*a)) + x_i*np.exp(-(x_i**2 + y_i**2)*2/(2*a)))  
    return campo

def fig4_y(value): 
    #coeficientes de ajuste
    a, b = 0.075, 0.03
    #focos da transformação
    x_f, y_f = value + 0.25,  value + 0.25
    x_i, y_i = value - 0.25, value - 0.25

    campo_y = -(b)*(y_f*np.exp(-(x_f**2 + y_f**2)*2/(2*a)) + y_i*np.exp(-(x_i**2 + y_i**2)*2/(2*a)))

    return campo_y 

#plotando o campo vetorial
p1, p2 = np.meshgrid(np.linspace(-1,1,10), np.linspace(-1,1,10))
plt.quiver (p1, p2,fig4_x(p1), fig4_y(p2))
plt.savefig('campo vetorial fig 4') 
plt.clf() 

#aplicar o campo da fig 4 nos pontos
for j in range(len(aux)):
    x = aux[j][0]
    y = aux[j][1]
    f1, f2 = fig4_x(x), fig4_y(y)
    plt.scatter(f1, f2, color ='black')
plt.savefig('transformação fig 4')    
plt.clf()



print('valor', aux[0][1])
print(fig4_x(aux[0][1]))
print(aux[0][1] + fig4_x(aux[0][1]))

########################################################################################3"""  """

#com o msm conjunto de pontos, agr a fig 4
"""


#plotando o campo vetorial
p1, p2 = np.meshgrid(np.arange(-1,1.2,.2), np.arange(-1,1.2,.2))
plt.quiver (p1, p2, fig4_x(p1), fig_4_y(p2))
plt.savefig('campo vetorial fig 4') 
plt.clf()   
def campo(ponto):
    x, y = ponto 

    sigma = 0.005
    c=2
    x0 = x+0.3
    y0 = y+0.3
    x1 = x-0.3
    y1 = y-0.3
    
    F1 = -(c)(x0*np.exp(-(x02+y02)2/(2*sigma)) + x1*np.exp(-(x12+y12)*2/(2*sigma)))
    F2 = -(c)(y0*np.exp(-(x02+y02)2/(2*sigma)) + y1*np.exp(-(x12+y12)*2/(2*sigma)))

    return F1, F2
    X, Y = np.meshgrid(np.arange(-1., 1.2, .2), np.arange(-1, 1.2, .2))
U, V = campo1([X, Y]) 
 """