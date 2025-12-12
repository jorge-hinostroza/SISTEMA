from conexion import ConexionDB 

class DPersona:
    def __init__(self):
        self.__db = ConexionDB().conexionSupabase()
        self.__tablaPlatos = 'cliente'
    
    def __ejecutarConsulta(self, consulta, tipoConsulta=None):
        try:
            if tipoConsulta == 'SELECT':
                resultado = consulta.execute().data
            else:
                resultado = consulta.execute()
            return resultado
        except Exception as e:
            return print(f'Error: {e}')
        

    def mostrarPersona(self):
        consulta = self.__db.table(self.__tablaPlatos).select('*')
        return self.__ejecutarConsulta(consulta,'SELECT')
    
    def insertarPersona(self, persona:dict):
        consulta = self.__db.table(self.__tablaPlatos).insert(persona)
        return self.__ejecutarConsulta(consulta)


    def actualizarPersona(self, persona: dict, id_cliente: int):
        consulta = self.__db.table(self.__tablaPlatos).update(persona).eq('id_cliente', id_cliente)
        return self.__ejecutarConsulta(consulta)
    
    def eliminarPersona(self, id_cliente: int):
        print(id_cliente)
        consulta = self.__db.table(self.__tablaPlatos).delete().eq('id_cliente', id_cliente)
        return self.__ejecutarConsulta(consulta)