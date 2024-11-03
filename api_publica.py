import requests

class ApiPublicaVeiculos:
    def __init__(self):
        self.url = "http://www.carqueryapi.com/api/0.3/"
    
    def obter_modelos(self, marca, modelo):
        params = {
            "cmd": "getTrims",
            "make": marca,
            "model": modelo
        }
        try:
            response = requests.get(self.url, params=params)
            response.raise_for_status()  
            return response.json()  
        except requests.exceptions.HTTPError as e:
            print("Erro ao acessar a API:", response.status_code)
            print("Detalhes:", e)
            return None

    def exibir_modelos(self, marca, modelo):
        veiculos = self.obter_modelos(marca, modelo)
        if veiculos and 'Trims' in veiculos:
            print("\nModelos encontrados:")
            for veiculo in veiculos['Trims']:
                print(f"Modelo: {veiculo['model_name']}, Ano: {veiculo['model_year']}, Motor: {veiculo['model_engine_fuel']}, Potência: {veiculo['model_engine_power_hp']} hp")
        else:
            print("Nenhum modelo encontrado ou erro na resposta da API.")


if __name__ == "__main__":
    api_veiculos = ApiPublicaVeiculos()
   
