import streamlit as st
import time
from service import Service

class InserirProdutoCarrinhoUI:
    @staticmethod
    def __fmt_produto(p):
        return f"{p.get_id()} - {p.get_descricao()} - R$ {p.get_preco():.2f} ({p.get_estoque()} em estoque)"

    @staticmethod
    def main():
        st.header("Inserir Produto no Carrinho")
        produtos = [p for p in sorted(Service.produto_listar(), key=lambda o: o.get_id())
                    if p.get_estoque() > 0]
        if len(produtos) == 0: st.write("Nenhum produto disponível em estoque")
        else:
            op = st.selectbox("Produto", produtos,
                              format_func=InserirProdutoCarrinhoUI.__fmt_produto)
            qtd = st.number_input("Quantidade", min_value=1, step=1, value=1)
            if st.button("Inserir no carrinho"):
                try:
                    Service.carrinho_inserir(st.session_state["usuario_id"], op.get_id(), int(qtd))
                    st.success("Produto inserido no carrinho")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
