import math
import csv
import os

print("Version 2: Dataset almacenado de forma local\n")

#Dataset vacio
dataset = []

#Buscara la ruta de donde se encuentre el archivo
directorio = os.path.dirname(os.path.abspath(__file__))
#Uniremos la ruta del archivo con el nombre del archivo "dataset.csv"
ruta = os.path.join(directorio, 'dataset.csv')

#Se lee el archivo con la ruta
with open(ruta, mode='r') as archivo:
    lector_csv = csv.reader(archivo)
    next(lector_csv) #Sirve para saltar el encabezado del archivo "dataset.csv"
    
    for fila in lector_csv:
        #Convertimos los datos de texto (Python leera .csv como texto) a numeros y los agregamos a la lista
        datos = [float(fila[0]), float(fila[1]), float(fila[2]), int(fila[3])]
        dataset.append(datos)

#Usamos nuestra transaccion prueba
nueva_transac = [50.0, 30.0, 1]
distancias = []

for fila in dataset:
    monto, km, nivel, verificacion = fila
    #Formula Euclidiana
    distancia = math.sqrt(
        (monto - nueva_transac[0]) ** 2 + (km - nueva_transac[1]) ** 2 + (nivel - nueva_transac[2]) ** 2)
    distancias.append((distancia, fila))

#Ordena la lista de puntos de la formula euclidiana
distancias.sort()

parecido = distancias[0]
print(f"Caso parecido > puntuaje: {parecido[0]:.2f} & fila: {parecido[1]}")

#[0] Obtenemos puntos y fila que menos saco del dataset
#[1] Obtenemos solo datos de la fila del dataset
#[3] Agarramos el numero de verificacion
resultado = distancias[0][1][3]

if resultado == 1:
    print("Resultado: Alerta de fraude\n")
else:
    print("Resultado: Transaccion legitima\n")