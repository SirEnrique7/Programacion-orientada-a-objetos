from mamiferos.mamifero import Mamifero

class Personas(Mamifero):
    def __init__(self, nombre, edad, idioma, ocupacion, especie='humano', habitad='terrestre', tipo_pelo='piel', gestacion_meses=9):
        # Llamamos al constructor de la clase Mamíferos para inicializar los atributos heredados
        # y tambien pasamos los valores por defecto para los atributos específicos de los mamíferos
        super().__init__(nombre, edad, especie, habitad, tipo_pelo, gestacion_meses)
        self.idioma = idioma
        self.ocupacion = ocupacion

    # comportamientos específicos de las personas
    def alimentarse(self):
        return print(f"{self.nombre} se está alimentando con comida preparada.")
    

    def comunicarse(self):
        return print(f"{self.nombre} se está comunicando en {self.idioma}.")
    
    def trabajar(self):
        return print(f"{self.nombre} está trabajando como {self.ocupacion}.")
    
    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()  # Llama al método mostrar_informacion de la clase padre
        return print(f"{info_base}\n\Idioma: {self.idioma}\n\Ocupación: {self.ocupacion}")