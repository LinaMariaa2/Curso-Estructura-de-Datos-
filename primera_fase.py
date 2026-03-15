# SIMULADOR MATRICULA - Lina Maria Ortega Imbus -145

import time # funciones que nos permiten manipular la fecha y la hora 
import os

# Variables
contrasenia_generica = "2046"
pregunta_seguridad = '¿Cual es tu animal favorito?'
respuesta_seguridad = 'lagarto'
valor_credito = 159000


print("Lina Maria Ortega Imbus")
print("SIMULADOR MATRICULA - ESTRUCTURA DE DATOS")

animacion = ["🚀"]

for i in range(5):
    print(animacion[i % len(animacion)] * (i % 5 + 1))
    time.sleep(0.5)

print("\n----------------------------------------------------")
print('Si no sabes tu contraseña Ingresa la palabra "OLVIDE" ⚠️')

#VALIDACIÓN CONTRASEÑA 

cont = 0
intentos_maximos = 3

while True:
    contrasenia = input("Ingresa La contraseña: ")
    
    if contrasenia == contrasenia_generica:
        print("Es correcta, redirigiendo...")
        time.sleep(2)
        os.system("cls")
        break

    elif contrasenia == 'OLVIDE':
        respuesta = input(f'{pregunta_seguridad}: ')
        if respuesta == respuesta_seguridad:
            contrasenia_generica = input('Ingresa tu nueva contraseña: ')
            print("Contraseña actualizada correctamente")
        else:
            print('Respuesta incorrecta ❌')

    else:
        cont += 1
        print("Contraseña incorrecta")
        if cont == intentos_maximos:
            print("🔒 Demasiados intentos. Bloqueado por 5 segundos")
            time.sleep(5)
            cont = 0

# DATOS DEL ESTUDIANTE 

while True:
    documento_estudiante = input("Ingresa tu tipo de documento (Cc, Ti): ").strip().lower()
    if documento_estudiante in ["cc", "cedula", "cédula"]:
        documento_estudiante = "Cc"
        break
    elif documento_estudiante in ["ti", "tarjeta de identidad"]:
        documento_estudiante = "Ti"
        break
    else:
        print("Solo CC o TI")

num_documento = input('Numero de Identificacion: ')
nombre_completo_estudiante = input('Nombre completo: ')

# VALIDAR CREDITOS (1-21)
while True:
    cantidad_creditos_matricular = int(input('Numero de creditos a matricular (1-21): '))
    if 1 <= cantidad_creditos_matricular <= 21:
        break
    else:
        print("Los creditos deben estar entre 1 y 21")

# VALIDAR ESTRATO (1-6)
while True:
    estrato = int(input("Estrato socioeconomico (1-6): "))
    if 1 <= estrato <= 6:
        break
    else:
        print("Estrato invalido")

# DESCUENTO POR ESTRATO
if estrato in [1, 2]:
    descuento_estrato = 0.15
elif estrato in [3, 4]:
    descuento_estrato = 0.10
else:
    descuento_estrato = 0.05

# GENERO
while True:
    genero = input("Genero 1.Mujer 2.Hombre: ")
    if genero == "1":
        genero = "Mujer"
        break
    elif genero == "2":
        genero = "Hombre"
        break
    else:
        print("Opcion invalida")

# CERTIFICADO ELECTORAL
while True:
    certificado = input("¿Tiene certificado electoral? (si/no): ").strip().lower()
    if certificado == "si":
        descuento_certificado = 0.10
        certificado_texto = "Si"
        break
    elif certificado == "no":
        descuento_certificado = 0
        certificado_texto = "No"
        break
    else:
        print("Respuesta invalida")

# CALCULOS

valor_base = cantidad_creditos_matricular * valor_credito
descuento_total = descuento_estrato + descuento_certificado
valor_descuento = valor_base * descuento_total
valor_final = valor_base - valor_descuento

# RESULT

print("\n=========== RESULTADO ===========")
print(f"Identificacion ({documento_estudiante}): {num_documento}")
print(f"Nombre: {nombre_completo_estudiante}")
print(f"Genero: {genero}")
print(f"Creditos matriculados: {cantidad_creditos_matricular}")
print(f"Estrato: {estrato}")
print(f"Certificado electoral: {certificado_texto}")
print(f"Valor base matricula: ${valor_base:,.0f}")
print(f"Descuento total aplicado: {descuento_total*100}%")
print(f"Valor descontado: ${valor_descuento:,.0f}")
print(f"VALOR FINAL A PAGAR: ${valor_final:,.0f}")
