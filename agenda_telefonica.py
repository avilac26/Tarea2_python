agenda = {}

def agregar_contacto(nombre, telefono):
    agenda[nombre] = telefono
    print("Contacto", nombre,"agregado correctamente.")

def buscar_contacto(nombre):
    claves_agenda=agenda.keys()
    if nombre in claves_agenda:
        print ("El teléfono de", nombre, "es", agenda[nombre])
    else:
        print ("No se encontró el contacto", nombre)

def eliminar_contacto(nombre):
    if nombre in agenda:
        del agenda[nombre]
        print ("Contacto", nombre, "eliminado correctamente")
    else:
        print ("No se encontró el contacto", nombre)

def menu_principal():
    print ("AGENDA TELEFÓNICA")
    print("===MENÚ PRINCIPAL===")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Salir")
    decision=input("")
    if decision == "1":
        nombre=input("Ingrese el nombre del contacto: ")
        telefono=input("Ingrese el número telefónico del contacto: ")
        agregar_contacto(nombre, telefono)
        menu_principal()
    elif decision == "2":
        nombre=input("Ingrese el nombre del contacto: ")
        buscar_contacto(nombre)
        menu_principal()
    elif decision == "3":
        nombre=input("Ingrese el nombre del contacto: ")
        eliminar_contacto(nombre)
        menu_principal()
    elif decision == "4":
        print("Gracias por su interacción.")
    else:
        print("Digite una opción válida.")
        menu_principal()
menu_principal()