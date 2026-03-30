from .animal import Animal

class Mamifero(Animal):
    """Representa un mamífero del zoológico."""

    def __init__(self, nombre, especie, edad, peso,
                 color_pelaje: str, es_domestico: bool):

        # llamar al constructor del padre
        super().__init__(nombre, especie, edad, peso)

        # atributos propios
        self._color_pelaje = color_pelaje
        self._es_domestico = es_domestico

    def hacer_sonido(self) -> str:
        sonidos = {
            "león": "Rugido fuerte 🦁",
            "tigre": "Gruñido felino 🐯",
            "elefante": "Barrito 🐘",
            "perro": "Ladrido 🐶",
            "gato": "Maullido 🐱",
            "mono": "Chillido 🐵"
        }
        return sonidos.get(self.especie.lower(), f"{self.especie} emite un sonido de mamífero")

    def tipo_alimentacion(self) -> str:
        especie = self.especie.lower()

        carnivoros = ["león", "tigre", "lobo"]
        herbivoros = ["elefante", "jirafa", "cebra", "conejo", "vaca"]
        omnivoros = ["oso", "mono", "cerdo", "perro"]

        if especie in carnivoros:
            return "Carnívoro 🍖"
        elif especie in herbivoros:
            return "Herbívoro 🌿"
        else:
            return "Omnívoro 🍽️"

    def amamantar(self) -> None:
        if self._es_domestico:
            print(f"{self.nombre} está amamantando a sus crías.")
        else:
            print(f"{self.nombre} está amamantando a sus crías en estado salvaje.")
            