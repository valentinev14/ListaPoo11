import streamlit as st
from service import Service
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI

class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        compras = sorted(Service.venda_listar_compras(st.session_state["usuario_id"]),
                         key=lambda v: v.get_data(), reverse=True)
        if len(compras) == 0: st.write("Nenhuma compra realizada")
        else:
            for v in compras:
                titulo = (f"Pedido {v.get_id()} - {v.get_data().strftime('%d/%m/%Y %H:%M')}"
                          f" - R$ {v.get_total():.2f}")
                with st.expander(titulo):
                    itens = Service.vendaitem_listar_venda(v.get_id())
                    df = VisualizarCarrinhoUI.itens_para_tabela(itens)
                    st.dataframe(df, hide_index=True, column_config={
                        "preco": st.column_config.NumberColumn("preco", format="R$ %.2f"),
                        "subtotal": st.column_config.NumberColumn("subtotal", format="R$ %.2f")})
