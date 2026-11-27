# ESCENARIO 4: Control de caudal

caudal = 15

for ciclo in range(50):

    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5

    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1

    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0
