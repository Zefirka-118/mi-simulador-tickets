import random
from colorama import init, Fore, Back, Style

# Inicializar colorama
init()

# Definir las estaciones con sus colores
ESTACION_NYA = "NYA"  # Morado
ESTACION_GHL = "GHL"  # Verde  
ESTACION_TKO = "TKO"  # Rojo
ESTACION_JFK = "JFK"  # Amarillo

# Lista de estaciones
estaciones = [ESTACION_NYA, ESTACION_GHL, ESTACION_TKO, ESTACION_JFK]

# Diccionario de colores para cada estación
colores_estaciones = {
    ESTACION_NYA: Fore.MAGENTA,
    ESTACION_GHL: Fore.GREEN,
    ESTACION_TKO: Fore.RED,
    ESTACION_JFK: Fore.YELLOW
}

# Lista para almacenar tickets
tickets = []

def generar_ticket():
    """Genera un ticket aleatorio entre dos estaciones"""
    origen = random.choice(estaciones)
    
    # Asegurar que destino sea diferente a origen
    destino = random.choice(estaciones)
    while destino == origen:
        destino = random.choice(estaciones)
    
    # Generar número de ticket
    numero_ticket = random.randint(1000, 9999)
    
    # Crear ticket
    ticket = {
        "numero": numero_ticket,
        "origen": origen,
        "destino": destino,
        "color": colores_estaciones[origen]
    }
    
    return ticket

def mostrar_ticket(ticket):
    """Muestra un ticket con su color correspondiente"""
    color_ticket = ticket["color"]
    
    print("=" * 40)
    print(color_ticket + "╔══════════════════════════════════╗")
    print("║         TICKET DE VIAJE           ║")
    print("╠══════════════════════════════════╣")
    print("║ Número: " + str(ticket["numero"]) + " " * (27 - len(str(ticket["numero"]))) + "║")
    print("║ Origen:  " + ticket["origen"] + " " * 27 + "║")
    print("║ Destino: " + ticket["destino"] + " " * 27 + "║")
    print("╚══════════════════════════════════╝" + Style.RESET_ALL)
    print()

def mostrar_todos_tickets():
    """Muestra todos los tickets generados"""
    if not tickets:
        print(Fore.CYAN + "No hay tickets generados aún.")
        print(Style.RESET_ALL)
        return
    
    print(Fore.CYAN + "\n" + "=" * 40)
    print("LISTA DE TICKETS GENERADOS")
    print("=" * 40 + Style.RESET_ALL)
    
    for ticket in tickets:
        mostrar_ticket(ticket)

def estadisticas_tickets():
    """Muestra estadísticas de los tickets"""
    if not tickets:
        print(Fore.CYAN + "No hay tickets para mostrar estadísticas.")
        print(Style.RESET_ALL)
        return
    
    # Contar tickets por estación de origen
    contador_origen = {}
    for estacion in estaciones:
        contador_origen[estacion] = 0
    
    for ticket in tickets:
        contador_origen[ticket["origen"]] = contador_origen.get(ticket["origen"], 0) + 1
    
    print(Fore.CYAN + "\n" + "=" * 40)
    print("ESTADÍSTICAS")
    print("=" * 40 + Style.RESET_ALL)
    
    print("Total de tickets: " + str(len(tickets)))
    print("\nTickets por estación de origen:")
    
    for estacion in estaciones:
        color = colores_estaciones[estacion]
        cantidad = contador_origen[estacion]
        print(color + "  " + estacion + ": " + str(cantidad) + " tickets" + Style.RESET_ALL)

def menu():
    """Muestra el menú principal"""
    while True:
        print(Fore.CYAN + "\n" + "=" * 40)
        print("SIMULADOR DE TICKETS DE ESTACIÓN")
        print("=" * 40)
        print("1. Generar nuevo ticket")
        print("2. Ver todos los tickets")
        print("3. Ver estadísticas")
        print("4. Salir")
        print("=" * 40 + Style.RESET_ALL)
        
        opcion = input("Seleccione una opción (1-4): ")
        
        if opcion == "1":
            nuevo_ticket = generar_ticket()
            tickets.append(nuevo_ticket)
            print(Fore.GREEN + "\n¡Ticket generado exitosamente!")
            mostrar_ticket(nuevo_ticket)
            
        elif opcion == "2":
            mostrar_todos_tickets()
            
        elif opcion == "3":
            estadisticas_tickets()
            
        elif opcion == "4":
            print(Fore.GREEN + "\n¡Gracias por usar el simulador de tickets!")
            print(Style.RESET_ALL)
            break
            
        else:
            print(Fore.RED + "\nOpción no válida. Intente de nuevo.")
            print(Style.RESET_ALL)

# Mostrar información inicial
print(Fore.CYAN + "=" * 50)
print("BIENVENIDO AL SIMULADOR DE TICKETS")
print("=" * 50)
print("\nEstaciones disponibles:")
for estacion in estaciones:
    color = colores_estaciones[estacion]
    print(color + "  • " + estacion + Style.RESET_ALL)
print(Fore.CYAN + "=" * 50 + Style.RESET_ALL)

# Iniciar el programa
if __name__ == "__main__":
    menu()