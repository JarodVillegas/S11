import math
import urllib.request

print("Version 3: Dataset alojado en linea (Github)\n")

#Enlace desde Github
url = "https://raw.githubusercontent.com/JarodVillegas/Dataset/refs/heads/main/dataset.csv"

#Dataset vacio
dataset = []

#Se abre el url de Github y se decodifica con "utf-8" el cual traduce letras/numeros a lenguaje de maquina (Binario)
print("Conectando desde Github")
respuesta = urllib.request.urlopen(url)
lineas = respuesta.read().decode('utf-8').strip().split('\n')

#Hacemos un salto para que no lea el encabezado (0) y empiece desde la segunda linea (1)
for linea in lineas[1:]:
    if linea.strip(): #Se ignoran las lineas en blanco 
        fila = linea.split(',')
        #Despues se procesan los numeros de cada fila
        datos = [float(fila[0]), float(fila[1]), float(fila[2]), int(fila[3])]
        dataset.append(datos)
print(f"Se cargaron {len(dataset)} registros desde el enlace\n")

#Transaccion prueba
nueva_transac = [1000.0, 100.0, 2]
#Lista vacia
distancias = []

for fila in dataset:
    monto, km, nivel, verificacion = fila
    #Formula Euclidiana
    distancia = math.sqrt(
        (monto - nueva_transac[0]) ** 2 +  (km - nueva_transac[1]) ** 2 + (nivel- nueva_transac[2]) ** 2)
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