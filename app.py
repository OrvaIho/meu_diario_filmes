import json
import os
from flask import Flask, render_template, request, redirect

app = Flask(__name__)
ARQUIVO_JSON = 'dados.json'

# Função para carregar os filmes do arquivo
def carregar_filmes():
    if not os.path.exists(ARQUIVO_JSON):
        return []
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

# Função para salvar os filmes no arquivo
def salvar_filmes(lista):
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    filmes = carregar_filmes()
    return render_template('index.html', filmes=filmes)

@app.route('/adicionar', methods=['POST'])
def adicionar():
    filmes = carregar_filmes()
    
    novo_filme = {
        "titulo": request.form.get('titulo'),
        "diretor": request.form.get('diretor'),
        "ano": request.form.get('ano'),
        "nota": int(request.form.get('nota')),
        "review": request.form.get('review'),
        "poster_url": request.form.get('poster_url') or "https://via.placeholder.com/300x450?text=Sem+Poster"
    }
    
    filmes.append(novo_filme)
    salvar_filmes(filmes) # Aqui a mágica acontece e salva no arquivo!
    
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)