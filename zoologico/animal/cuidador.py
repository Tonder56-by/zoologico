class Cuidador:
    """Representa a un cuidador del zoológico."""

    def __init__(self, nombre: str, identificacion: str, especialidad: str):
        self.nombre = nombre
        self.identificacion = identificacion
        self.especialidad = especialidad

    def alimentar_animal(self, animal) -> None:
        print(f"🧑‍🌾 {self.nombre} alimenta a {animal.nombre}.")
        print(f"   Tipo de alimentación: {animal.tipo_alimentacion()}")

    def revisar_salud(self, animal, nuevo_estado: str) -> None:
        print(f"🩺 {self.nombre} revisa a {animal.nombre}...")
        animal.actualizar_salud(nuevo_estado)

    def mostrar_info(self) -> None:
        print(f"Cuidador: {self.nombre} | ID: {self.identificacion} | Especialidad: {self.especialidad}")