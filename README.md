# Projetos web em Flask e Django

| Exemplo | O que abrir |
| --- | --- |
| [Portfólio em Flask](FlaskProject/) | Página definida em app.py. Dentro de FlaskProject, instale requirements.txt e execute python -m flask --app app run. |
| [Navegação em Django](portfoliodjango/) | Aplicação com páginas de início, portfólio e tarefas. Os caminhos ficam em portfolio_app/urls.py. |
| [Portfólio com cadastro](portfolio-modelo-django/) | Aplicação separada que lê os registros do modelo Projeto e os apresenta na página inicial. |

## Executar um exemplo Django

Em um ambiente virtual, instale as dependências com python -m pip install -r portfoliodjango/requirements.txt a partir da raiz. Depois entre na pasta do exemplo escolhido, execute python manage.py migrate e python manage.py runserver. Cada exemplo mantém suas configurações e seu banco de desenvolvimento. No exemplo com cadastro, use python manage.py createsuperuser para acessar a administração local.

## Configuração Django

Para desenvolvimento local, defina `DJANGO_DEBUG=1` explicitamente antes de executar os comandos (PowerShell: `$env:DJANGO_DEBUG = '1'`). Sem uma chave fornecida, o modo local gera uma chave efêmera, portanto as sessões podem ser invalidadas ao reiniciar. Para persistir sessões de desenvolvimento, defina `DJANGO_SECRET_KEY` localmente e não a versione.

Para produção, mantenha `DJANGO_DEBUG=0` (padrão), configure `DJANGO_SECRET_KEY` com valor aleatório secreto e `DJANGO_ALLOWED_HOSTS` com os domínios autorizados, separados por vírgula. Se uma implantação utilizou a chave de exemplo anterior, substitua-a e invalide sessões conforme necessário. Execute `python manage.py check --deploy` e revise HTTPS, cookies, armazenamento e demais requisitos da [documentação Django](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/). A mudança exige configurar as variáveis antes de uma nova implantação; não houve deploy nesta revisão.
