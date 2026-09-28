from flask import Flask, render_template
from flask import request   # para trabalhar com os métodos GET e POST
from flask import flash     # para msgs popup
from flask import redirect  # para redirecionar páginas


# os templates coloca em outra pasta.
# Por padrão, fica na pasta templates e não precisa informar no template_folder,
# mas se quiser armazenar em outra pasta indique nesse parâmetro.
app_Marcio = Flask(__name__, template_folder='t_templates')

# no caso de usar flash pede a configuração de uma chave secreta
app_Marcio.config['SECRET_KEY'] = "palavra-secreta-IFRO"


@app_Marcio.route("/")       # se no navegador digitar / ou /index
@app_Marcio.route("/index")
def index():
    return render_template("t_index.html", nome="Marcio")  # optei por prefixar com t_ os nomes dos arquivos que usam template


@app_Marcio.route("/contato")
def contato():
    return render_template("t_contato.html", nome="Marcio")


# rota /usuarios COM passagem de argumentos
@app_Marcio.route("/usuario/<nome_usuario>;<nome_profissao>")

# rota /usuarios SEM passagem de argumentos --> definir valor padrão com defaults
@app_Marcio.route("/usuario", defaults={"nome_usuario": "usuário", "nome_profissao": ""})

def dados_usuario(nome_usuario, nome_profissao):
    dados_usu = {
        "profissao": nome_profissao,
        "disciplina": "Desenvolvimento Web III"
    }

    return render_template(
        "t_usuario.html",
        nome=nome_usuario,
        dados=dados_usu
    )


# new
@app_Marcio.route("/login")
def login():
    return render_template("t_login_flash_js_cadastro.html")


# new
"""
Para poder recuperar os argumentos passados nos parâmetros na URL precisa importar o pacote
from flask import request

Também precisa colocar que essa página aceita requisições de tipo GET ou POST
O GET é padrão, mas no caso do POST altere no html method="POST"
"""

@app_Marcio.route("/autenticar", methods=['GET', 'POST'])
def autenticar():

    # método POST - pega nos fields (campos) do formulário
    usuario = request.form.get('nome_usuario')
    senha = request.form.get('senha')

    if usuario == "admin" and senha == "ifro":
        return f"usuario: {usuario} e senha: {senha}"

    else:
        # para não dar msg. na outra página, vamos manter na própria página com flash
        # adicionar import flash
        flash("Dados inválidos!")
        flash("Login ou senha inválidos!")

        return redirect('/login')  # adicionar import redirect


if __name__ == "__main__":
    app_Marcio.run(port=8000)