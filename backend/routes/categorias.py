from flask import Blueprint, request, jsonify
from extensions import db
from models import Categoria, Despesa

# Rotas para criar e deletar uma categoria

categorias_bp = Blueprint("categorias", __name__)

@categorias_bp.route("/", methods=["GET", "POST"])
def categorias():

    if request.method == "GET":
        cats = Categoria.query.all()
        return jsonify([c.to_dict() for c in cats])

    data = request.get_json() or {}
    nome = data.get("nome")
    if not nome:
        return jsonify({"error": "nome é obrigatório"}), 400

    c = Categoria(nome=nome)
    db.session.add(c)
    db.session.commit()
    return jsonify(c.to_dict()), 201

@categorias_bp.route("/<int:id>", methods=["DELETE"])
def delete_categoria(id):
    
    categoria = Categoria.query.get_or_404(id)

    despesas_vinculadas = Despesa.query.filter_by(categoria_id=id).count()
    if despesas_vinculadas > 0:
        return jsonify({"error": "Categoria vinculada a despesas não pode ser excluída"}), 400

    db.session.delete(categoria)
    db.session.commit()
    return "", 204
