#Espacio para declarar diccionarios para control de flujo.
opciones = {
    "1": 1,
    "i": 1,
    "ingresar": 1,
    "2": 2,
    "s": 2,
    "salir": 2
}



#Primero le damos la bienvenida al usuario.

print("Bienvenido al sistema de inventario.")


#Creamos un bucle para permitirle al usuario ingresar multiples productos.
#Creamos la variable "salir_bucle" para que funcione como interruptor.

salir_bucle = 0
while salir_bucle == 0:

    #Declaramos el valor de nombre para futuro tratamiento.

    nombre = ""

    while nombre == "": #Se reproduce hasta que el usuario ingrese el nombre del producto.
        #Solicitamos el nombre del producto.
        nombre = input("Por favor introduzca el nombre del producto: ").lower().strip() #Usamos lower() y strip() para eliminar espacios incorrectos y convertir el texto en minusculas.
        if nombre == "": #Verificamos que haya dejado el espacio en blanco.
            print("No puedes dejar este espacio en blanco!")

    #Creamos la variable "salir_precio" para que funcione como interruptor.

    salir_precio = 0
    while salir_precio == 0: #Se reproduce hasta que el usuario ingrese un precio valido.
        #Ahora, solicitamos el precio del producto.
        try:
            precio = float(input("Por favor ingresa el valor unitario del producto (En numeros, acepta decimales): ")) #Usamos float() para permitir el ingreso de decimales.
            if precio > 0:
                salir_precio += 1 #Salimos del bucle una vez el usuario muestre un precio valido.
            else:
                print("Ingrese un precio valido!") #Si no, se muestra un error y se repite el bucle
        except ValueError:
            print("Ingrese un numero valido.") #Mostramos un error si el usuario ingresa un valor alfabetico.

    #Realizamos un proceso parecido para definir la cantidad del producto.

    #Empezamos por el interruptor del bucle, en este caso "salir_cantidad".

    salir_cantidad = 0
    while salir_cantidad == 0: #Se reproduce hasta que el usuario ingrese una cantidad valida.
        try:
            cantidad = int(input("Por favor ingresa la cantidad de productos (En numeros): ")) #Usamos int() en vez de float() ya que estamos hablando de cantidad de productos, no puede haber 0.4 productos.
            if cantidad > 0:
                salir_cantidad += 1 #Salimos del bucle una vez el usuario muestre un precio valido.
            else:
                print("Ingrese una cantidad valida!")  #Si no, se muestra un error y se repite el bucle.
        except ValueError:
            print("Ingrese un numero valido.") #Mostramos un error si el usuario ingresa un valor alfabetico.

    #Ahora, vamos a realizar el tratamiento de los datos, en este caso, el valor total del producto.

    valor_total = cantidad * precio

    #Listo, ahora se lo mostraremos al usuario.

    print(f"Listo! Recuento del producto '{nombre}'\n---Precio unitario: ${precio}\n---Cantidad: {cantidad} unidad(es)\n--- Precio total: ${valor_total}")

    #Creamos un nuevo bucle para que el usuario decida si ingresar un nuevo producto o terminar el programa.
    salir_opciones = 0
    while salir_opciones == 0:    
        decision = input("Opciones:\n1.Ingresar un nuevo producto.\n2.Salir.\n--- ").lower().strip() #Usamos nuevamente .lower() y .strip() para controlar de manera eficaz la respuesta del usuario.
        if decision in opciones: #Si la respuesta está dentro del diccionario "opciones", sigue con el programa, si no, se repite el bucle.
            opcion = opciones[decision]
            if opcion == 1:
                print("Continuando...")
                salir_opciones += 1
            elif opcion == 2:
                salir_bucle += 1
                salir_opciones +=1
        else:
            print("Seleccione una opcion valida!")



#El programa solicita distintos valores al usuario, como el nombre del producto, la cantidad y el valor unitario, para luego mostrarle un recuento de la información.
#El programa permite realizar multiples solicitudes en una sola activacion, gracias al uso de while loops.
#El programa detecta y permite corregir errores de sintaxis ingresados por el usuario sin crashearse.