#!/usr/bin/python3
# Esta línea indica que el script debe ejecutarse con Python 3 (shebang).

# Definimos una clase llamada Hardware que será la base para otros componentes.
class Hardware:
    # El método __init__ es el constructor que se llama al crear un objeto.
    # Recibe el nombre y un puntaje para medir el rendimiento.
    def __init__(self, nombre, puntos):
        self.nombre = nombre          # Guardamos el nombre del hardware.
        self.puntos = puntos          # Guardamos los puntos de rendimiento.

    # Método para clasificar el hardware según sus puntos.
    def clasificar(self):
        if self.puntos < 2000:
            return "Baja :("            # Si los puntos son menores a 2000, es baja gama.
        elif 3000 <= self.puntos < 9000:
            return "Media :|"           # Entre 3000 y 8999 puntos es gama media.
        else:
            return "Alta :)"            # 9000 o más puntos es alta gama.

    # Método especial que define cómo mostrar el objeto como texto.
    def __str__(self):
        # Devuelve una cadena con nombre, puntaje y clasificación.
        return f"{self.nombre} - [Puntaje: {self.puntos}] - [Gama: {self.clasificar()}]"


# Clase CPU que hereda de Hardware, agregando núcleos y frecuencia.
class CPU(Hardware):
    # Constructor que añade nuevos atributos, pero reutiliza nombre y puntos de Hardware.
    def __init__(self, nombre, puntos, nucleos, frecuencia):
        super().__init__(nombre, puntos)  # Llamamos al constructor de la clase base.
        self.nucleos = nucleos             # Guardamos la cantidad de núcleos.
        self.frecuencia = frecuencia       # Guardamos la frecuencia en GHz.

    # Método para mostrar detalles específicos del CPU.
    def detalles(self):
        # Usa __str__ del Hardware y añade núcleos y frecuencia.
        return f"{self} | [Núcleos: {self.nucleos}] | [Frecuencia: {self.frecuencia} GHz]"


# Clase GPU que hereda de Hardware, agregando la VRAM.
class GPU(Hardware):
    # Constructor que añade la VRAM, reutilizando nombre y puntos.
    def __init__(self, nombre, puntos, vram):
        super().__init__(nombre, puntos)  # Llamamos al constructor de Hardware.
        self.vram = vram                  # Guardamos la cantidad de VRAM en GB.

    # Método para mostrar detalles específicos de la GPU.
    def detalles(self):
        # Usa __str__ y añade la información de VRAM.
        return f"{self} | VRAM: {self.vram} GB"


# Creamos ejemplos de CPUs con nombre, puntos, núcleos y frecuencia.
cpu1 = CPU("Intel i9-8900K", 1300, 4, 3.2)
cpu2 = CPU("AMD Ryzen 9950X", 5000, 6, 4.4)

# Creamos ejemplos de GPUs con nombre, puntos y VRAM.
gpu1 = GPU("GTX 1050 Ti", 500, 4)
gpu2 = GPU("RTX 5090 Ti", 90000, 26)

# Lista que contiene todos los componentes creados.
hardware = [cpu1, cpu2, gpu1, gpu2]

# Recorremos la lista y mostramos los detalles de cada componente.
for componente in hardware:
    print(componente.detalles())
