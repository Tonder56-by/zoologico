from animal.mamifero import Mamifero
from animal.ave import Ave
from animal.reptil import Reptil
from animal.cuidador import Cuidador
from animal.zoologico import Zoologico

def main():
    print("=" * 55)
    print("   🦁 SISTEMA DE GESTIÓN DE ZOOLÓGICO")
    print("=" * 55)

    # TODO 1: Crear el zoológico
    zoo = Zoologico("Zoológico Municipal")

    # TODO 2: Crear al menos 3 animales (uno de cada tipo)
    leon  = Mamifero("Simba", "León", 5, 190.5, "dorado", False)
    tucan = Ave("Pico", "Tucán", 3, 6.2, 1.2, True)
    boa   = Reptil("Kaa", "Boa", 4, 35.0, "escamosa", False)

    # TODO 3: Crear 2 cuidadores
    cuidador1 = Cuidador("Carlos", "C001", "Mamíferos")
    cuidador2 = Cuidador("Ana", "C002", "Aves y Reptiles")

    # TODO 4: Agregar todo al zoológico
    zoo.agregar_animal(leon)
    zoo.agregar_animal(tucan)
    zoo.agregar_animal(boa)

    zoo.agregar_cuidador(cuidador1)
    zoo.agregar_cuidador(cuidador2)

    # TODO 5: Demostrar encapsulamiento
    print(f"\nSalud de {leon.nombre}: {leon.get_estado_salud()}")

    cuidador1.revisar_salud(leon, "en tratamiento")

    leon.actualizar_salud("zombie")   # debe mostrar error

    # Caso pedido: intentar instanciar Animal directamente
    try:
        from animal.animal import Animal
        a = Animal("X", "Genérico", 1, 10)
    except TypeError as e:
        print("\n✅ No se puede instanciar Animal directamente:")
        print(e)

    # TODO 6: Demostrar polimorfismo
    print("\n🎭 Polimorfismo — todos los animales hacen su sonido:")
    for animal in [leon, tucan, boa]:
        print(f"  {animal.nombre}: {animal.hacer_sonido()}")

    # Métodos propios
    print("\n🔍 Comportamientos específicos:")
    leon.amamantar()
    tucan.volar()
    boa.mudar_piel()

    # TODO 7: Hacer el tour
    print("\n🚶 Tour virtual:")
    zoo.hacer_tour()

    # TODO 8: Reporte general
    print("\n📋 Reporte general:")
    zoo.reporte_general()

if __name__ == "__main__":
    main()