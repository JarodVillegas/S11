import math

print("Version 1: Dataset incluido en el codigo fuente\n")

#[Monto, Km, Nivel, Verificacion]
#Monto: Dinero gastado en la transaccion
#Km: Distancia entre el lugar que se hizo la compra
#Nivel: Jerarquia de la tarjeta de credito (1 Clasica, 2 Oro, 3 Platino, 4 Visa Signature)
#Verificacion: Verificacion de la tarjeta de credito (0 = Legitimo, 1 = Robo)
dataset = [
    [25.0   , 5.0   , 1, 0], #Legitimo
    [1200.0 , 15.0  , 3, 0], #Legitimo
    [45.0   , 8000.0, 1, 1], #Fraude
    [5000.0 , 9500.0, 3, 1], #Fraude
    [150.0  , 10.0  , 2, 0], #Legitimo
    [800.0  , 20.0  , 3, 0], #Legitimo
    [3000.0 , 5000.0, 2, 1]  #Fraude
]

#Prueba: Monto 4500 soles a 8500 km, tarjeta nivel 3
nueva_transac = [4500.0, 8500.0, 3]
#Lista vacia
distancias = []

for fila in dataset:
    monto, km, nivel, verificacion = fila
    #Formula Euclidiana
    distancia = math.sqrt(
        (monto - nueva_transac[0]) ** 2 + (km - nueva_transac[1]) ** 2 +(nivel - nueva_transac[2]) ** 2)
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