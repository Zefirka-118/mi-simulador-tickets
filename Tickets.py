import random
from colorama import init, Fore, Back, Style

"""Esto es un simulador de tickets usando listas y funciones definidas con def
el progama debe generar tickets aleatorios depende la estacion escogida 
por el usuario"""

#English:
"This is a ticket simulator using lists "
"and functions defined with def. The program should generate random tickets"
" depending on the station chosen by the user."


"""a continuacion, explicare un poco mas a detalle por si
es necesario, y lo que creo importante destacar"""

"""
=== SIMULADOR DE TICKETS DE ESTACIÓN ===

¿QUÉ HACE ESTE PROGRAMA?
1. Tiene 4 estaciones: NYA, GHL, TKO, JFK
2. Cada estación tiene su color de ticket
3. Genera tickets aleatorios entre estaciones
4. Muestra los tickets con colores bonitos
5. Guarda todos los tickets en una lista

¿CÓMO FUNCIONA?
- Usa random.randint() para números aleatorios
- Usa colorama para colores en la terminal
- Usa funciones 'def' para organizar el código
- Usa listas y diccionarios para guardar datos

¿QUÉ PUEDE HACER EL USUARIO?
1. Generar nuevos tickets
2. Ver todos los tickets generados
3. Ver cuántos tickets hay por estación
4. Salir del programa
"""

#English:
"""
=== STATION TICKET SIMULATOR ===

WHAT DOES THIS PROGRAM DO?
1. It has 4 stations: NYA, GHL, TKO, JFK
2. Each station has its own ticket color
3. It generates random tickets between stations
4. It displays the tickets with attractive colors
5. It saves all the tickets in a list

HOW DOES IT WORK?
- It uses `random.randint()` for random numbers
- It uses `colorama` for colors in the terminal
- It uses `def` functions to organize the code
- It uses lists and dictionaries to store data

WHAT CAN THE USER DO?
1. Generate new tickets
2. View all generated tickets
3. See how many tickets there are per station
4. Exit the program
"""

"""Tambien decidi proteger el sistema con Try / except para evitar errores
y asegurarme de que el progama no caiga por errores comunes de
usuario o inclusive mios"""

#English:
"""I also decided to protect the system with Try/except blocks to prevent errors
and ensure that the program doesn't crash due to common user errors or even my own mistakes"""

"""Si alguien llega a ver este codigo diria,
¿parece IA?, y si, en ciertas partes como por ejemplo
la forma del ticket si fue con asistencia IA, ya que yo
no se como generar esos print de cuadros tan bonitos
el resto si me pertenece, no hay cosas tan avanzadas
que delataria una generacion por IA, lo que se ve
como funciones definidas por la key def de phyton y las
listas collection si son de mi dominio,
ademas de que crear menus y opciones usando elif
es parte de mi estilo, se me hace algo mas... ¿rapido?
lo que si cabe aclarar es que cosas como /n son
cosas que debo observar y aprender a usar sin ayuda,
ya que no es como que yo lo sepa todo, ¿verdad?"""

#English:
"""If someone were to see this code, they might say, 
"Does it look like AI?" And yes, in certain parts, like the ticket format, 
it was indeed AI-assisted, since I don't know how to generate those 
pretty boxed printouts. The rest is my own work; there aren't any advanced 
elements that would betray AI generation. What you see, such as 
functions defined by Python's `def` key and the collection lists, 
are within my expertise. Furthermore, creating menus and options using 
`elif` is part of my style; it seems a bit faster to me. What I should 
clarify is that things like `/n` are things I need to observe and learn 
to use independently, since it's not like I know everything, right?"""

"""
COSAS INTERESANTES QUE DESCUBRÍ:
- Aprendí que Style.RESET_ALL en colorama es necesario después de cada color
- Me di cuenta que while True: con break es más limpio que otros métodos
- Descubrí que random.choice() puede repetir, por eso uso while para evitar origen=destino
- Noté que mis tickets siempre tienen más viajes de NYA a GHL (¿será bug o casualidad?)

ERRORES TÍPICOS QUE COMETO:
- Olvido los dos puntos después de def
- Pongo = en lugar de == en comparaciones  
- Confundo append() con extend() en listas
"""

#English:
"""INTERESTING THINGS I DISCOVERED:
- I learned that Style.RESET_ALL in colorama is necessary after each color.
- I realized that while True: with break is cleaner than other methods.
- I discovered that random.choice() can repeat, so I use while to avoid origin=destination.
- I noticed that my tickets always have more trips from NYA to GHL 
(is this a bug or just a coincidence?).

TYPICAL MISTAKES I MAKE:
- I forget the colon after def.
- I use = instead of == in comparisons.
- I confuse append() with extend() in lists."""


try:
    init()


    ESTACION_NYA = "NYA"  
    ESTACION_GHL = "GHL"   
    ESTACION_TKO = "TKO"  
    ESTACION_JFK = "JFK"  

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
        numero_ticket = random.randint(100, 9999)
        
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


    print(Fore.CYAN + "=" * 50)
    print("BIENVENIDO AL SIMULADOR DE TICKETS")
    print("=" * 50)
    print("\nEstaciones disponibles:")
    for estacion in estaciones:
        color = colores_estaciones[estacion]
        print(color + "  • " + estacion + Style.RESET_ALL)
    print(Fore.CYAN + "=" * 50 + Style.RESET_ALL)


    if __name__ == "__main__":
        menu()
except ValueError:
    print("Error: Valor incorrecto proporcionado.")
    print("Error: Incorrect value provided.")
except IndentationError:
    print("Error: Indentación incorrecta en el codigo.")
    print("Error: Incorrect indentation in the code.")
