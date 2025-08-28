import os

#clase para almacenar nombre del servicio y precio del servicio
class Servicio:
    def __init__(self, nombreServ, precioServ):
        self.nombreServ = nombreServ
        self.precioServ = precioServ

#clase para almacenar datos del cliente
class Cliente:
    def __init__(self, cedula, nombre, estrato, servicio: Servicio): #al valor servicio le asignamos la clase Servicio para obtener los datos de Servicio
        self.cedula = cedula
        self.nombre = nombre
        self.estrato = estrato
        self.servicio = servicio

#tipos de servicios
class SimuladorSPA:
    #metodo inicial, a servicios definido como un numero se le asigna la clase Servicio la cual segun su orden guarda nombre y precio del servicio
    def __init__(self):
        self.servicios = {
            1: Servicio("Corte y cepillado", 60000),
            2: Servicio("Corte, cepillado y uñas", 90000 ),
            3: Servicio("Uñas en acrílico y cejas", 100000 ),
            4: Servicio("Uñas en acrílico, maquillaje y cejas", 140000)
        } 
    
    #metodo calcular descuento, definimos estrato y llamamos el precio del servicio
    def calcu_desc(self, estrato, precioServ):
        #condicional. estrato sera un dato pedido por consola donde en el array esta definido con su respectivo descuento y se almacenara en el metodo
        if estrato in [1, 2]:
            return precioServ * 0.15
        elif estrato in [3, 4]:
            return precioServ * 0.10
        else:
            return precioServ * 0.05
    
    #metodo calcular pago. a cliente se le asigna la clase Cliente para traer informacion
    def calcu_pago(self, cliente: Cliente):
        #definimos descuento, de la clase Cliente traemos el estrato y de la clase Cliente llamamos la clase Servicio para obtener el precio
        descuento = self.calcu_desc(cliente.estrato, cliente.servicio.precioServ)
        #definimos el total, de la clase Cliente traemos el precio del servicio y se lo restamos al descuento para el total
        total = cliente.servicio.precioServ - descuento
        return descuento, total
    
#"interfaz por consola"
def main():
    print("Estudiante: Juandiego Pulido Galeano \n")
    print("Aplicacion: Simulador SPA ROBLES")
    print("Curso: Estructura de datos \n")

    #la variable L es para dar una cierta cantidad de intentos a la clave
    L=1
    #un ciclo para pedir la clave e incrementar el contador de intentos
    while(L<=3):
        #seguridad. pedimos por consola un dato asignandolo a la variable clave
        clave = input("Ingrese la contraseña de acceso: ")
        if clave != "123":
            print ("contraseña incorrecta")
            L = L+1
            os.system('cls')
        else:
            break
    #condicionamos al while para que si no sobrepasa el limite de intentos entoces de paso al sistema
    if L!=4 :
        print("Bienvenido al sistema")
        
        #Inicializamos la clase para dar inicio al proceso
        spa = SimuladorSPA()

        #Se solicitan los datos
        cedula = input("Ingrese su cedula: ")
        nombre = input("Ingrese su nombre: ")
        estrato = int(input("Ingrese su estrato: "))

        print("Seleccione el servicio: ")
        #crea un ciclo en donde key representa los numeros del servicio para traer los items de esa ...
        for key, servicio in spa.servicios.items():
            #muestra el servicio con el nombre y el precio del servicio
            print(f"{key}. {servicio.nombreServ} - ${servicio.precioServ:,}")

        #almacena en la variable opcion la opcion del servicio convirtiendola de un tipo string a un entero
        opcion = int(input("ingrese la opcion de servicio: "))
        #almancena en la variable servicio el llamado de la opcion de servicios
        servicio = spa.servicios.get(opcion)

        #si la opcion del servicio no existe muestra un servicio incorrecto
        if not servicio:
            print("servicio incorrecto")
            return

        #creamos el cliente para sus datos y calcular el precio final
        cliente = Cliente(cedula, nombre, estrato, servicio)
        descuento, total= spa.calcu_pago(cliente)

        #muestra de resultados
        print("\n========= RESULTADO =========")
        print(f"Identificación: {cliente.cedula}")
        print(f"Nombre: {cliente.nombre}")
        print(f"Estrato: {cliente.estrato}")
        print(f"Servicio: {cliente.servicio.nombreServ}")
        print(f"Valor del servicio: ${cliente.servicio.precioServ:,}")
        print(f"Descuento aplicado: ${int(descuento):,}")
        print(f"Valor a pagar: ${int(total):,}")
        
    else: 
        print("no ingreso al sistema")

if __name__ == "__main__":
    main()

    

        
