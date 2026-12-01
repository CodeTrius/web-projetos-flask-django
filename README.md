# Projetos web em Flask e Django

| Exemplo | O que abrir |
| --- | --- |
| [Portfólio em Flask](FlaskProject/) | Página definida em app.py. Dentro de FlaskProject, instale requirements.txt e execute python -m flask --app app run. |
| [Navegação em Django](portfoliodjango/) | Aplicação com páginas de início, portfólio e tarefas. Os caminhos ficam em portfolio_app/urls.py. |
| [Portfólio com cadastro](portfolio-modelo-django/) | Aplicação separada que lê os registros do modelo Projeto e os apresenta na página inicial. |

## Executar um exemplo Django

Em um ambiente virtual, instale as dependências com python -m pip install -r portfoliodjango/requirements.txt a partir da raiz. Depois entre na pasta do exemplo escolhido, execute python manage.py migrate e python manage.py runserver. Cada exemplo mantém suas configurações e seu banco de desenvolvimento. No exemplo com cadastro, use python manage.py createsuperuser para acessar a administração local.
