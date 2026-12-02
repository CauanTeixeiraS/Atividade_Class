import csv
from jogos import Jogos

class Biblioteca:
    def __init__(self):
        self.jogos = []
        self.jogo_atual = None
        self.favoritos = []

    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    def favoritar_jogo(self, jogo):
        if jogo not in self.jogos or jogo in self.favoritos:
            return False

        self.favoritos.append(jogo)
        return True

    def desfavoritar_titulo(self,jogo):
         if jogo not in self.favoritos:
            return False

         self.favoritos.remove(jogo)
         return True

    def verificar_duplicidade(self, jogo):
        if not isinstance(jogo, Jogos):
            raise TypeError("É necessario informar um objeto da classe titulo!")

        for cadastrada in self.jogos:
            if (self._normalizar(cadastrada.nome) == self._normalizar(jogo.nome) and 
                self._normalizar(cadastrada.desenvolvedor) == self._normalizar(jogo.desenvolvedor) and 
                self._normalizar(cadastrada.etiqueta) == self._normalizar(jogo.etiqueta) and 
                cadastrada.preco == jogo.preco and cadastrada.ano == jogo.ano):
                return True
        return False

    def adicionar_jogo(self, jogo):
        # Validação
        if not isinstance(jogo, Jogos):
            raise TypeError("É necessario informar um objeto da classe Jogos")

        if self.verificar_duplicidade(jogo):
            print(f"Cadastro não realizado jogo duplicado!")
            return False
            
        self.jogos.append(jogo)
        print(f"O jogo {jogo.nome} foi adicionado ao catálogo de jogos!")

    def remover_jogo(self, jogo):
        if jogo not in self.jogos:
             return False
        if self.jogo_atual is jogo:
             self.jogo_atual = None
        # remover dos favoritos

        self.jogos.remove(jogo)
        return True

    def listar_jogos(self):
        for jogo in self.jogos:
            print(jogo)

    def filtrar_por_nome(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos
                if termo in self._normalizar(jogo.titulo)]

    def filtrar_por_desenvolvedor(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos
                if termo in self._normalizar(jogo.desenvolvedor)]

    def filtrar_por_etiqueta(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos
                if termo in self._normalizar(jogo.etiqueta)]

    def filtrar_por_ano(self, ano):
         return [jogo for jogo in self.jogos 
                 if jogo.ano == ano]

# ==============================================================================================================
# Exportar
    def exportar_csv(self,caminho):
        with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
            escrever = csv.writer(arquivo)
            cabecalho = ["nome", "desenvolvedor", "etiqueta", "preco", "ano","favorita"]
            escrever.writerow(cabecalho)

            for jogo in self.musicas:
                if jogo in self.favoritos:
                    favorita = 1
                else:
                     favorita = 0


                dados = [
                    jogo.nome,
                    jogo.cantor,
                    jogo.genero,
                    jogo.duracao,
                    jogo.ano,
                    favorita
                ]
                escrever.writerow(dados)

    def importar_csv(self, caminho):
         with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
            ler = csv.DictReader(arquivo)

            for linha in ler:
                nome = linha["nome"]
                cantor = linha["cantor"]
                genero = linha["genero"]
                duracao = int(linha["duracao"])
                ano = int(linha["ano"])
                favorita = int(linha.get("favorita", "0"))

                jogo = Jogos(nome, cantor, genero, duracao, ano)
                adicionar = self.adicionar_jogo(jogo)
