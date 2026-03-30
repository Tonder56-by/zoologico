from .animal import Animal

class Ave(Animal):
    """Representa un ave del zoológico."""

    def __init__(self, nombre, especie, edad, peso,
                 envergadura: float, puede_volar: bool):

        super().__init__(nombre, especie, edad, peso)
        self._envergadura = envergadura
        self._puede_volar = puede_volar

    def hacer_sonido(self) -> str:
        sonidos = {
            "tucán": "Canto tropical 🐦",
            "águila": "Grito agudo 🦅",
            "loro": "Habla y chilla 🦜",
            "pingüino": "Graznido corto 🐧"
        }
        return sonidos.get(self.especie.lower(), f"{self.especie} emite un sonido de ave")

    def tipo_alimentacion(self) -> str:
        especie = self.especie.lower()

        carnivoras = ["águila", "búho", "halcón", "pingüino"]
        herbivoras = ["paloma", "perico"]
        omnivoras = ["tucán", "loro", "gallina"]

        if especie in carnivoras:
            return "Carnívoro 🍖"
        elif especie in herbivoras:
            return "Herbívoro 🌿"
        else:
            return "Omnívoro 🍽️"

    def volar(self) -> None:
        if self._puede_volar:
            print(f"{self.nombre} está volando con una envergadura de {self._envergadura} m.")
        else:
            print(f"{self.nombre} no puede volar.")
            