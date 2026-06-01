from app.models import categoria
from app.models import produtos
from app.models import usuario
from app.models import movimentacao
# Gerar a migration
# python -m alembic revision --autogenerate -m "criar tabelas categorias e produtos"