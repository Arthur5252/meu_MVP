from datetime import datetime
from extensions import db

# Define o modelo 'Categoria' que será mapeado para uma tabela no banco de dados.
class Categoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    despesas = db.relationship("Despesa", backref="categoria", lazy=True)

    def to_dict(self):
        return {"id": self.id, "nome": self.nome}

# Define o modelo 'Despesa' para a tabela de despesas.
class Despesa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(200), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    data = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categoria.id"), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "descricao": self.descricao,
            "valor": self.valor,
            "data": self.data.isoformat(),
            "categoria": self.categoria.to_dict() if self.categoria else None
        }