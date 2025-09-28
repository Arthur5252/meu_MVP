from flask import Blueprint, request, jsonify
from datetime import datetime, date
from extensions import db
from models import Despesa

# Rotas para criar, deletar e obter o total de despesas

despesas_bp = Blueprint("despesas", __name__)

@despesas_bp.route("/", methods=["GET", "POST"])
def despesas():

    if request.method == "GET":
        despesas = Despesa.query.order_by(Despesa.data.desc()).all()
        return jsonify([d.to_dict() for d in despesas])

    data = request.get_json() or {}
    descricao = data.get("descricao")
    valor = data.get("valor")
    data_str = data.get("data")
    categoria_id = data.get("categoria_id")

    if not descricao or valor is None:
        return jsonify({"error": "descricao e valor são obrigatórios"}), 400

    try:
        valor = float(valor)
    except:
        return jsonify({"error": "valor deve ser numérico"}), 400
    if not data_str:
        return jsonify({"error": "data é obrigatória"}), 400

    try:
        dt = datetime.fromisoformat(data_str).date()
    except:
        return jsonify({"error": "data inválida, use YYYY-MM-DD"}), 400

    if dt > date.today():
        return jsonify({"error": "não é permitido cadastrar despesas com data futura"}), 400

    d = Despesa(
        descricao=descricao,
        valor=valor,
        data=dt,
        categoria_id=categoria_id
    )
    db.session.add(d)
    db.session.commit()
    return jsonify(d.to_dict()), 201


@despesas_bp.route("/<int:id>", methods=["GET", "DELETE"])
def despesa_detail(id):

    d = Despesa.query.get_or_404(id)

    if request.method == "GET":
        return jsonify(d.to_dict())

    db.session.delete(d)
    db.session.commit()
    return "", 204


@despesas_bp.route("/total", methods=["GET"])
def despesas_total():
    
    total = db.session.query(db.func.sum(Despesa.valor)).scalar() or 0.0
    return jsonify({"total": float(total)})