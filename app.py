from flask import Flask, render_template, request, redirect
import json
import os

app = Flask(__name__)

ARQUIVO = "produtos.json"


# ==========================
# CRIA O ARQUIVO JSON
# ==========================

if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump([], f)


# ==========================
# LER PRODUTOS
# ==========================

def carregar_produtos():
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


# ==========================
# SALVAR PRODUTOS
# ==========================

def salvar_produtos(produtos):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(produtos, f, indent=4, ensure_ascii=False)


# ==========================
# PÁGINA PRINCIPAL
# ==========================

@app.route("/")
def index():

    produtos = carregar_produtos()

    total_produtos = len(produtos)

    valor_total = sum(
        float(p["preco"]) * int(p["quantidade"])
        for p in produtos
    )

    estoque_baixo = sum(
        1
        for p in produtos
        if int(p["quantidade"]) < 5
    )

    categorias = len(
        set(
            p["categoria"]
            for p in produtos
        )
    )

    return render_template(
        "index.html",
        produtos=produtos,
        total_produtos=total_produtos,
        valor_total=valor_total,
        estoque_baixo=estoque_baixo,
        categorias=categorias
    )


# ==========================
# ADICIONAR PRODUTO
# ==========================

@app.route("/adicionar", methods=["POST"])
def adicionar():

    produtos = carregar_produtos()

    codigo = request.form["codigo"].strip()

    # CORREÇÃO: impede cadastrar dois produtos com o mesmo código
    if any(p["codigo"] == codigo for p in produtos):
        return redirect("/")

    produto = {

        "codigo": codigo,
        "nome": request.form["nome"],
        "categoria": request.form["categoria"],
        "quantidade": request.form["quantidade"],
        "preco": request.form["preco"]

    }

    produtos.append(produto)

    salvar_produtos(produtos)

    return redirect("/")


# ==========================
# EXCLUIR
# ==========================

@app.route("/excluir/<codigo>")
def excluir(codigo):

    produtos = carregar_produtos()

    produtos = [
        p for p in produtos
        if p["codigo"] != codigo
    ]

    salvar_produtos(produtos)

    return redirect("/")


# ==========================
# EDITAR
# ==========================

@app.route("/editar/<codigo>", methods=["GET", "POST"])
def editar(codigo):

    produtos = carregar_produtos()

    produto = next(
        (
            p
            for p in produtos
            if p["codigo"] == codigo
        ),
        None
    )

    # CORREÇÃO: se o produto não existir, não tenta acessar produto["nome"]
    # (isso quebrava o app com erro 500 se o código na URL não existisse)
    if produto is None:
        return render_template("editar.html", produto=None)

    if request.method == "POST":

        produto["nome"] = request.form["nome"]
        produto["categoria"] = request.form["categoria"]
        produto["quantidade"] = request.form["quantidade"]
        produto["preco"] = request.form["preco"]

        salvar_produtos(produtos)

        return redirect("/")

    return render_template(
        "editar.html",
        produto=produto
    )


# ==========================
# INICIAR
# ==========================

if __name__ == "__main__":
    app.run(debug=True)
