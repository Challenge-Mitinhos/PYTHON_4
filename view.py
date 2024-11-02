import json
import requests
from controller import Controller

class Sistema:
    def __init__(self, conexao):
        self.conexao = conexao
        self.controller = Controller(conexao)

    def menu_principal(self):
        while True:
            print("\n--- Menu Principal ---")
            print("1. Consultar Clientes")  # Nova opção
            print("2. Inserir Veículo")
            print("3. Alterar Veículo")
            print("4. Excluir Veículo")
            print("5. Consultar Veículos")
            print("6. Consultar Veículo por Placa")  
            print("7. Exportar Dados para JSON")
            print("8. Consultar Usuários da API Externa")
            print("0. Sair")

            opcao = input("Escolha uma opção: ").strip() 
            if opcao == "1":
                self.consultar_clientes()  # Chama o método para consultar clientes
            elif opcao == "2":
                self.inserir_veiculo()
            elif opcao == "3":
                self.alterar_veiculo()
            elif opcao == "4":
                self.excluir_veiculo()
            elif opcao == "5":
                self.consultar_veiculos()
            elif opcao == "6":
                self.consultar_veiculo_por_placa()  
            elif opcao == "7":
                self.exportar_veiculos()
            elif opcao == "8":
                self.consultar_usuarios_api()
            elif opcao == "0":
                self.fechar_conexao()
                break
            else:
                print("Opção inválida. Por favor, escolha novamente.")

    def consultar_clientes(self):
        print("\nConsultando clientes cadastrados...")  # Mensagem antes da consulta
        self.controller.consultar_clientes()  # Chama o método do controller para consultar clientes

    def coletar_dados_veiculo(self, modelo_atual=None, placa_atual=None, marca_atual=None, id_cliente_atual=None):
        print("Digite os novos dados do veículo (deixe em branco para não alterar):")
        mod_veiculo = input(f"Modelo atual: {modelo_atual}. Novo modelo: ") if modelo_atual else input("Digite o modelo do veículo: ")
        placa_veiculo = input(f"Placa atual: {placa_atual}. Nova placa: ") if placa_atual else input("Digite a placa do veículo: ")
        marca_veiculo = input(f"Marca atual: {marca_atual}. Nova marca: ") if marca_atual else input("Digite a marca do veículo: ")
        id_cliente = input(f"ID Cliente atual: {id_cliente_atual}. Novo ID Cliente: ") if id_cliente_atual else input("Digite o ID do cliente: ")
        return mod_veiculo or modelo_atual, placa_veiculo or placa_atual, marca_veiculo or marca_atual, id_cliente or id_cliente_atual

    def inserir_veiculo(self):
        print("\nVamos cadastrar um novo veículo! ")
        mod_veiculo, placa_veiculo, marca_veiculo, id_cliente = self.coletar_dados_veiculo()
        self.controller.cadastrar(mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)

    def alterar_veiculo(self):
        print("\nVamos alterar os dados de um veículo! ")
        id_veiculo = input("Digite o ID do veículo a alterar: ")
        mod_veiculo, placa_veiculo, marca_veiculo, id_cliente = self.coletar_dados_veiculo()
        self.controller.alterar(id_veiculo, mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)

    def excluir_veiculo(self):
        print("\nVamos excluir um veículo! ")
        id_veiculo = input("Digite o ID do veículo a excluir: ")
        self.controller.excluir(id_veiculo)

    def consultar_veiculos(self):
        print("\nConsultando veículos cadastrados...")
        self.controller.consultar()  

    def consultar_veiculo_por_placa(self):
        print("\nConsultando veículo por placa... ")
        placa = input("Digite a placa do veículo que deseja consultar: ")
        self.controller.consultar_por_placa(placa)  

    def exportar_veiculos(self):
        print("\nExportando dados de veículos para JSON... ")
        self.controller.exportar_para_json()

    def fechar_conexao(self):
        if self.conexao:  
            self.conexao.close()
            print("Conexão fechada.")
        else:
            print("Nenhuma conexão aberta para fechar.")

    def salvar_json(self, dados, nome_arquivo):
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)
