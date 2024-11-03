import json
import requests
from controller import Controller

class Sistema:
    def __init__(self, conexao):
        self.conexao = conexao
        self.controller = Controller(conexao)

    def menu_principal(self):
        try:
            while True:
                print("\n--- Menu Principal ---")
                print("1. Consultar Clientes")
                print("2. Inserir Veículo")
                print("3. Alterar Veículo")
                print("4. Excluir Veículo")
                print("5. Consultar Veículos")
                print("6. Consultar Veículo por Placa")
                print("7. Exportar Dados para JSON")
                print("8. Consultar Veículos da API Externa")
                print("0. Sair")

                opcao = input("Escolha uma opção: ").strip()
                if opcao == "1":
                    self.consultar_clientes()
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
                    marca = input("Digite a marca do veículo: ")
                    self.consultar_veiculos_api(marca)  
                elif opcao == "0":
                    break
                else:
                    print("Opção inválida. Por favor, escolha novamente.")
        finally:
            self.fechar_conexao()  

    def consultar_clientes(self):
        print("\nConsultando clientes cadastrados...")
        self.controller.consultar_clientes()

    def coletar_dados_veiculo(self, modelo_atual=None, placa_atual=None, marca_atual=None, id_cliente_atual=None):
        print("Digite os novos dados do veículo (deixe em branco para não alterar):")
        mod_veiculo = input(f"Modelo atual: {modelo_atual}. Novo modelo: ") if modelo_atual else input("Digite o modelo do veículo: ")
        placa_veiculo = input(f"Placa atual: {placa_atual}. Nova placa: ") if placa_atual else input("Digite a placa do veículo: ")
        marca_veiculo = input(f"Marca atual: {marca_atual}. Nova marca: ") if marca_atual else input("Digite a marca do veículo: ")
        id_cliente = input(f"ID Cliente atual: {id_cliente_atual}. Novo ID Cliente: ") if id_cliente_atual else input("Digite o ID do cliente: ")
        return mod_veiculo or modelo_atual, placa_veiculo or placa_atual, marca_veiculo or marca_atual, id_cliente or id_cliente_atual

    def inserir_veiculo(self):
        print("\nVamos cadastrar um novo veículo!")
        mod_veiculo, placa_veiculo, marca_veiculo, id_cliente = self.coletar_dados_veiculo()
        self.controller.cadastrar(mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)

    def alterar_veiculo(self):
        print("\nVamos alterar os dados de um veículo!")
        id_veiculo = input("Digite o ID do veículo a alterar: ")
        mod_veiculo, placa_veiculo, marca_veiculo, id_cliente = self.coletar_dados_veiculo()
        self.controller.alterar(id_veiculo, mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)

    def excluir_veiculo(self):
        print("\nVamos excluir um veículo!")
        id_veiculo = input("Digite o ID do veículo a excluir: ")
        self.controller.excluir(id_veiculo)

    def consultar_veiculos(self):
        print("\nConsultando veículos cadastrados...")
        self.controller.consultar()

    def consultar_veiculo_por_placa(self):
        print("\nConsultando veículo por placa...")
        placa = input("Digite a placa do veículo que deseja consultar: ")
        self.controller.consultar_por_placa(placa)

    def exportar_veiculos(self):
        print("\nExportando dados de veículos para JSON...")
        self.controller.exportar_para_json()

    def consultar_veiculos_api(self, marca):
        print("\nConsultando veículos da API externa.")
        url = f"https://vpic.nhtsa.dot.gov/api/vehicles/getmodelsformake/{marca}?format=json"
        response = requests.get(url)
        if response.status_code == 200:
            veiculos = response.json()
            print("Resposta da API:", json.dumps(veiculos, indent=4))
            print("\nVeículos encontrados na API:")
            if 'Results' in veiculos:
                for veiculo in veiculos['Results']:
                    modelo = veiculo.get('modelName', 'N/A')
                    ano = veiculo.get('modelYear', 'N/A')
                    tipo = veiculo.get('vehicleType', 'N/A')
                    print(f"Modelo: {modelo}, Ano: {ano}, Tipo: {tipo}")
                    print("-" * 40)
            else:
                print("Nenhum veículo encontrado.")
        else:
            print("Erro ao acessar a API. Status code:", response.status_code)

    def salvar_json(self, dados, nome_arquivo):
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=4)

    def fechar_conexao(self):
        if self.conexao:
            self.conexao.fechar_conexao()  
        else:
            print("Nenhuma conexão aberta para fechar.")
