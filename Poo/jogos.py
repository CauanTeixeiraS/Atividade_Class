class Jogos:
    def __init__(self, nome, desenvolvedor, etiqueta, preco, ano): 
        #=========================================================================================#
        self._nome = self._validar_string(nome,"nome")
        self._desenvolvedor = self._validar_string(desenvolvedor,"desenvolvedor")
        self._etiqueta = self._validar_string(etiqueta,"etiqueta")
        self._preco = self._validar_int(preco,"preco")
        self._ano = self._validar_int(ano,"ano")

#=========================================================================================#
# Validação
    @staticmethod
    def _validar_string(valor,atributo):
        if not isinstance(valor,str) or not valor.strip():
            raise ValueError (f"O atributo {atributo} deve ser um texto não vazio")
        return valor.strip().lower()
            
    @staticmethod
    def _validar_int(valor,atributo):
        if type(valor) is not int or valor <=0:
            raise ValueError (f"O atributo {atributo} deve ser um numero inteiro positivo")
        return valor
    #=========================================================================================#
    # Propriedades de leitura (@property)
    @property
    def nome(self):
        return self._nome

    @property
    def desenvolvedor(self):
        return self._desenvolvedor

    @property
    def etiqueta(self):
        return self._etiqueta

    @property
    def preco(self):
        return self._preco
    
    @property
    def ano(self):
        return self._ano
#=========================================================================================#
 # Métodos de exibição de atributos   
    def mostrar_nome(self):
        print(f"nome do jogo: {self._nome}.")    
        
    def mostrar_desenvolvedor(self):
        print(f"desenvolvedor do jogo: {self._desenvolvedor}.")
        
    def mostrar_etiqueta(self):
        print(f"Tags do jogo: {self._etiqueta}.")
    
    def mostrar_preco(self):
        print(f"Preço do jogo: {self._preco:.2f}")
    
    def mostrar_ano(self):
        print(f"Ano de lançamento: {self._ano}.")
        
    # Método para mostrar todas as informações
    def mostrar_detalhe(self):
        self.mostrar_nome()
        self.mostrar_desenvolvedor()
        self.mostrar_etiqueta()
        self.mostrar_preco()
        self.mostrar_ano()

#=========================================================================================#     
# Métodos de Alterações
    def alterar_nome(self, novo_nome):
        self._titulo = self._validar_string(novo_nome, "nome")
        print(f"nome atualizado para: {self._titulo}")

    def alterar_desenvolvedor(self, novo_desenvolvedor):
        self._desenvolvedor = self._validar_string(novo_desenvolvedor, "desenvolvedor")
        print(f"desenvolvedor(a) atualizado(a) para: {self._desenvolvedor}")  

    def alterar_etiqueta(self, novo_etiqueta):
        self._etiqueta = self._validar_string(novo_etiqueta, "etiqueta")
        print(f"Tags atualizado para: {self._etiqueta}")  

    def alterar_preco(self, nova_preco):
        self._preco = self._validar_int(nova_preco, "preco")
        print(f"Preço atualizado para: R${self._preco:.2f}")  

    def alterar_ano(self, novo_ano):
        self._ano = self._validar_ano(novo_ano, "ano")
        print(f"Ano de lançamento atualizado para: {self._ano}") 
#=========================================================================================#       