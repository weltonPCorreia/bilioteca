from flask import  Flask, jsonify, request


app = Flask(__name__)

biblioteca = [


    {
        'id': 1,
        'titulo': 'o livro das mutações',
        'autor': 'juan echenique pérsico'
    },
    {
        'id':2,
        'titulo': 'o piloto de hitler',
        'autor': 'C.G.Sweeting'

    }
]

@app.route('/biblioteca',methods=['GET'])
def obter_livros():
    return jsonify(biblioteca) 

@app.route('/biblioteca/<int:id>',methods=['GET'])
def obter_livro_por_id(id):
    for bibliotecas in biblioteca:
        if bibliotecas.get('id') == id:
            return jsonify(bibliotecas)
        
@app.route('/biblioteca/<int:id>',methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice,bibliotecas in enumerate(biblioteca):
        if bibliotecas.get('id') == id:
            biblioteca[indice].update(livro_alterado)
            return jsonify(biblioteca[indice])

@app.route('/biblioteca',methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.get_json()
    biblioteca.append(novo_livro)

    return jsonify(biblioteca)

def excluir_livro(id):
    for indice, bibliotecas in enumerate(biblioteca):
        if bibliotecas.get('id') == id:
            del biblioteca[indice]
    
    return jsonify(biblioteca
                   )



app.run(port=5000,host='localhost',debug=True)