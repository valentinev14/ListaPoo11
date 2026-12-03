import streamlit as st
import time
from service import Service
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI

class ComprarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Comprar Carrinho")
        id_cliente = st.session_state["usuario_id"]
        if VisualizarCarrinhoUI.mostrar(id_cliente):
            if st.button("Confirmar compra"):
                try:
                    Service.carrinho_comprar(id_cliente)
                    st.success("Compra realizada com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
