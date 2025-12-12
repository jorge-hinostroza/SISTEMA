
from capaDatos.dPersona import DPersona

class LPersona:
    def __init__(self):
        self.__dPersona = DPersona()

    def mostrarPersona(self):
        return self.__dPersona.mostrarPersona()
    
    def insertarPersona(self, persona: dict):
        self.__dPersona.insertarPersona(persona)

    def actualizarPersona(self, id:int, persona: dict):
        self.__dPersona.actualizarPersona(id, persona)

    def eliminarPersona(self, id_cliente:int):
        print(id_cliente)
        self.__dPersona.eliminarPersona(id_cliente)
