from abc import ABC, abstractmethod

class Animal(ABC):
    """Clase abstracta base para todos los animales del zoológico."""

    ESTADOS_VALIDOS = ["saludable", "en tratamiento", "crítico", "en observación"]

    def __init__(self, nombre: str, especie: str, edad: int, peso: float):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso
        self.__estado_salud = "saludable"   # atributo privado

    def get_estado_salud(self) -> str:
        return self.__estado_salud

    def actualizar_salud(self, nuevo_estado: str) -> None:
        if nuevo_estado.lower() in self.ESTADOS_VALIDOS:
            self.__estado_salud = nuevo_estado.lower()
            print(f"✅ Estado de salud de {self.nombre} actualizado a: {self.__estado_salud}")
        else:
            print(f"❌ Error: '{nuevo_estado}' no es un estado de salud válido.")

    @abstractmethod
    def hacer_sonido(self) -> str:
        pass

    @abstractmethod
    def tipo_alimentacion(self) -> str:
        pass

    def mostrar_info(self) -> None:
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        print(f"Peso: {self.peso} kg")
        print(f"Estado de salud: {self.get_estado_salud()}")