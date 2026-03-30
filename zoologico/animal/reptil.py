from .animal import Animal

class Reptil(Animal):
    """Representa un reptil del zoológico."""

    def __init__(self, nombre, especie, edad, peso,
                 tipo_piel: str, es_venenoso: bool):

        super().__init__(nombre, especie, edad, peso)
        self._tipo_piel = tipo_piel
        self._es_venenoso = es_venenoso

    def hacer_sonido(self) -> str:
        sonidos = {
            "boa": "Ssssss 🐍",
            "cobra": "Siseo amenazante 🐍",
            "cocodrilo": "Gruñido reptiliano 🐊",
            "iguana": "Sonido suave reptiliano 🦎"
        }
        return sonidos.get(self.especie.lower(), f"{self.especie} emite un sonido de reptil")

    def tipo_alimentacion(self) -> str:
        especie = self.especie.lower()

        carnivoros = ["boa", "cobra", "cocodrilo", "lagarto"]
        herbivoros = ["iguana", "tortuga"]
        
        if especie in carnivoros:
            return "Carnívoro 🍖"
        elif especie in herbivoros:
            return "Herbívoro 🌿"
        else:
            return "Omnívoro 🍽️"

    def mudar_piel(self) -> None:
        print(f"{self.nombre} está mudando su piel de tipo {self._tipo_piel}.")