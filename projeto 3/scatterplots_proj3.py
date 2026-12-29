import matplotlib.pyplot as plt

a_d = plt.scatter(0.01, 1.28, color='crimson', s=15)
b_d = plt.scatter(0.02, 1.54, color='gold', s=15)
c_d = plt.scatter(0.015, 0.96, color='purple', s=15)
plt.legend((a_d, b_d, c_d),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
plt.xlabel('Média - derivadas')
plt.ylabel('Desvio Padrão -  derivadas')          
plt.savefig("scatterplot derivadas")
plt.clf()  

a_i = plt.scatter(1.40, 1.12, color='crimson', s=15)
b_i = plt.scatter(2.12, 1.30, color='gold', s=15)
c_i = plt.scatter(1.99, 0.89, color='purple', s=15)
plt.legend((a_i, b_i, c_i),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
plt.xlabel('Média - integral')
plt.ylabel('Desvio Padrão - integral')       
plt.savefig("scatterplot int")
plt.clf() 

a_e = plt.scatter(1.49, 0.58, color='crimson', s=15)
b_e = plt.scatter(0.94, 0.55, color='gold', s=15)
c_e = plt.scatter(1.67, 0.93, color='purple', s=15)
plt.legend((a_e, b_e, c_e),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
plt.xlabel('Média - entropia')
plt.ylabel('Desvio Padrão - entropia')        
plt.savefig("scatterplot entp")
plt.clf() 

fr_0_a = plt.scatter(0.279, 0.219, color='crimson', s=15)
fr_0_b = plt.scatter(0.023, 0.672, color='gold', s=15)
fr_0_c = plt.scatter(0.094, 0.179, color='purple', s=15)
plt.legend((fr_0_a, fr_0_b, fr_0_c),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8)  
plt.xlabel('Freq. Relativa - 0')
plt.ylabel('Freq. Relativa - 3')          
plt.savefig("scatterplot frequencias")
plt.clf() 

tamanho_3_a = plt.scatter(1.63, 0.84, color='crimson', s=15)
tamanho_3_b = plt.scatter(3.30, 2.61, color='gold', s=15)
tamanho_3_c = plt.scatter(1.09, 0.38, color='purple', s=15)
plt.legend((tamanho_3_a, tamanho_3_b, tamanho_3_c),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Média - Tamanho Burst - Symbol 3')
plt.ylabel('Desvio P. - Tamanho Burst - Symbol 3')          
plt.savefig("scatterplot tamanhos")
plt.clf() 

dist_0_a = plt.scatter(5.37, 1.94, color='crimson', s=15)
dist_0_b = plt.scatter(6.65, 6.30, color='gold', s=15)
dist_0_c = plt.scatter(7.56, 9.61, color='purple', s=15)
plt.legend((dist_0_a, dist_0_b, dist_0_c),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Média - Distância Burst - Symbol 0')
plt.ylabel('Desvio P. - Distância Burst - Symbol 0')          
plt.savefig("scatterplot dists")
plt.clf() 


#média do tamanho do burst do 0 com fr do 0
mediaefr_a = plt.scatter(0.279, 2.04, color='crimson', s=15)
mediaefr_b = plt.scatter(0.223, 1.88, color='gold', s=15)
mediaefr_c = plt.scatter(0.094, 1.00, color='purple', s=15)
plt.legend((mediaefr_a, mediaefr_b, mediaefr_c),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Freq. relativa dos 0s')
plt.ylabel('Média - Tamanho Burst - Symbol 0')          
plt.savefig("scatterplot mediaefr com o 0")
plt.clf() 

#média do tamanho do burst do 3 com fr do 3
mediaefr3_a = plt.scatter(0.219, 1.63, color='crimson', s=15)
mediaefr3_b = plt.scatter(0.672, 3.30, color='gold', s=15)
mediaefr3_c = plt.scatter(0.179, 1.09, color='purple', s=15)
plt.legend((mediaefr3_a, mediaefr3_b, mediaefr3_c),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Freq. relativa dos 3s')
plt.ylabel('Média - Tamanho Burst - Symbol 3')          
plt.savefig("scatterplot mediaefr com o 3")
plt.clf() 

#média das dist do burst do 0 com fr do 0
mediaefr_a_dst = plt.scatter(0.279, 5.37, color='crimson', s=15)
mediaefr_b_dst = plt.scatter(0.223, 6.65, color='gold', s=15)
mediaefr_c_dst = plt.scatter(0.094, 7.56, color='purple', s=15)
plt.legend((mediaefr_a_dst, mediaefr_b_dst, mediaefr_c_dst),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Freq. relativa dos 0s')
plt.ylabel('Média - Distância Bursts - Symbol 0')          
plt.savefig("scatterplot distancia e fr 0")
plt.clf() 

#média do tamanho do burst do 3 com fr do 3
mediaefr3_a_dst = plt.scatter(0.219, 5.78, color='crimson', s=15)
mediaefr3_b_dst = plt.scatter(0.672, 1.61, color='gold', s=15)
mediaefr3_c_dst = plt.scatter(0.179, 4.97, color='purple', s=15)
plt.legend((mediaefr3_a_dst, mediaefr3_b_dst, mediaefr3_c_dst),
           ('Sinal 1', 'Sinal 2', 'Sinal 3'),
           scatterpoints=1,
           loc='upper center', bbox_to_anchor=(0.51,1.08),
           ncol=3,
           fontsize=8) 
plt.xlabel('Freq. relativa dos 3s')
plt.ylabel('Média - Distâncias Burst - Symbol 3')          
plt.savefig("scatterplot distancia e fr 3")
plt.clf() 