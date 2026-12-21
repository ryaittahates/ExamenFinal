def leer_opcion():
 while True:
  print("\n========== MENÚ PRINCIPAL ==========\n1. Unidades por categoría\n2. Búsqueda de herramientas por rango de precio\n3. Actualizar precio de herramienta\n4. Agregar herramienta\n5. Eliminar herramienta\n6. Salir\n=====================================")
  try:
   opcion = int(input("Ingrese opción: "))
   if 1 <= opcion <= 6:
    return opcion
  except ValueError:
   pass
  print("Debe seleccionar una opción válida")


def unidades_categoria(herramientas, bodega, categoria):
 total = 0
 for codigo, datos in herramientas.items():
  if datos[1].lower() == categoria.strip().lower():
   total += bodega[codigo][1]
 print(f"El total de unidades disponibles es: {total}")


def busqueda_precio(herramientas, bodega, p_min, p_max):
 resultados = []
 for codigo, datos in bodega.items():
  precio, unidades = datos
  if p_min <= precio <= p_max and unidades != 0:
   resultados.append(f"{herramientas[codigo][0]}--{codigo}")
 resultados.sort(key=lambda elemento: (elemento.split("--")[0].casefold(), elemento.split("--")[1]))
 if resultados:
  print(f"Las herramientas encontradas son: {resultados}")
 else:
  print("No hay herramientas en ese rango de precios.")


def buscar_codigo(diccionario, codigo):
 for clave in diccionario:
  if clave == codigo:
   return True
 return False


def actualizar_precio(bodega, codigo, nuevo_precio):
 if buscar_codigo(bodega, codigo):
  bodega[codigo][0] = nuevo_precio
  return True
 return False


def validar_codigo(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_nombre(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_categoria(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_subcategoria(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_marca(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_pais(dato): return isinstance(dato, str) and bool(dato.strip())
def validar_es_electrica(dato): return isinstance(dato, str) and dato.strip().lower() in ("s", "n")
def validar_precio(dato): return isinstance(dato, int) and dato > 0
def validar_unidades(dato): return isinstance(dato, int) and dato >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
 if buscar_codigo(herramientas, codigo):
  return False
 herramientas[codigo] = [nombre, categoria, subcategoria, marca, pais_origen, es_electrica]
 bodega[codigo] = [precio, unidades]
 return True


def eliminar_herramienta(herramientas, bodega, codigo):
 if buscar_codigo(herramientas, codigo):
  del herramientas[codigo]
  del bodega[codigo]
  return True
 return False


def main():
 herramientas = {
  "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],
  "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],
  "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],
  "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],
  "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],
  "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True],
 }
 bodega = {"H001": [89990, 8], "H002": [12990, 15], "H003": [149990, 3], "H004": [199990, 0], "H005": [34990, 6], "H006": [79990, 4]}
 opcion = 0
 while opcion != 6:
  opcion = leer_opcion()
  if opcion == 1:
   unidades_categoria(herramientas, bodega, input("Ingrese categoría a consultar: "))
  elif opcion == 2:
   while True:
    try:
     p_min = int(input("Ingrese precio mínimo: "))
     p_max = int(input("Ingrese precio máximo: "))
    except ValueError:
     print("Debe ingresar valores enteros")
     continue
    if p_min < 0 or p_max < 0 or p_min > p_max:
     print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
     continue
    break
   busqueda_precio(herramientas, bodega, p_min, p_max)
  elif opcion == 3:
   repetir = "s"
   while repetir == "s":
    codigo = input("Ingrese código de la herramienta: ").strip().upper()
    while True:
     try:
      precio = int(input("Ingrese nuevo precio: "))
     except ValueError:
      print("El precio debe ser un número entero")
      continue
     if validar_precio(precio):
      break
     print("El precio debe ser mayor que cero")
    if actualizar_precio(bodega, codigo, precio): print("Precio actualizado")
    else: print("El código no existe")
    while True:
     repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
     if repetir in ("s", "n"): break
  elif opcion == 4:
   while True:
    codigo = input("Ingrese código de la herramienta: ").strip().upper()
    if validar_codigo(codigo): break
    print("El código no puede estar vacío")
   while True:
    nombre = input("Ingrese nombre: ").strip()
    if validar_nombre(nombre): break
    print("El nombre no puede estar vacío")
   while True:
    categoria = input("Ingrese categoría: ").strip()
    if validar_categoria(categoria): break
    print("La categoría no puede estar vacía")
   while True:
    subcategoria = input("Ingrese subcategoría: ").strip()
    if validar_subcategoria(subcategoria): break
    print("La subcategoría no puede estar vacía")
   while True:
    marca = input("Ingrese marca: ").strip()
    if validar_marca(marca): break
    print("La marca no puede estar vacía")
   while True:
    pais = input("Ingrese país de origen: ").strip()
    if validar_pais(pais): break
    print("El país de origen no puede estar vacío")
   while True:
    electrica = input("¿Es eléctrica? (s/n): ").strip().lower()
    if validar_es_electrica(electrica): break
    print("Debe responder s o n")
   while True:
    try:
     precio = int(input("Ingrese precio: "))
     if validar_precio(precio): break
     print("El precio debe ser mayor que cero")
    except ValueError:
     print("El precio debe ser un número entero")
   while True:
    try:
     unidades = int(input("Ingrese unidades: "))
     if validar_unidades(unidades): break
     print("Las unidades deben ser mayores o iguales a cero")
    except ValueError:
     print("Las unidades deben ser un número entero")
   agregado = agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais, electrica == "s", precio, unidades)
   print("Herramienta agregada" if agregado else "El código ya existe")
  elif opcion == 5:
   codigo = input("Ingrese código de la herramienta: ").strip().upper()
   eliminada = eliminar_herramienta(herramientas, bodega, codigo)
   print("Herramienta eliminada" if eliminada else "El código no existe")
 print("Programa finalizado.")


if __name__ == "__main__":
 main()



