
import streamlit as st
from capaLogica.lPersona import LPersona

class PPersona:
    def __init__(self):
        self.__lPersona = LPersona()
        self.construirInterfaz()
    
    def construirInterfaz(self):
        st.title('RESERVACIONES')
        with st.form('Formlario de registro'):
            txtCorreo = st.text_input('correo')
            txtxcelular = st.text_input('Numero de telefono',max_chars=9)
            txtDireccion = st.text_input('direccion')
            txtTipoCliente = st.text_input('tipo_cliente')
            txtNombre = st.text_input('nombre')
            
            btnGuardar = st.form_submit_button('Guardar', type = 'primary')


            if btnGuardar:
                reserva = {
                    'correo' : txtCorreo,
                    'Numero de telefono': txtxcelular,
                    'direccion' : txtDireccion,
                    'tipo_cliente' : txtTipoCliente,
                    'nombre' : txtNombre
                }
                self.insertarPersona(reserva)

        with st.form('Formulario de actualización'):
            txtIdActualizar = st.text_input('ID de la persona a actualizar')
            txtCorreoActualizar = st.text_input('Nuevo correo')
            txtxcelularActualizar = st.text_input('Nuevo número de teléfono', max_chars=9)
            txtDireccionActualizar = st.text_input('Nueva dirección')
            txtTipoClienteActualizar = st.text_input('Nuevo tipo de cliente')
            txtNombreActualizar = st.text_input('Nuevo nombre')
            
            btnActualizar = st.form_submit_button('Actualizar', type='primary')
            if btnActualizar:
                if txtIdActualizar:
                    persona = {
                        'correo' : txtCorreoActualizar,
                        'Numero de telefono': txtxcelularActualizar,
                        'direccion' : txtDireccionActualizar,
                        'tipo_cliente' : txtTipoClienteActualizar,
                        'nombre' : txtNombreActualizar
                    }
                    
                    st.write(f'Actualizando persona con ID: {txtIdActualizar}')
                    st.write(f'Datos a actualizar: {persona}')
                    self.actualizarPersona(txtIdActualizar, persona)
                else:
                    st.toast('Por favor ingresa un ID válido', icon='❌', duration='short')

      
        with st.form('Formulario de eliminación'):
            txtIdEliminar = st.text_input('ID de la persona a eliminar')
            btnEliminar = st.form_submit_button('Eliminar', type='primary')
            if btnEliminar:
                if txtIdEliminar:
                    self.eliminarPersona(txtIdEliminar)
                else:
                    st.toast('Por favor ingresa un ID válido', icon='❌', duration='short')

        self.mostrarPersona()

    def mostrarPersona(self):
        listaPlatos = self.__lPersona.mostrarPersona()
        st.dataframe(listaPlatos)

    def insertarPersona(self, persona: dict):
        self.__lPersona.insertarPersona(persona)
        st.toast('Persona registrada', icon='✅', duration='short')

    def actualizarPersona(self, id_persona, persona: dict):
        st.write(f'Intentando actualizar persona con ID: {id_persona}')
        resultado = self.__lPersona.actualizarPersona(id_persona, persona)
        

        st.write(f'Resultado de la actualización: {resultado}')

        if resultado.get("error"):
            st.toast(f'Error: {resultado["error"]}', icon='❌', duration='short')
        else:
            st.toast('Persona actualizada', icon='✅', duration='short')

    def eliminarPersona(self, id_persona):
        self.__lPersona.eliminarPersona(id_persona)
        st.toast('Persona eliminada', icon='✅', duration='short')

