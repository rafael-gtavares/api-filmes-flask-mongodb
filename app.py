from flask import Flask, jsonify, request, abort
from pymongo import MongoClient
from bson.errors import InvalidId
from bson.objectid import ObjectId

import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

MONGO_URI = os.getenv('MONGO_URI')
if not MONGO_URI:
    raise ValueError("A variável de ambiente MONGO_URI não foi definida no arquivo .env")

client = MongoClient(MONGO_URI)
db = client['filmesdb']
colecao = db['filmes']

def formatar_filme(filme):
    if filme:
        filme['_id'] = str(filme['_id'])
    return filme

#Rota para buscar todos os filmes
@app.route('/api/filmes', methods=['GET'])
def buscarFilmes():
    filmes = list()
    for filme in colecao.find():
        formatar_filme(filme)
        filmes.append(filme)
    
    return jsonify(filmes)

#Rota para buscar um filme pelo seu id
@app.route('/api/filmes/<string:id>', methods=['GET'])
def buscarFilmePorId(id):
    try:
        filme = colecao.find_one({'_id': ObjectId(id)})
        
        
        if filme:
            formatar_filme(filme)
            return jsonify(filme)
        else:
            abort(404, description = 'Filme não encontrado')
    except InvalidId:
        # Se o ObjectId(id) falhou porque o ID é inválido
        return jsonify({"erro": "Formato de ID inválido"}), 400
    except Exception as e:
        # Qualquer outro erro (banco fora do ar, etc)
        print(f"Erro inesperado: {e}")
        return jsonify({"erro": "Erro interno no servidor"}), 500

            
#Rota para adicionar um filme
@app.route('/api/filmes', methods=['POST'])
def adicionarFilme():
    dados = request.get_json()
    
    if not dados:
        abort(400, 'Dados inválidos ou vazios')
    
    if isinstance(dados, list):
        colecao.insert_many(dados)
    else: 
        colecao.insert_one(dados)
    
    filmes = list()
    for filme in colecao.find():
        formatar_filme(filme)
        filmes.append(filme)
        
    return jsonify(filmes), 201

#Rota para editar um filme pelo seu id
@app.route('/api/filmes/<string:id>', methods=['PUT'])
def editarFilme(id):
    resultado = request.get_json()
    
    if not resultado:
        abort(400, 'Dados inválidos ou vazios')    
    
    resultado.pop('_id', None)
    dadosBanco = colecao.update_one(
        {'_id': ObjectId(id)},
        {'$set': resultado}
    )
    
    if dadosBanco.matched_count == 0:
        abort(404, description = 'Filme não encontrado')
    
    filmeEditado = colecao.find_one({'_id': ObjectId(id)})
    formatar_filme(filmeEditado)
    
    return jsonify(filmeEditado), 200
    
#Rota para excluir um filme pelo seu id
@app.route('/api/filmes/<string:id>', methods=['DELETE'])
def excluirFilme(id):
    colecao.delete_one({'_id': ObjectId(id)})
    
    filmes = list()
    for filme in colecao.find():
        formatar_filme(filme)
        filmes.append(filme)
    
    return jsonify(filmes), 201

app.run(host='0.0.0.0', port=5000, debug=True)
