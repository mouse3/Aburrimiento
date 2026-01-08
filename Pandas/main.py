import pandas as pd

df = pd.read_csv("spells.csv")
#print(df.info)
print("\n\n")
#input("to wait")
#print(df.describe)

#Como saco el coste de mana?
#df_filtrado = df[df['Costo_Mana']>50][['ID', 'Costo_Mana']] # De df, selecciona las lineas que tengan la var. "Costo_Mana" mayor a 90 y dame su var. "ID" y "Costo_Mana"


df_filtrado=df[df['Clase_Hechizo']=="Control"][['ID', "Nombre_Hechizo", 'Clase_Hechizo']]
print(df_filtrado)
df_filtrado.to_csv("spells_filtrado.csv", index=False, encoding="utf-8")