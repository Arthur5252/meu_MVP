from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# Cria uma instância do SQLAlchemy. Este objeto 'db' será usado para definir modelos e interagir com o banco de dados.
db = SQLAlchemy()
# Cria uma instância do CORS. Este objeto 'cors' será usado para aplicar as políticas de CORS à aplicação.
cors = CORS()