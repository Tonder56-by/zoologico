class Zoologico:
    """Administra animales y cuidadores del zoológico."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self._animales = []
        self._cuidadores = []

    def agregar_animal(self, animal) -> None:
        self._animales.append(animal)
        print(f"✅ Animal agregado: {animal.nombre} ({animal.especie})")

    def agregar_cuidador(self, cuidador) -> None:
        self._cuidadores.append(cuidador)
        print(f"✅ Cuidador agregado: {cuidador.nombre}")

    def hacer_tour(self) -> None:
        print(f"\n🚶 TOUR VIRTUAL DEL {self.nombre.upper()}")
        print("=" * 45)
        for animal in self._animales:
            animal.mostrar_info()

    def reporte_general(self) -> None:
        print(f"Zoológico: {self.nombre}")
        print(f"Total de animales: {len(self._animales)}")
        print(f"Total de cuidadores: {len(self._cuidadores)}")

        print("\nAnimales registrados:")
        for animal in self._animales:
            print(f"- {animal.nombre} ({animal.especie}) | Salud: {animal.get_estado_salud()}")

        print("\nCuidadores registrados:")
        for cuidador in self._cuidadores:
            print(f"- {cuidador.nombre} | Especialidad: {cuidador.especialidad}")