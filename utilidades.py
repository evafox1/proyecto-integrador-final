# Clase Contacto
class Contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo


# Función para agregar contacto
def agregar_contacto(contactos, nombre, telefono, correo):
    contacto = Contacto(nombre, telefono, correo)
    contactos.append(contacto)
    return contacto


# Función para validar correo
def validar_correo(correo):
    if "@" in correo:
        return True
    else:
        return False


# Función para buscar contacto
def buscar_contacto(contactos, nombre):
    for contacto in contactos:
        if contacto.nombre == nombre:
            return contacto
    return None


# Función para eliminar contacto
def eliminar_contacto(contactos, nombre):
    contacto = buscar_contacto(contactos, nombre)

    if contacto is not None:
        contactos.remove(contacto)
        return True
    else:
        return False


# Función para mostrar contactos
def mostrar_contactos(contactos):
    for contacto in contactos:
        print(f"\nNombre: {contacto.nombre}")
        print(f"Teléfono: {contacto.telefono}")
        print(f"Correo: {contacto.correo}")

    return len(contactos)