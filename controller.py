import json
import re

class Controller:
    def __init__(self, conexao):
        self.conexao = conexao
        
    def validar_placa(self, placa_veiculo):
        padrao = r'^[A-Za-z0-9]{7}$'
        if not re.match(padrao, placa_veiculo):
            raise ValueError("Placa inválida. Deve conter exatamente 7 caracteres (letras e números).")

    def cadastrar(self, mod_veiculo, placa_veiculo, marca_veiculo, id_cliente):
        self.validar_placa(placa_veiculo)

        query = """
        INSERT INTO VEICULO (MOD_VEICULO, PLACA_VEICULO, MARCA_VEICULO, ID_CLIENTE)
        VALUES (:1, :2, :3, :4)
        """
        self.conexao.executor(query, [mod_veiculo, placa_veiculo, marca_veiculo, id_cliente])
        print("Veículo cadastrado com sucesso!")

    def alterar(self, id_veiculo, mod_veiculo=None, placa_veiculo=None, marca_veiculo=None, id_cliente=None):
        query = "SELECT MOD_VEICULO, PLACA_VEICULO, MARCA_VEICULO, ID_CLIENTE FROM VEICULO WHERE ID_VEICULO = :1"
        resultados = self.conexao.executar_query(query, [id_veiculo])

        if resultados:
            mod_veiculo_atual, placa_veiculo_atual, marca_veiculo_atual, id_cliente_atual = resultados[0]

            mod_veiculo = mod_veiculo or mod_veiculo_atual
            placa_veiculo = placa_veiculo or placa_veiculo_atual
            marca_veiculo = marca_veiculo or marca_veiculo_atual
            id_cliente = id_cliente or id_cliente_atual

            query_update = """
            UPDATE VEICULO 
            SET MOD_VEICULO = :1, PLACA_VEICULO = :2, MARCA_VEICULO = :3, ID_CLIENTE = :4 
            WHERE ID_VEICULO = :5
            """
            self.conexao.executor(query_update, [mod_veiculo, placa_veiculo, marca_veiculo, id_cliente, id_veiculo])
            print("Veículo atualizado com sucesso!")
        else:
            print("Veículo não encontrado.")

    def excluir(self, id_veiculo):
        query = "DELETE FROM VEICULO WHERE ID_VEICULO = :1"
        self.conexao.executor(query, [id_veiculo])
        print("Veículo excluído com sucesso!")

    def consultar(self):
        query = "SELECT * FROM VEICULO"
        resultados = self.conexao.executar_query(query)
        if resultados:
            print("Lista de Veículos Cadastrados:")
            for row in resultados:
                print(f"ID: {row[0]}, Modelo: {row[1]}, Placa: {row[2]}, Marca: {row[3]}, ID Cliente: {row[4]}")
        else:
            print("Nenhum veículo cadastrado.")
            
    def consultar_por_placa(self, placa_veiculo):
        query = "SELECT * FROM VEICULO WHERE PLACA_VEICULO = :1"
        resultado = self.conexao.executar_query(query, [placa_veiculo])
        if resultado:  
            print("Veículo encontrado:")
            for row in resultado:
                print(f"ID: {row[0]}, Modelo: {row[1]}, Placa: {row[2]}, Marca: {row[3]}, ID Cliente: {row[4]}")
        else:
            print("Nenhum veículo encontrado com a placa fornecida. ")

    def exportar_para_json(self):
        query = "SELECT * FROM VEICULO"
        resultados = self.conexao.executar_query(query)
        if resultados:
            veiculos = []
            for row in resultados:
                veiculo = {
                    'ID_VEICULO': row[0],
                    'MOD_VEICULO': row[1],
                    'PLACA_VEICULO': row[2],
                    'MARCA_VEICULO': row[3],
                    'ID_CLIENTE': row[4]
                }
                veiculos.append(veiculo)
            with open('veiculos.json', 'w') as f:
                json.dump(veiculos, f, indent=4)
            print("Dados exportados para veiculos.json com sucesso!")
        else:
            print("Nenhum dado para exportar.")
            
    def consultar_clientes(self):
        query = "SELECT ID_CLIENTE, CPF_CLIENTE, NM_CLIENTE, EMAIL_CLIENTE, TEL_CLIENTE FROM CLIENTE"
        resultados = self.conexao.executar_query(query)
        
        if resultados:
            print("Lista de Clientes Cadastrados:")
            for row in resultados:
                print(f"ID: {row[0]}, CPF: {row[1]}, Nome: {row[2]}, Email: {row[3]}, Telefone: {row[4]}")
        else:
            print("Nenhum cliente cadastrado.")
       
