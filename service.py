from datetime import datetime
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.venda import Venda
from models.vendadao import VendaDAO
from models.vendaitem import VendaItem
from models.vendaitemdao import VendaItemDAO

class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        c = Cliente(0, nome, email, fone, senha)
        Service._validar_email_unico(email, 0)
        ClienteDAO().inserir(c)
    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        c = Cliente(id, nome, email, fone, senha)
        atual = ClienteDAO().listar_id(id)
        if atual is None:
            raise ValueError("Cliente não encontrado")
        # o sistema identifica o admin pelo e-mail: ele não pode ser trocado
        if atual.get_email() == "admin" and email != "admin":
            raise ValueError("O e-mail do usuário admin não pode ser alterado")
        Service._validar_email_unico(email, id)
        ClienteDAO().atualizar(c)
    @staticmethod
    def cliente_excluir(id):
        c = ClienteDAO().listar_id(id)
        if c is None:
            raise ValueError("Cliente não encontrado")
        if c.get_email() == "admin":
            raise ValueError("O usuário admin não pode ser excluído")
        # o carrinho aberto também é uma Venda, então este teste cobre carrinho e compras
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id:
                raise ValueError("Cliente possui carrinho ou compras cadastradas")
        ClienteDAO().excluir(id)
    @staticmethod
    def _validar_email_unico(email, id_ignorar):
        for c in ClienteDAO().listar():
            if c.get_email().strip().lower() == email.strip().lower() and c.get_id() != id_ignorar:
                raise ValueError("E-mail já cadastrado")
    @staticmethod
    def cliente_criar_admin():
        for c in ClienteDAO().listar():
            if c.get_email() == "admin": return
        Service.cliente_inserir("admin", "admin", "fone", "1234")
    @staticmethod
    def cliente_autenticar(email, senha):
        for c in ClienteDAO().listar():
            if c.get_email() == email and c.get_senha() == senha:
                return {"id": c.get_id(), "nome": c.get_nome()}
        return None


    @staticmethod
    def categoria_inserir(descricao):
        c = Categoria(0, descricao)
        Service._validar_categoria_unica(descricao, 0)
        CategoriaDAO().inserir(c)
    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()
    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)
    @staticmethod
    def categoria_atualizar(id, descricao):
        c = Categoria(id, descricao)
        Service._validar_categoria_unica(descricao, id)
        CategoriaDAO().atualizar(c)
    @staticmethod
    def categoria_excluir(id):
        for p in ProdutoDAO().listar():
            if p.get_id_categoria() == id:
                raise ValueError("Categoria possui produtos cadastrados")
        CategoriaDAO().excluir(id)
    @staticmethod
    def _validar_categoria_unica(descricao, id_ignorar):
        for c in CategoriaDAO().listar():
            if c.get_descricao().strip().lower() == descricao.strip().lower() and c.get_id() != id_ignorar:
                raise ValueError("Já existe uma categoria com essa descrição")


    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria):
        p = Produto(0, descricao, preco, estoque, id_categoria)
        Service._validar_produto(descricao, id_categoria, 0)
        ProdutoDAO().inserir(p)
    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()
    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)
    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria):
        p = Produto(id, descricao, preco, estoque, id_categoria)
        Service._validar_produto(descricao, id_categoria, id)
        ProdutoDAO().atualizar(p)
    @staticmethod
    def produto_excluir(id):
        # itens de venda cobrem tanto produtos em carrinho quanto produtos já vendidos
        for item in VendaItemDAO().listar():
            if item.get_id_produto() == id:
                raise ValueError("Produto está em um carrinho ou já foi vendido")
        ProdutoDAO().excluir(id)
    @staticmethod
    def _validar_produto(descricao, id_categoria, id_ignorar):
        for p in ProdutoDAO().listar():
            if p.get_descricao().strip().lower() == descricao.strip().lower() and p.get_id() != id_ignorar:
                raise ValueError("Já existe um produto com essa descrição")
        if CategoriaDAO().listar_id(id_categoria) is None:
            raise ValueError("Categoria não encontrada")
    @staticmethod
    def produto_reajustar(percentual):
        if percentual == 0:
            raise ValueError("O percentual de reajuste deve ser diferente de zero")
        if percentual <= -100:
            raise ValueError("O desconto deve ser menor que 100%")
        for p in ProdutoDAO().listar():
            p.set_preco(round(p.get_preco() * (1 + percentual / 100), 2))
            ProdutoDAO().atualizar(p)

    @staticmethod
    def venda_inserir(id_cliente):
        if ClienteDAO().listar_id(id_cliente) is None:
            raise ValueError("Cliente não encontrado")
        v = Venda(0)
        v.set_id_cliente(id_cliente)
        VendaDAO().inserir(v)
        return v

    @staticmethod
    def venda_listar():
        return VendaDAO().listar()

    @staticmethod
    def venda_listar_id(id):
        return VendaDAO().listar_id(id)

    @staticmethod
    def venda_atualizar(id, data, carrinho, total, id_cliente):
        if ClienteDAO().listar_id(id_cliente) is None:
            raise ValueError("Cliente não encontrado")
        v = Venda(id)
        v.set_data(data)
        v.set_carrinho(carrinho)
        v.set_total(total)
        v.set_id_cliente(id_cliente)
        VendaDAO().atualizar(v)

    @staticmethod
    def venda_excluir(id):
        for item in VendaItemDAO().listar():
            if item.get_id_venda() == id:
                VendaItemDAO().excluir(item.get_id())
        VendaDAO().excluir(id)

    @staticmethod
    def venda_recalcular_total(id_venda):
        venda = VendaDAO().listar_id(id_venda)
        if venda is not None:
            total = 0.0
            for item in VendaItemDAO().listar():
                if item.get_id_venda() == id_venda:
                    total += item.get_qtd() * item.get_preco()
            venda.set_total(round(total, 2))
            VendaDAO().atualizar(venda)

    @staticmethod
    def vendaitem_inserir(qtd, id_venda, id_produto):
        if VendaDAO().listar_id(id_venda) is None:
            raise ValueError("Venda não encontrada")
        produto = ProdutoDAO().listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado")
        vi = VendaItem(0, qtd, produto.get_preco())
        vi.set_id_venda(id_venda)
        vi.set_id_produto(id_produto)
        VendaItemDAO().inserir(vi)
        Service.venda_recalcular_total(id_venda)

    @staticmethod
    def vendaitem_listar():
        return VendaItemDAO().listar()

    @staticmethod
    def vendaitem_listar_id(id):
        return VendaItemDAO().listar_id(id)

    @staticmethod
    def vendaitem_atualizar(id, qtd, id_venda, id_produto):
        item_atual = VendaItemDAO().listar_id(id)
        if item_atual is None:
            raise ValueError("Item de venda não encontrado")
        if VendaDAO().listar_id(id_venda) is None:
            raise ValueError("Venda não encontrada")
        produto = ProdutoDAO().listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado")
        id_venda_anterior = item_atual.get_id_venda()
        vi = VendaItem(id, qtd, produto.get_preco())
        vi.set_id_venda(id_venda)
        vi.set_id_produto(id_produto)
        VendaItemDAO().atualizar(vi)
        Service.venda_recalcular_total(id_venda_anterior)
        if id_venda != id_venda_anterior:
            Service.venda_recalcular_total(id_venda)

    @staticmethod
    def vendaitem_excluir(id):
        item = VendaItemDAO().listar_id(id)
        if item is not None:
            id_venda = item.get_id_venda()
            VendaItemDAO().excluir(id)
            Service.venda_recalcular_total(id_venda)

    @staticmethod
    def vendaitem_listar_venda(id_venda):
        return [i for i in VendaItemDAO().listar() if i.get_id_venda() == id_venda]

    # ---------- Carrinho e compras (Lista 10) ----------
    # O carrinho de um cliente é a sua venda com carrinho = True.
    # Ao comprar, a venda passa a carrinho = False e ganha a data da compra.

    @staticmethod
    def carrinho_obter(id_cliente):
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and v.get_carrinho():
                return v
        return None

    @staticmethod
    def carrinho_itens(id_cliente):
        carrinho = Service.carrinho_obter(id_cliente)
        if carrinho is None: return []
        return Service.vendaitem_listar_venda(carrinho.get_id())

    @staticmethod
    def carrinho_inserir(id_cliente, id_produto, qtd):
        if ClienteDAO().listar_id(id_cliente) is None:
            raise ValueError("Cliente não encontrado")
        produto = ProdutoDAO().listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado")
        if qtd <= 0:
            raise ValueError("Quantidade deve ser maior que zero")
        carrinho = Service.carrinho_obter(id_cliente)
        item = None
        if carrinho is not None:
            for i in Service.vendaitem_listar_venda(carrinho.get_id()):
                if i.get_id_produto() == id_produto:
                    item = i
                    break
        qtd_total = qtd + (item.get_qtd() if item is not None else 0)
        if qtd_total > produto.get_estoque():
            raise ValueError(f"Estoque insuficiente. Disponível: {produto.get_estoque()}")
        if carrinho is None:
            carrinho = Service.venda_inserir(id_cliente)
        if item is None:
            Service.vendaitem_inserir(qtd, carrinho.get_id(), id_produto)
        else:
            Service.vendaitem_atualizar(item.get_id(), qtd_total, carrinho.get_id(), id_produto)

    @staticmethod
    def carrinho_comprar(id_cliente):
        carrinho = Service.carrinho_obter(id_cliente)
        if carrinho is None:
            raise ValueError("Carrinho vazio")
        itens = Service.vendaitem_listar_venda(carrinho.get_id())
        if len(itens) == 0:
            raise ValueError("Carrinho vazio")
        # valida todos os itens antes de alterar qualquer estoque
        for item in itens:
            produto = ProdutoDAO().listar_id(item.get_id_produto())
            if produto is None:
                raise ValueError("Um dos produtos do carrinho não existe mais")
            if item.get_qtd() > produto.get_estoque():
                raise ValueError(f"Estoque insuficiente para {produto.get_descricao()}. "
                                 f"Disponível: {produto.get_estoque()}")
        for item in itens:
            produto = ProdutoDAO().listar_id(item.get_id_produto())
            produto.set_estoque(produto.get_estoque() - item.get_qtd())
            ProdutoDAO().atualizar(produto)
        Service.venda_recalcular_total(carrinho.get_id())
        venda = VendaDAO().listar_id(carrinho.get_id())
        Service.venda_atualizar(venda.get_id(), datetime.now(), False,
                                venda.get_total(), venda.get_id_cliente())

    @staticmethod
    def venda_listar_compras(id_cliente):
        return [v for v in VendaDAO().listar()
                if v.get_id_cliente() == id_cliente and not v.get_carrinho()]

    @staticmethod
    def venda_listar_confirmadas():
        return [v for v in VendaDAO().listar() if not v.get_carrinho()]
