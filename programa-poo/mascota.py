class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre=nombre
        self.especie=especie
        self.edad=edad

    def  mostrar_informacion(self):
      print("nombre:", self.nombre)
      print("Especie:", self.especie)
      print("Edad:", self.edad)

    def hacer_sonido(self):
       if self.especie.lower()== "perro":
          print(self.nombre, "dice gua gua")
                  
       elif self.especie.lower()== "gato":
          print (self.nombre,"dice miua miau")

        
      
