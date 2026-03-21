# wsBackend-Fabrica26.1
# Catálogo de Filmes OMDb 🎬

Uma aplicação web desenvolvida em Django que permite aos usuários buscar filmes consumindo a API externa da OMDb, salvar seus favoritos em um banco de dados relacional e gerenciar seu próprio catálogo pessoal. Todo o ambiente de desenvolvimento foi construído usando Docker para garantir padronização e facilidade de execução.

## Funcionalidades

- **Sistema Multi-usuário:** Autenticação por sessão (Login/Registro).
- **Isolamento de Dados:** Cada usuário gerencia e visualiza apenas o seu próprio catálogo.
- **Busca Dinâmica Assíncrona:** Autocomplete na barra de pesquisa usando JavaScript (Fetch API) sem necessidade de recarregar a página.
- **CRUD Completo:** Criação, leitura, atualização (edição de ano/título) e exclusão de filmes.
- **Integração Externa:** Consumo da OMDb API para capturar dados e pôsteres reais dos filmes.

## 💻 Tecnologias Utilizadas

- **Back-end:** Python 3, Django
- **Banco de Dados:** PostgreSQL
- **Front-end:** HTML5, Bootstrap 5, Vanilla JavaScript
- **Infraestrutura:** Docker, Docker Compose

---

## 🛠️ Como rodar o projeto na sua máquina

### Pré-requisitos

Para rodar este projeto, você só precisará ter instalados no seu computador:
- [Git](https://git-scm.com/)
- [Docker](https://www.docker.com/) e Docker Compose

### Passo a Passo

**1. Clone o repositório**
```bash
git clone [https://github.com/SEU_USUARIO/NOME_DO_SEU_REPOSITORIO.git](https://github.com/SEU_USUARIO/NOME_DO_SEU_REPOSITORIO.git)
cd NOME_DO_SEU_REPOSITORIO

2. Configure a Chave da API (OMDb)
Para que o sistema de busca funcione, é necessário gerar uma chave de API gratuita.

Acesse omdbapi.com/apikey.aspx e gere a sua chave.

Abra o arquivo filmes/services.py e substitua a variável OMDB_API_KEY pela sua nova chave.
(Nota: em um ambiente de produção, esta chave ficaria isolada em um arquivo .env, mas foi mantida no código para facilitar testes locais).

3. Suba a infraestrutura via Docker
No terminal, dentro da pasta raiz do projeto, execute o comando abaixo para construir as imagens e subir o banco de dados e o servidor web:

Bash
docker compose up -d
4. Crie as tabelas no banco de dados
Com os containers rodando em segundo plano, execute as migrações do Django para estruturar as tabelas do PostgreSQL:

Bash
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate
5. Acesse a aplicação
Tudo pronto! Abra o seu navegador e acesse:
http://localhost:8000

Crie uma conta na tela inicial, faça o login e comece a montar o seu catálogo.

Como parar a aplicação
Para desligar os containers e liberar as portas da sua máquina, digite:

Bash
docker compose down