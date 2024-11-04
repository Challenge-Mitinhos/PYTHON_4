import oracledb
import json
import os

class ConexaoBanco:
    def __init__(self):
        self.conexao = None
        self.carregar_configuracoes()
        self.conectado = False 

    def carregar_configuracoes(self):
        file_path = os.path.join(os.path.dirname(__file__), 'oracle_conexao.json')
        with open(file_path) as f:
            config = json.load(f)
            self.user = config[0]['user']
            self.password = config[0]['password']
            dsn_info = config[0]['dsn'].split(':')
            self.host = dsn_info[0]
            self.port = dsn_info[1].split('/')[0]
            self.service_name = dsn_info[1].split('/')[1]

    def conectar(self):
        try:
            dsn = f"{self.host}:{self.port}/{self.service_name}"
            self.conexao = oracledb.connect(user=self.user, password=self.password, dsn=dsn)
            self.conectado = True  
            print("Conexão com o banco de dados estabelecida com sucesso.")
        except oracledb.DatabaseError as e:
            print(f"Erro ao conectar ao banco de dados: {e}")

    def fechar_conexao(self):
        if self.conectado: 
            self.conexao.close()
            self.conectado = False 
            print("Conexão com o banco fechada.")
        else:
            print("Nenhuma conexão para fechar.")

    def executar_query(self, query, parametros=None):
        cursor = self.conexao.cursor()
        try:
            if parametros:
                cursor.execute(query, parametros)
            else:
                cursor.execute(query)
            return cursor.fetchall()
        except oracledb.DatabaseError as e:
            print(f"Erro ao executar a operação: {e}")
            return None
        finally:
            cursor.close()

    def executor(self, query, parametros):
        cursor = self.conexao.cursor()
        try:
            cursor.execute(query, parametros)
            self.conexao.commit()
            print("Operação executada com sucesso.")
        except oracledb.DatabaseError as e:
            print(f"Erro ao executar a operação: {e}")
            self.conexao.rollback()
        finally:
            cursor.close()

if __name__ == "__main__":
    conexao = ConexaoBanco()
    conexao.conectar()