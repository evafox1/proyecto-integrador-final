from utilidades import Contacto, validar_correo, agregar_contacto, buscar_contacto, eliminar_contacto, mostrar_contactos

# Lista para almacenar contactos
contactos = []

# Sistema de agenda de contactos
while True:
    print("Agenda De Contactos ")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Eliminar contacto")
    print("4. Mostrar contactos")
    print("5. Salir")

    try:
        opcion = int(input("Selecciona una opción: "))

        # Agregar contacto
        if opcion == 1:
            nombre = input("Nombre: ")

            if nombre == "":
                print("Error: El nombre no puede estar vacío.")
                continue

            telefono = input("Teléfono: ")

            if not telefono.isdigit() or len(telefono) != 10:
                print("Error: Ingresa un teléfono de 10 dígitos.")
                continue

            correo = input("Correo electrónico: ")

            if not validar_correo(correo):
                print("Error: Correo electrónico inválido.")
                continue

            contacto = agregar_contacto(
                contactos, nombre, telefono, correo
            )

            print(f"Contacto {contacto.nombre} agregado correctamente.")

        # Buscar contacto
        elif opcion == 2:
            nombre = input("Nombre del contacto a buscar: ")
            contacto = buscar_contacto(contactos, nombre)

            if contacto is not None:
                print("\nContacto encontrado:")
                print(f"Nombre: {contacto.nombre}")
                print(f"Teléfono: {contacto.telefono}")
                print(f"Correo: {contacto.correo}")
            else:
                print(f"No se encontró el contacto {nombre}.")

        # Eliminar contacto
        elif opcion == 3:
            nombre = input("Nombre del contacto a eliminar: ")

            if eliminar_contacto(contactos, nombre):
                print(f"Contacto {nombre} eliminado correctamente.")
            else:
                print(f"No se encontró el contacto {nombre}.")

        # Mostrar contactos
        elif opcion == 4:
            if len(contactos) == 0:
                print("No hay contactos registrados.")
            else:
                total = mostrar_contactos(contactos)
                print(f"\nTotal de contactos: {total}")

        # Salir del programa
        elif opcion == 5:
            print("Programa finalizado.")
            break

        else:
            print("Error: Selecciona una opción del 1 al 5.")

    except ValueError:
        print("Error: Debes ingresar un número entero.")
