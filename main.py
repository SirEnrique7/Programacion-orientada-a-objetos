from seres_vivos.ser_vivo import SerVivo
from personas.personas import Personas   
from mamiferos.mamifero import Mamifero

def demostrar_poo():
    print("Demostrando Programación Orientada a Objetos (POO)")

    # ser vivo
    print("###SER VIVO###")
    arbol = SerVivo("apamate", 40, "arbol", "terrestre")
    arbol.mostrar_informacion()

    print("\n###PERSONA###")

    # persona
    persona = Personas("Juan", 25, "Español", "Ingeniero")
    persona.mostrar_informacion()

    # mamífero
    print("\n###MAMÍFERO###")
    perro = Mamifero("León", 10, "perro", "domestico", "labrador", 3)
    perro.mostrar_informacion()
if __name__ == "__main__":
    demostrar_poo()
    
    