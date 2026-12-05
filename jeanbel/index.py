
META = 1000
hombres_170 = 0
personas = 0
viudas = 0
mayores = 0
def calculadora_mayores(mensaje):
    while True:
        valor = input(mensaje).strip()
        return int(valor)
    print("por favor ingrese un numero entero valido")
def calculadora_sexo(mensaje):
    while True:
        sexo = input(mensaje).strip().lower()
        if sexo in ["m", "f"]:
            return sexo
        print("por favor ingrese un sexo valido (M/F)")
def calculadora_mujeres_viudas(mensaje):
    while True:
        viudas = input(mensaje).strip().lower()
        if viudas in ["casada", "soltera", "viuda", "divorciada"]:
            return viudas
        print("por favor ingrese un estado civil valido (casada/soltera/viuda/divorciada)")
def calculadora_hombres_170(estatura, sexo):
    while True:
        estatura = input("Ingrese la estatura de la persona en metros (ejemplo: 1.70): ").strip()
        if sexo == "m" and estatura >= "1.70":
            return estatura
        elif sexo == "f":
            return estatura


    

while personas < META:
    edad = calculadora_mayores("Ingrese la edad de la persona: ")
    sexo = calculadora_sexo("Ingrese el sexo de la persona (M/F): ")
    viuda = calculadora_mujeres_viudas("Ingrese el estado civil de la persona (casada/soltera/viuda/divorciada): ")
    estatura = calculadora_hombres_170("ingrese la estatura de la persona en metros (ejemplo: 1.70): ", sexo)

    if edad > 18:
        mayores += 1
    if sexo == "m" and estatura >= "1.70":
        hombres_170 += 1
    if sexo == "f" and viuda == "viuda":
        viudas += 1        
    print(
        f"Acumulado -> hombres 170cm: {hombres_170}"
        f" | mujeres viudas: {viudas}"
        f" | personas mayores de 18 años: {mayores}"
    )
print("Se ha alcanzado la meta de 1000 personas.")
print(f"a) Hombres de 170cm: {hombres_170}")
print(f"b) Mujeres viudas: {viudas}")
print(f"c) Personas mayores de 18 años: {mayores}")