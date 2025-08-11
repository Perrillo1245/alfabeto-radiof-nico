

import pandas as pd

# Leer CSV y crear DataFrame
df = pd.read_csv('nato_phonetic_alphabet.csv')


# Crea un diccionario a partir del DataFrame, usando comprensión de diccionarios.
# Para cada fila (row) obtenida con iterrows(), la clave será el valor de 'letter'
# y el valor asociado será el de 'code'.
diccionario = {row.letter : row.code for(index,row) in df.iterrows()}

# Genera una lista a partir del diccionario previamente creado,
# convirtiendo cada letra de la palabra ingresada por el usuario (en mayúsculas)
# en su valor correspondiente dentro del diccionario.
resp = input('Ingresa una palabra: ').upper()
lista = [diccionario[letter] for letter in resp]

print(lista)
