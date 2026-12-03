import streamlit as st
import pandas as pd
from service import Service

class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos Disponíveis")
        produtos = sorted(Service.produto_listar(), key=lambda o: o.get_id())
        if len(produtos) == 0: st.write("Nenhum produto cadastrado")
        else:
            list_dic = []
            for obj in produtos:
                cat = Service.categoria_listar_id(obj.get_id_categoria())
                list_dic.append({
                    "id": obj.get_id(),
                    "descricao": obj.get_descricao(),
                    "preco": obj.get_preco(),
                    "estoque": obj.get_estoque(),
                    "categoria": cat.get_descricao() if cat is not None else "-"
                })
            df = pd.DataFrame(list_dic)
            st.dataframe(df, hide_index=True,
                         column_config={"preco": st.column_config.NumberColumn("preco", format="R$ %.2f")})
