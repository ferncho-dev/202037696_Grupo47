# ESCENARIO 1: Sensor BME680
# Script de consulta segura del mapa de registros

mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": False,
        "calib_val": 14,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

max_consultas = 5
contador = 0

while contador < max_consultas:

    consulta = input(
        "\nIngrese una dirección hexadecimal o nombre de registro: "
    ).strip()

    contador += 1

    # Consulta por dirección hexadecimal
    registro = mapa_bme680.get(consulta)

    if registro is not None:
        print("\nRegistro encontrado:", consulta)
        print("status:", registro.get("status"))
        print("calib_val:", registro.get("calib_val"))
        print("limit:", registro.get("limit"))

    else:
        # Consulta por nombre de parámetro
        encontrado = False

        for direccion, datos in mapa_bme680.items():
            valor = datos.get(consulta)

            if valor is not None:
                print("\nParámetro encontrado:")
                print("Dirección:", direccion)
                print("Registro:", consulta)
                print("Valor:", valor)
                encontrado = True

        if not encontrado:
            print("\nConsulta no encontrada.")

    print("Consulta", contador, "de", max_consultas)

print("\nSe alcanzó el número máximo de consultas.")
print("Programa finalizado.")
