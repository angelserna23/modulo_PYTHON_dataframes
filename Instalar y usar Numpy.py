#Descargamos la libreria de numpy con el siguiente comando: python -m pip install numpy pandas

#Mandamos a llamar a la libreria
#import numpy

#Podemos tambien acortarlo de la siguiente manera:
import numpy as np

arreglo = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])

#Ahora mandamos a llamar a la libreria de Pandas: python -m pip install pandas

#Mnadamos a llamar a la libreria
import pandas as pd

#Creamos una DATA FRAME
df = pd.DataFrame(arreglo) #Aqui mandamos a llamar a la accion de Data Frame para que lo asigne en columnas y filas
#print(df)

#Dar un nombre a los headers de filas y columnas
'''
A las filas se le asigna el nombre de "index", dentro de eso debemos de colocar un array que vienen siendo los "titulos", lo mismo para columns
'''
df = pd.DataFrame(data = arreglo, index = ['A','B','C'], columns = ['D','E','F'])
print(df)

print("---------------------------")

#Seccion superior (encabezado)
print(df.head(2)) # Aqui lo que traemos es dos filas de nuestro encabezado

print("---------------------------")

#Dimension del DataFrame
print(df.shape)

print("---------------------------")

#Calculo de estadisticas generales de la tabla
print(df.describe())

print("---------------------------")

#Nombre de las columnas
print(df.columns)

print("---------------------------")

#Nombre de los renglones
print(df.index)

print("---------------------------")

#Adicion de una nueva fila para el DatFrame
df.loc['G'] = [11,12,13]
print(df)

print("---------------------------")

#Adicion de una nueva columna para el DataFrame
df['H'] = [17,16,15,14]
print(df)

print("---------------------------")

#Extraccion de columnas del DataFrame
df2 = df[["E","H"]]
print(df2)

print("---------------------------")

#Extraccion de renglones del DataFrame
df3 = df.iloc[0:2] # Aqui me va a extraer los primeros dos renglones
print(df3)

print("---------------------------")

#Cambiar el nombre de todas las columnas
df.columns = ['Column 1','Column 2','Column 3','Column 4']
print(df)

print("---------------------------")

#Cambiar el nombre de solo la columna que nostros querramos
'''
De lado izquierdo debemos de colocar el nombre anterior de la columna y de lado izquierdo el nuevo nombre
Ademas de que al final debemos de colocar inplace = True para decir que lo cambio
'''
df.rename(columns = {'Column 1' : 'Columna N°1','Column 2' : 'Columna N°2'}, inplace = True) 
print(df)

print("---------------------------")

#Cambiar el nombre de solo la fila que nostros querramos

df.rename(index = {"A" : "Fila 1", "B" : "Fila 2"}, inplace=True)
print(df)

print("---------------------------")

#Ordenamiento de nuestro DataFrame
df4 = df.sort_values("Column 4", ascending=True) #Aqui esta en forma ascendente, si lo queremos en descendente solo lo colocamos en False
print(df4)

print("---------------------------")

#Verificacion de condiciones en DataFrames
verificacion = df["Columna N°2"] > 5
print(verificacion)

print("---------------------------")

#Verificaciuon de condiciones pero que solo nos muestre los valores de nuestro DataFrame
verificacion2 = df[df["Columna N°2"] > 5]
print(verificacion2)

print("---------------------------")

#Checar tambien multiples condiciones en nuestro DataFrame
condcion1 = df["Columna N°1"] > 1
condcion2 = df["Columna N°2"] < 12
print(df[condcion1 & condcion2])

print("------------Ejercicio 1---------------")

#Ejercicio 1
new_array = np.array([
    ["Bella","Labrador","Cafe",56,24,"2013-07-01"],
    ["Charlie","Poodle","Negro",43,24,"2016-09-01"],
    ["Lucy","Chow Chow","Cafe",46,24,"2014-08-25"],
    ["Cooper","Schnauzer","Gris",49,17,"2011-12-11"],
    ["Bernie","San Bernardo","Blanco",77,74,"2018-02-27"]
])

##Mandamos a llamar a la libreria de pandas para asignar los titulos del DataFrame
new_df = pd.DataFrame(data=new_array, columns=["Nombre","Raza","Color","Altura_cm","Peso_kg","Fecha_Nac"])

##Inciso 1
new_df2 = new_df[new_df["Fecha_Nac"] < "2015-01-01"]

##Inciso 2
new_df["Altura_cm"] = new_df["Altura_cm"].astype(int) #Aqui lo que hacemos es que convertimos todos los valores de esa columna a numeros enteros
new_df3 = new_df[new_df["Altura_cm"] > 50]

##Inciso 3
new_df["Peso_kg"] = new_df["Peso_kg"].astype(int)
new_df["IMM"] = new_df["Peso_kg"] / (new_df["Altura_cm"] / 100) ** 2

#Otras opciones
especific_df = new_df[["Nombre","Raza","IMM"]]
especific_df2 = especific_df.sort_values("IMM",ascending=True)
print(especific_df2)
print("---------------------------")