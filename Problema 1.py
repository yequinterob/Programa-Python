# -------------------------------------------------------
# Programa: Ingeneria de sistemas
# Autor: Yenifer Eliana Quintero Bermudez
# Descripción:
# Este programa clasifica el nivel de compromiso
# de las sesiones de clientes según la duración
# y la cantidad de clics realizados.
# -------------------------------------------------------

# Matriz con los datos de las sesiones
# [ID Cliente, Duración (segundos), Eventos Clics]

sesiones = [
    ["C001", 220, 10],
    ["C002", 45, 2],
    ["C003", 120, 5],
    ["C004", 300, 15],
    ["C005", 70, 1]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Informe final
print("==========================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("==========================================")

# Recorrer la matriz
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamado a la función
    clasificacion = clasificar_compromiso(duracion, clics)

    # Mostrar resultado
    print(f"Cliente: {id_cliente} --> Compromiso: {clasificacion}")

print("==========================================")

