import streamlit as st
import pandas as pd
from service import Service
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI

class ListarVendasUI:
    @staticmethod
    def __nome_cliente(id_cliente):
        c = Service.cliente_listar_id(id_cliente)
        return c.get_nome() if c is not None else "(cliente removido)"

    @staticmethod
    def main():
        st.header("Vendas Realizadas")
        vendas = sorted(Service.venda_listar_confirmadas(),
                        key=lambda v: v.get_data(), reverse=True)
        if len(vendas) == 0: st.write("Nenhuma venda realizada")
        else:
            list_dic = []
            for v in vendas:
                list_dic.append({
                    "pedido": v.get_id(),
                    "data": v.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": ListarVendasUI.__nome_cliente(v.get_id_cliente()),
                    "total": v.get_total()
                })
            st.dataframe(pd.DataFrame(list_dic), hide_index=True, column_config={
                "total": st.column_config.NumberColumn("total", format="R$ %.2f")})
            op = st.selectbox("Detalhar venda", vendas,
                              format_func=lambda v: f"Pedido {v.get_id()} - "
                                                    f"{ListarVendasUI.__nome_cliente(v.get_id_cliente())}")
            df = VisualizarCarrinhoUI.itens_para_tabela(Service.vendaitem_listar_venda(op.get_id()))
            st.dataframe(df, hide_index=True, column_config={
                "preco": st.column_config.NumberColumn("preco", format="R$ %.2f"),
                "subtotal": st.column_config.NumberColumn("subtotal", format="R$ %.2f")})
