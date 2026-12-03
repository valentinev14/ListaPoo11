import streamlit as st
import time
from service import Service

class PerfilClienteUI:
    @staticmethod
    def main():
        st.header("Meus Dados")
        op = Service.cliente_listar_id(st.session_state["usuario_id"])
        k = op.get_id()
        nome = st.text_input("Informe o novo nome", op.get_nome(), key=f"perfil_nome_{k}")
        email = st.text_input("Informe o novo e-mail", op.get_email(), key=f"perfil_email_{k}")
        fone = st.text_input("Informe o novo fone", op.get_fone(), key=f"perfil_fone_{k}")
        senha = st.text_input("Informe a nova senha", op.get_senha(), type="password",
                              key=f"perfil_senha_{k}")
        if st.button("Atualizar"):
            try:
                Service.cliente_atualizar(k, nome, email, fone, senha)
                st.session_state["usuario_nome"] = nome
                st.success("Dados atualizados com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
