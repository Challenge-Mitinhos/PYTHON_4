from conexao_banco import ConexaoBanco
from view import Sistema

def main():
    conexao = ConexaoBanco()
    conexao.conectar()
    sistema = Sistema(conexao)
    sistema.menu_principal()
    conexao.fechar_conexao()

if __name__ == "__main__":
    main()
