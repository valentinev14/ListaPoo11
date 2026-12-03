class Cliente:
    def __init__(self, id, nome, email, fone, senha):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email} - {self.__fone}"
    def set_id(self, id):
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id
    def set_nome(self, nome):
        if nome.strip() == "": raise ValueError("Nome deve ser informado")
        self.__nome = nome
    def set_email(self, email):
        if email.strip() == "": raise ValueError("E-mail deve ser informado")
        self.__email = email
    def set_fone(self, fone):
        if fone.strip() == "": raise ValueError("Fone deve ser informado")
        self.__fone = fone
    def set_senha(self, senha):
        if senha.strip() == "": raise ValueError("Senha deve ser informada")
        self.__senha = senha
    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_fone(self): return self.__fone
    def get_senha(self): return self.__senha
    def to_json(self):
        dic = {}
        dic["id"] = self.__id
        dic["nome"] = self.__nome
        dic["email"] = self.__email
        dic["fone"] = self.__fone
        dic["senha"] = self.__senha
        return dic
    @staticmethod
    def from_json(dic):
        # clientes gravados antes da Lista 10 não têm senha: recebem "1234" por padrão
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], dic.get("senha", "1234"))
