print("CREADOR Y CONSULTOR DE USUSARIOS")

nombres=[]
correos=[]
usuarios=[]
contraseñAs=[]

try:
    decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3: Salir."))
except:
    print("Digita una opción válida.")
    decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3: Salir."))
while decision != 1 and decision != 2 and decision != 3:
    print("Digita una opción válida.")
    decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3: Salir."))
    
def accion(decision):
    if decision == 1:
        nombre = input("Digita tu nombre completo: ").title().strip()
        print("Tu nombre completo es: ", nombre)
        nombre_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
        try:
            while nombre_correcto != 1 and nombre_correcto != 2:
                print("Digita una opción válida.")
                print("Tu nombre completo es: ", nombre)
                nombre_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while nombre_correcto==2:
                nombre = input("Digita tu nombre completo: ").title().strip()
                print("Tu nombre completo es: ", nombre)
                nombre_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while nombre_correcto==1:
                break
        except:
            while nombre_correcto != 1 and nombre_correcto != 2:
                print("Digita una opción válida.")
                print("Tu nombre completo es: ", nombre)
            nombre_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while nombre_correcto==2:
                nombre = input("Digita tu nombre completo: ").title().strip()
                print("Tu nombre completo es: ", nombre)
                nombre_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while nombre_correcto==1:
                break
        nombres.append(nombre)
        
        correo = input("Digita tu correo electrónico: ").lower().strip()
        while "@" and "." not in correo:
            print("Digita un correo válido.")
            correo = input("Digita tu correo electrónico: ").lower().strip()
        while "@" and "." in correo:
            break
        while correo in correos:
                print("El correo", correo, "ya se encuentra registrado. Inténtalo de nuevo.")
                correo = input("Digita tu correo electrónico: ").lower().strip()
                while "@" or "." not in correo:
                    print("Digita un correo válido.")
                    correo = input("Digita tu correo electrónico: ").lower().strip()
                while "@" and "." in correo:
                    break
        while correo not in correos:
            break
        print("Tu correo electrónico es: ", correo)
        correo_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
        try:
            while correo_correcto != 1 and correo_correcto != 2:
                print("Digita una opción válida.")
                print("Tu correo electrónico es: ", correo)
                correo_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while correo_correcto==2:
                correo = input("Digita tu correo electrónico: ").lower().strip()
                print("Tu correo electrónico es: ", correo)
                correo_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while correo_correcto==1:
                break
        except:
            while correo_correcto != 1 and correo_correcto != 2:
                print("Digita una opción válida.")
                print("Tu correo electrónico es: ", correo)
                correo_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while correo_correcto==2:
                correo = input("Digita tu correo electrónico: ").lower().strip()
                print("Tu nombre completo es: ", correo)
                correo_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while correo_correcto==1:
                break
        correos.append(correo)

        usuario = input("Crea tu nombre de usuario: ").strip()
        while usuario in usuarios:
                print("El nombre de usuario", usuario, " ya se encuentra registrado. Inténtalo de nuevo.")
                usuario = input("Crea tu nombre de usuario: ").strip()
        while usuario not in usuarios:
            break
        print("Tu nombre de usuario es: ", usuario)
        usuario_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
        try:
            while usuario_correcto != 1 and usuario_correcto != 2:
                print("Digita una opción válida.")
                print("Tu nombre de usuario es: ", usuario)
                usuario_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while usuario_correcto==2:
                usuario = input("Crea tu nombre de usuario: ").strip()
                print("Tu nombre de usuario es: ", usuario)
                usuario_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while usuario_correcto==1:
                break
        except:
            while usuario_correcto != 1 and usuario_correcto != 2:
                print("Digita una opción válida.")
                print("Tu nombre de usuario es: ", usuario)
            usuario_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while usuario_correcto==2:
                usuario = input("Crea tu nombre de usuario: ").strip()
                print("Tu nombre de usuario es: ", usuario)
                usuario_correcto=int(input("¿Esto es correcto? 1: Si. 2. No."))
            while usuario_correcto==1:
                break
        usuarios.append(usuario)
        
        contraseña = input("Crea tu contraseña: ")
        contraseña_confirmacion = input("Vuelve a escribir tu contraseña: ")
        while contraseña != contraseña_confirmacion:
            print("Las contraseñas proporcionadas son distintas")
            contraseña = input("Crea tu contraseña: ")
            contraseña_confirmacion = input("Vuelve a escribir tu contraseña: ")
        while contraseña == contraseña_confirmacion:
            print("¡Usuario guardado exitosamente!")
            break
        contraseñAs.append(contraseña)
        try:
            decision = int(input("Selecciona la opción que deseas: 1: Crear otro usuario. 2: Consultar datos de un usuario. 3. Salir"))
        except:
            print("Digita una opción válida.")
            decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3. Salir"))
        while decision != 1 and decision != 2 and decision != 3:
            print("Digita una opción válida.")
            decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. "))
        accion(decision)
        
    elif decision == 2:
        correo_consultado=input("Digita tu correo electrónico: ")
        if correo_consultado in correos:
            print("El correo proporcionado si cuenta con un usuario:")
            ubicacion_correo = correos.index(correo_consultado)
            print("Nombre:", nombres[ubicacion_correo])
            print("Correo electrónico:", correos[ubicacion_correo])
            print("Usuario: ", usuarios[ubicacion_correo])
        else: 
            print("El correo proporcionado no cuenta con un usuario.")
        try:
            decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3. Salir"))
        except:
            print("Digita una opción válida.")
            decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. 3. Salir"))
        while decision != 1 and decision != 2 and decision != 3:
            print("Digita una opción válida.")
            decision = int(input("Selecciona la opción que deseas: 1: Crear usuario. 2: Consultar datos de un usuario. "))
        accion(decision)
  
    else:
        print("Gracias por su interacción.")
        
accion(decision)