import pandas as pd

df = pd.read_csv("spells.csv")
print(df.info) #nidea
#print(df.head()) #cinco primeras filas
#print(df.tail) # ultimas 5 filas
print("\n\n")
input("to wait")
print(df.describe) #nidea
#df.sort_index()
#df.sort_values()

"""
.info() # Info breve sobre cada columna y el marco de datos como un todo
.head(n) # Muestra las n primeras filas
.describe() #Retorna indicadores estadísticos generalizados basados en los datos almacenados en el dataframe.
.value_counts() #contea cada valor de la columna
.unique() # Si un mismo parámetro aparece varias veces, solo lo saca una vez(en este caso, el cliente solo aparece una vez).
.sum() #Suma todos los valores de una columna
.mean() #Hace la media de los valores
.median() #Hace la mediana de los valores
.max() #Toma la más alta
.min() #Toma la más pequeña
.groupby('producto')['precio_total'] # Divide el dataframe en grupos según los valores de una o más columnas(en este caso una), 
                                        aplica una función a cada grupo(como medias, sumas, conteos),
                                        combina los resultados en un nuevo DataFrame o Serie.
.reset_index() #Realiza un indexado
.sort_index(ascending=True) # Ordena las etiquetas según el indice.
                                axis=0 ordena filas(índice de filas).
                                axis=1 ordena columnas(indice columnas).
                                inplace=True Modifica el DataFrame directamente.
.sort_values() # Ordena por valores 
                    by="columa" columna o lista de columnas para ordenar
                    ascending = True Poco q decir...
                    inplace=True Modifica el DataFrame directamente.
                    na_position="last" controla dónde van los NaN.

.to_csv('archivo') #Pasa una DataFrame a un archivo CSV
                        index=False Para indicar si quieres insertar el índice que tenía antes, a este índice se le llama cabecera
                        encoding='utf-8' nada q comentar
clientes_mismo_dia = df[df['fecha'] == "2000-12-12e"] 

df_filtrado = df[df['Costo_Mana']>50][['ID', 'Costo_Mana']] # De df, 
                                                                selecciona las lineas que tengan la var. "Costo_Mana"
                                                                mayor a 90 y dame su var. "ID" y "Costo_Mana"
"""