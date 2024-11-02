from flask import Flask, request, jsonify
from view import Sistema 

app = Flask(__name__)
sistema = Sistema()

# Inserir Veículo
@app.route('/veiculos', methods=['POST'])
def inserir_veiculo():
    data = request.json
    mod_veiculo = data.get("mod_veiculo")
    placa_veiculo = data.get("placa_veiculo")
    marca_veiculo = data.get("marca_veiculo")
    id_cliente = data.get("id_cliente")
    
    sistema.controller.cadastrar(mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)
    
    return jsonify({"message": "Veículo inserido com sucesso"}), 201

# Consultar Veículos
@app.route('/veiculos', methods=['GET'])
def consultar_veiculos():
    veiculos = sistema.controller.consultar()
    return jsonify(veiculos), 200

# Alterar Veículo
@app.route('/veiculos/<int:id_veiculo>', methods=['PUT'])
def alterar_veiculo(id_veiculo):
    data = request.json
    mod_veiculo = data.get("mod_veiculo")
    placa_veiculo = data.get("placa_veiculo")
    marca_veiculo = data.get("marca_veiculo")
    id_cliente = data.get("id_cliente")
    
    sistema.controller.alterar(id_veiculo, mod_veiculo, placa_veiculo, marca_veiculo, id_cliente)
    
    return jsonify({"message": "Veículo alterado com sucesso"}), 200

# Excluir Veículo
@app.route('/veiculos/<int:id_veiculo>', methods=['DELETE'])
def excluir_veiculo(id_veiculo):
    sistema.controller.excluir(id_veiculo)
    return jsonify({"message": "Veículo excluído com sucesso"}), 200
