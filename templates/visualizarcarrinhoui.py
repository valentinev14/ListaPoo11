import streamlit as st
import pandas as pd
from service import Service

class VisualizarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho")
        VisualizarCarrinhoUI.mostrar(st.session_state["usuario_id"])

    @staticmethod
    def itens_para_tabela(itens):
        # monta as linhas (produto, qtd, preço unitário, subtotal) de uma lista de VendaItem
        list_dic = []
        for item in sorted(itens, key=lambda o: o.get_id()):
            produto = Service.produto_listar_id(item.get_id_produto())
            list_dic.append({
                "produto": produto.get_descricao() if produto is not None else "(produto removido)",
                "qtd": item.get_qtd(),
                "preco": item.get_preco(),
                "subtotal": round(item.get_qtd() * item.get_preco(), 2)
            })
        return pd.DataFrame(list_dic)

    @staticmethod
    def mostrar(id_cliente):
        # exibe o carrinho e devolve True se houver itens
        carrinho = Service.carrinho_obter(id_cliente)
        itens = Service.carrinho_itens(id_cliente)
        if carrinho is None or len(itens) == 0:
            st.write("Carrinho vazio")
            return False
        df = VisualizarCarrinhoUI.itens_para_tabela(itens)
        st.dataframe(df, hide_index=True, column_config={
            "preco": st.column_config.NumberColumn("preco", format="R$ %.2f"),
            "subtotal": st.column_config.NumberColumn("subtotal", format="R$ %.2f")})
        st.write(f"**Total: R$ {carrinho.get_total():.2f}**")
        return True
