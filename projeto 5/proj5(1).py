import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#leitura dos dados
df = pd.read_csv("iris.data", sep=',', header=None)
df.drop(df.columns[[4]], axis=1, inplace=True)
valores = df.to_numpy()
valores = valores.T

#matriz de covariância
matriz = np.cov(valores.T)
eigenvalues, eigenvectors = np.linalg.eig(matriz)

#ordenando os autovetores
idx = eigenvalues.argsort()[::-1]   
eigenvalues = eigenvalues[idx]
eigenvectors = eigenvectors[:,idx]


a = eigenvectors@valores
print(a)
#print(len(a))
#plt.savefig('seila')

