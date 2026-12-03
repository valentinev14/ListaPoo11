import streamlit as st
from service import Service
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterclienteui import ManterClienteUI
from templates.manterprodutoui import ManterProdutoUI
from templates.reajustarprodutoui import ReajustarProdutoUI
from templates.listarvendasui import ListarVendasUI
from templates.listarprodutosui import ListarProdutosUI
from templates.inserirprodutocarrinhoui import InserirProdutoCarrinhoUI
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI
from templates.comprarcarrinhoui import ComprarCarrinhoUI
from templates.minhascomprasui import MinhasComprasUI

class IndexUI:
    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"],
                                  key="menu_visitante")
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", [
            "Listar Produtos",
            "Inserir no Carrinho",
            "Visualizar Carrinho",
            "Comprar Carrinho",
            "Minhas Compras",
            "Meus Dados"
        ], key="menu_cliente")
        if op == "Listar Produtos": ListarProdutosUI.main()
        if op == "Inserir no Carrinho": InserirProdutoCarrinhoUI.main()
        if op == "Visualizar Carrinho": VisualizarCarrinhoUI.main()
        if op == "Comprar Carrinho": ComprarCarrinhoUI.main()
        if op == "Minhas Compras": MinhasComprasUI.main()
        if op == "Meus Dados": PerfilClienteUI.main()

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Cadastro de Clientes",
            "Cadastro de Categorias",
            "Cadastro de Produtos",
            "Reajuste de Preços",
            "Listar Vendas"
        ], key="menu_admin")
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        if op == "Cadastro de Produtos": ManterProdutoUI.main()
        if op == "Reajuste de Preços": ReajustarProdutoUI.main()
        if op == "Listar Vendas": ListarVendasUI.main()

    @staticmethod
    def limpar_sessao():
        st.session_state.pop("usuario_id", None)
        st.session_state.pop("usuario_nome", None)

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            IndexUI.limpar_sessao()
            st.rerun()

    @staticmethod
    def sidebar():
        if "usuario_id" not in st.session_state or "usuario_nome" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            cliente = Service.cliente_listar_id(st.session_state["usuario_id"])
            if cliente is None:
                # o usuário logado foi excluído do cadastro: volta a ser visitante
                IndexUI.limpar_sessao()
                st.rerun()
            admin = cliente.get_email() == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if admin: IndexUI.menu_admin()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        # garante que o usuário admin existe
        Service.cliente_criar_admin()
        # monta o sidebar conforme o usuário logado
        IndexUI.sidebar()

IndexUI.main()
