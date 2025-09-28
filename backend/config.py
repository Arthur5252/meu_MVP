class Config:
    # Define a string de conexão para o banco de dados
    SQLALCHEMY_DATABASE_URI = "sqlite:///despesas.db"
    # Desativa o rastreamento de modificações do SQLAlchemy para economizar recursos.
    SQLALCHEMY_TRACK_MODIFICATIONS = False
