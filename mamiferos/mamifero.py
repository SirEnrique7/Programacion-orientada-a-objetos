from seres_vivos.ser_vivo import SerVivo
# Clase Mamífero que hereda de SerVivo
# con esto que hice puedo usar los métodos de la clase SerVivo en la clase Mamífero
class Mamifero(SerVivo):
    def __init__(self, nombre, edad, especie, habitad, tipo_pelo, gestacion_meses):
        super().__init__(nombre, edad, especie, habitad)
        # con el super() llamo al constructor de la clase padre (SerVivo) para inicializar los atributos heredados
        self.tipo_pelo = tipo_pelo
        self.gestacion_meses = gestacion_meses
        self.amamanta = False
    
    def alimentarse(self):
        if self.amamantar:
            print(f"{self.nombre} se está alimentando con leche materna.")
        else:
            print(f"{self.nombre} se está buscando comida.")

    def parir(self):
        if self.vivo:
            print(f"{self.nombre} da a luz a una cría después de {self.gestacion_meses} meses de gestación.")
        else:
            print(f"{self.nombre} no puede parir porque no está vivo.")

    def mostrar_informacion(self):
        info_base = super().mostrar_informacion()  # Llama al método mostrar_informacion de la clase padre
        return print(f"{info_base}\n\Tipo de pelo: {self.tipo_pelo}\n\Meses de gestación: {self.gestacion_meses}")
