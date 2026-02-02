import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cost_of_living.csv")

filas, columnas = df.shape
promedio = df["Cost of living, 2017"].mean()

max_pais = df.loc[df["Cost of living, 2017"].idxmax()]
min_pais = df.loc[df["Cost of living, 2017"].idxmin()]

peru = df[df["Countries"] == "Peru"]

print("Número de filas:", filas)
print("Número de columnas:", columnas)
print("Costo de vida promedio:", round(promedio, 2))
print("País con costo de vida más alto:", max_pais["Countries"])
print("País con costo de vida más bajo:", min_pais["Countries"])
print("Costo de vida en Perú:", peru["Cost of living, 2017"].values[0])
print("Ranking de Perú:", peru["Global rank"].values[0])

top10 = df.sort_values("Cost of living, 2017", ascending=False).head(10)
bottom10 = df.sort_values("Cost of living, 2017").head(10)

top10.plot(x="Countries", y="Cost of living, 2017", kind="bar", title="Top 10 países con mayor costo de vida")
plt.show()

bottom10.plot(x="Countries", y="Cost of living, 2017", kind="bar", title="Top 10 países con menor costo de vida")
plt.show()

america = df[df["Continent"] == "America"]
america.plot(x="Countries", y="Cost of living, 2017", kind="bar", figsize=(12,6), title="Costo de vida en América")
plt.show()
