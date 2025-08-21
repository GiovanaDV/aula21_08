import numpy as np
import matplotlib.pyplot as plt

'''
tipos de matrizes pra nao perder eficiencia (escrever do 0)
'''

# matriz nula --> delimita o tamanho mas tudo com 0s
np.zeros([3,3])

print("\n")


# matriz identidade --> n matriz x matriz identidade = n matriz
np.eye(3,3)
# ! da pra criar matrizes retangulares

print("\n")


# matriz de uns --> so com 1
np.ones([3,3])

print("\n")


# matriz diagonal --> com n numeros
Diag = np.diag([1,2,3])

print("\n")


# matriz aleatoria --> nums entre 0 e 1
a = np.random.rand(6)
print(a)
''' 
! aleatorio: cada valor esta associado a uma probabilidade de tal valor acontecer 
usam algortimos deterministicos para trazer numeros aleatorios (parecem aleatorios, mas nao vem de qualquer jeito)
distribuicao uniforme - comportamento estatistico por tras
histo -  nao existe momentos raros (diferente do gaussiana)
'''
# agrupa esses valores e faz histogramas
plt.hist(a.ravel(), bins=10, edgecolor='black')  # ravel() torna o array 1d
plt.xlabel("Valor")
plt.ylabel("Frequencia")
plt.title("Histograma")
plt.show()


print(np.random.randint(-10,20, size=(2, 4))) # valores inteiros
#(             valor mínimo, valor máximo, tamanho)
'''
distribuicao uniforme porem discreta - por ser nums inteiros
'''


# Gerar 1000 amostras com distribuição normal (gaussiana)
noise = np.random.normal(loc=1.0, scale=1, size=10000)
'''
maior frequencia de valores = 0 (a media definida foi 0)
a medida que vai se afastando da media, os eventos ficam mais raros (diminui sua frequencia)
'''
plt.hist(noise.ravel(), bins=30, edgecolor='black')
plt.xlabel("Valor")
plt.ylabel("Frequencia")
plt.title("Histograma")
plt.show()

noise_matrix = np.random.normal(loc=0.0, scale=1.0, size=(3,4))
print(noise_matrix)


######################################################################################################
'''
operacoes com matrizes
'''

# mult por escalar
A = np.array([1,2,3,4]).reshape(2,2)
3 * A # cada elemento do array mult por 3


# soma e subtracao entre matrizes --> elementos com indices equivalente sao somados, operacao ponto a ponto
A = np.array([1,2,3,4]).reshape(2,2)
print(A)
B = np.array([-2,5,7,1]).reshape(2,2)
print(B)

print(A-B)
print(A+B)


# mult ou div ponto a ponto
a = np.array([1.0, 2.0, 3.0])
b = np.array([2.0, 2.0, 2.0])
print(a * b)
print(a / b)


# mult de matrizes --> NAO E PONTO A PONTO
# 1 linha da 1 matriz x 1 coluna da 2 matriz = resultado 1 linha 1 coluna
A = np.array([1,2,3,4]).reshape(2,2)
print(A)
B = np.array([5,6,0,7]).reshape(2,2)
print(B)

print(A@B)
print(B@A)
'''
a ordem dos produtos AFETA o resultado
np.dot == np.matmul == @ (recomendam usar o @)
'''


# !dimensao diferentes de matrizes pode dar erro


# potecia de matrizes
A = np.array([1,2,3,4]).reshape(2,2)
print(np.linalg.matrix_power(A,3))


# mult matriz - vetor --> matriz x vetor = vetor
A3 = np.array([[6,2,4],[-1,4,3],[-2,9,3]])
A5 = np.array([4,-2,1])
A5.shape # entende que e mult entre matriz 1D e 2D
A3@A5.T # > nao roda
A3@A5 # > roda


# traco de uma matriz
A3 = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A3)
print(A3.trace())
print(np.trace(A3))


'''
OBS: sympy usado pra limites, derivadas e tbm pra matrizes
nao iremos usar sympy, mas importante saber que tbm pode ser usado pra matrizes
'''





