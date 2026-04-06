import math# --- Función para obtener entradas de usuario con validación ---def obtener_entrada(tipo, mensaje, opciones=None, rango=None):

while True:

entrada = input(mensaje).strip()

try:

if tipo == 'float':

valor = float(entrada)

if rango and not (rango[0] <= valor <= rango[1]):

print(f"⚠️ Error: Ingrese un valor entre {rango[0]} y {rango[1]}.")

continue

return valor

elif tipo == 'int':

valor = int(entrada)

if rango and not (rango[0] <= valor <= rango[1]):

print(f"⚠️ Error: Ingrese un valor entre {rango[0]} y {rango[1]}.")

continue

if opciones and valor not in opciones:

print(f"⚠️ Error: Ingrese una de las opciones válidas: {opciones}.")

continue

return valor

else:

return entrada

except ValueError:

print("⚠️ Error: Ingrese un número válido.")# --- Función Principal de Cálculo y Ejecución ---def calcular_riesgo_cardiovascular():

print("\n--- 🩺 Calculadora de Riesgo Cardiovascular Completa 🩺 ---")

print("Modelo: Framingham base con ajuste por factores de estilo de vida.")

print("----------------------------------------------------------------")



# 1. ENTRADA DE VARIABLES


# Numéricas

edad = obtener_entrada('int', "Edad (años): ", rango=[30, 80])

genero = obtener_entrada('int', "Género (Hombre=1, Mujer=0): ", opciones=[0, 1])

altura_cm = obtener_entrada('float', "Altura (cm): ", rango=[100, 250])

peso = obtener_entrada('float', "Peso (kg): ", rango=[30, 200])

pas = obtener_entrada('int', "Presión sistólica (mmHg): ", rango=[90, 200])

pad = obtener_entrada('int', "Presión diastólica (mmHg): ", rango=[50, 120])


# Categóricas (1, 2, 3)

colesterol_cat = obtener_entrada('int', "Colesterol (1=Normal, 2=Alto, 3=Muy Alto): ", opciones=[1, 2, 3])

glucosa_cat = obtener_entrada('int', "Glucosa (1=Normal, 2=Alta/Pre-Diab, 3=Diabético): ", opciones=[1, 2, 3])


# Binarias (1=Sí, 0=No)

fuma = obtener_entrada('int', "¿Fuma? (1=Sí, 0=No): ", opciones=[0, 1])

alcohol = obtener_entrada('int', "Alcohol (1=Sí, 0=No): ", opciones=[0, 1])

actividad_fisica = obtener_entrada('int', "Actividad física (1=Sí, 0=No): ", opciones=[0, 1])



# 2. CÁLCULO DE IMC

altura_m = altura_cm / 100.0

imc = round(peso / (altura_m ** 2), 2)


# 3. PREPARACIÓN PARA EL MODELO FRAMINGHAM (SIMULADO)


# Simulación para las ecuaciones de Framingham (requieren valores numéricos)

colesterol_total_simulado = 180 if colesterol_cat == 1 else 240

colesterol_hdl_simulado = 40 # Valor base constante para el ejemplo

diab_simulado = 1 if glucosa_cat == 3 else 0

trata_pa_simulado = 1 if pas >= 140 or pad >= 90 else 0



# 4. CÁLCULO DE LA PUNTUACIÓN DE RIESGO (FRAMINGHAM BASE)


try:

if genero == 1: # Hombre

# Coeficientes Framingham simplificados para Hombres

suma_puntos = (0.94 * math.log(edad)) + \

(0.23 * math.log(colesterol_total_simulado)) + \

(-0.19 * math.log(colesterol_hdl_simulado)) + \

(0.18 * math.log(pas)) + \

(0.71 * diab_simulado) + \

(0.63 * fuma) + \

(0.52 * trata_pa_simulado) - 22.1

tasa_supervivencia = 0.88

else: # Mujer (genero == 0)

# Coeficientes Framingham simplificados para Mujeres

suma_puntos = (1.11 * math.log(edad)) + \

(0.25 * math.log(colesterol_total_simulado)) + \

(-0.21 * math.log(colesterol_hdl_simulado)) + \

(0.28 * math.log(pas)) + \

(0.65 * diab_simulado) + \

(0.92 * fuma) + \

(0.33 * trata_pa_simulado) - 29.8

tasa_supervivencia = 0.95



# Fórmula final de riesgo a 10 años

riesgo_porcentaje = (1 - (tasa_supervivencia ** math.exp(suma_puntos))) * 100

puntaje_riesgo = round(riesgo_porcentaje, 2)


except ValueError:

print("\n--- ERROR ---")

print("Error en el cálculo. Asegúrese de que todas las entradas numéricas sean mayores a cero.")

return



# 5. AJUSTE DE RIESGO POR FACTORES ADICIONALES (Estilo de Vida)


ajuste_puntos = 0


# IMC: Aumentar riesgo si el IMC es alto

if imc >= 30: # Obesidad

ajuste_puntos += 3

elif imc >= 25: # Sobrepeso

ajuste_puntos += 1
