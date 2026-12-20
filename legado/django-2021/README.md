# Versão original (2020-2022, Django)

Código da primeira versão do Gerador de Pacientes, em Python/Django, registrada no INPI (processo BR512022003359-3). Fica aqui como registro histórico; a versão em uso é a versão web da raiz do repositório.

Alterações feitas apenas para a publicação:

- removido o banco `db.sqlite3`, que continha contas de usuários de teste;
- removidos os arquivos `__pycache__`;
- a chave secreta do Django saiu do código e passou a ser lida da variável de ambiente `DJANGO_SECRET_KEY`;
- removidos o logotipo e o ícone da empresa onde o sistema funcionava na época.

Esta versão usava `request.is_ajax()`, que não existe mais a partir do Django 4.0. Para rodá-la, use Django 3.1:

```bash
pip install "django==3.1.*"
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

O conteúdo dos casos era cadastrado pelo painel de administração do Django. O conteúdo atual está em `../../dados/conteudo.csv`.
