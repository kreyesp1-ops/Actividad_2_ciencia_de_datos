import numpy as np
from statistics import mode

# =========================
# FUNCIONES MANUALES (para cumplir requisito)
# =========================

def media_manual(lista):
    return sum(lista) / len(lista)

def max_manual(lista):
    mayor = lista[0]
    for i in lista:
        if i > mayor:
            mayor = i
    return mayor

def min_manual(lista):
    menor = lista[0]
    for i in lista:
        if i < menor:
            menor = i
    return menor

# =========================
# 1️⃣ PIB
# =========================
pib = [4.5, 3.2, 2.8, 1.4, -7.0, 10.6, 7.3, 3.5, 1.2, 0.6]

print("PIB")
print("Media:", media_manual(pib))
print("Máximo:", max_manual(pib))
print("Mínimo:", min_manual(pib))
print("Años positivos:", sum(1 for x in pib if x > 0))

# Interpretación
print("El dato negativo reduce la media general.\n")

# =========================
# 2️⃣ Temperaturas
# =========================
temperaturas = [14, 15, 14, 13, 13, 12, 12, 13, 14, 14, 15, 14]

print("Temperaturas")
print("Media:", np.mean(temperaturas))
print("Mediana:", np.median(temperaturas))
print("Moda:", mode(temperaturas))
print("Máx:", np.max(temperaturas))
print("Mín:", np.min(temperaturas))
print("Meses <14:", sum(1 for x in temperaturas if x < 14), "\n")

# =========================
# 3️⃣ Salarios
# =========================
salarios = [737717, 781242, 828116, 877803, 908526, 1000000, 1160000, 1300000]

print("Salarios")
print("Media:", np.mean(salarios))
print("Mediana:", np.median(salarios))

incrementos = [salarios[i+1] - salarios[i] for i in range(len(salarios)-1)]
print("Incremento máximo:", max(incrementos))

print("Años sobre promedio:", sum(1 for x in salarios if x > np.mean(salarios)), "\n")

# =========================
# 4️⃣ Café
# =========================
cafe = [14.2, 13.8, 14.5, 13.3, 12.6, 13.9, 11.5, 12.8, 14.0, 13.4]

print("Café")
print("Media:", np.mean(cafe))
print("Mediana:", np.median(cafe))
print("Máx:", np.max(cafe))
print("Mín:", np.min(cafe))
print("Años >13:", sum(1 for x in cafe if x > 13), "\n")

# =========================
# 5️⃣ Dengue
# =========================
dengue = [12, 15, 14, 20, 18, 17, 19, 25, 22, 18, 16, 14, 13, 15, 21]

print("Dengue")
print("Media:", np.mean(dengue))
print("Mediana:", np.median(dengue))
print("Moda:", mode(dengue))
print("Máx:", np.max(dengue))
print("Días >18:", sum(1 for x in dengue if x > 18), "\n")

# =========================
# 6️⃣ Puntajes
# =========================
puntajes = [250,270,300,290,310,280,260,275,295,305,310,280,270,260,250,300,320,310,295,285]

print("Puntajes")
print("Media:", np.mean(puntajes))
print("Moda:", mode(puntajes))
print("Máx:", np.max(puntajes))
print("Mín:", np.min(puntajes))
print("Sobre media:", sum(1 for x in puntajes if x > np.mean(puntajes)), "\n")

# =========================
# 7️⃣ Ventas
# =========================
ventas = [45, 50, 48, 60, 55, 52, 70, 65, 58, 62, 59, 75]

print("Ventas")
print("Media:", np.mean(ventas))
print("Mediana:", np.median(ventas))
print("Máx:", np.max(ventas))
print("Meses >60:", sum(1 for x in ventas if x > 60), "\n")

# =========================
# 8️⃣ Desempleo
# =========================
desempleo = [9.4, 10.5, 11.2, 15.9, 13.7, 12.1, 11.0, 10.3]

print("Desempleo")
print("Media:", np.mean(desempleo))
print("Máx:", np.max(desempleo))
print("Mín:", np.min(desempleo))
print("Años >11:", sum(1 for x in desempleo if x > 11), "\n")

# =========================
# 9️⃣ Caudal
# =========================
caudal = [7200, 7500, 8000, 7800, 7600, 7400, 7100, 6900, 6700, 7000, 7300, 7600]

print("Caudal")
print("Media:", np.mean(caudal))
print("Máx:", np.max(caudal))
print("Mín:", np.min(caudal))
print("Meses >media:", sum(1 for x in caudal if x > np.mean(caudal)), "\n")

# =========================
# 🔟 Inflación
# =========================
inflacion = [3.8, 3.2, 3.5, 2.9, 1.6, 5.6, 9.3, 13.1]

print("Inflación")
print("Media:", np.mean(inflacion))
print("Mediana:", np.median(inflacion))
print("Máx:", np.max(inflacion))
print("Años < media:", sum(1 for x in inflacion if x < np.mean(inflacion)))

print("El valor alto aumenta significativamente la media.")