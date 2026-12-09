import pandas as pd
import matplotlib.pyplot as plt

# Datos inventados de ventas por ruta (cajas)
datos = {
    "ruta": ["Ruta 1123", "Ruta 1125", "Ruta 1126", "Ruta 1127", "Ruta 1128"],
    "cajas": [320, 450, 280, 510, 390],
}

tabla = pd.DataFrame(datos)
print(tabla)

barras = plt.bar(tabla["ruta"], tabla["cajas"], color="#e43b44")
plt.bar_label(barras)
plt.title("Cajas vendidas por ruta")
plt.ylabel("Cajas")
plt.savefig("grafico_ventas.png")
plt.show()



