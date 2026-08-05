# Bookstore API

API REST com FastAPI, autenticação JWT, PostgreSQL, Docker e deploy em nuvem.

## Requisitos

- Docker e Docker Compose
- Poetry (opcional, para desenvolvimento local)

## Executar com Docker

```bash
docker compose up --build
```

A API ficará disponível em `http://localhost:8000`.

Documentação interativa: `http://localhost:8000/docs`

## Testes

```bash
docker compose run --rm test
```

## GitHub Actions (Automacao)

O pipeline de CI esta em `.github/workflows/ci.yml` e executa em push/PR:

- Ruff (`ruff check .`)
- Pytest com PostgreSQL 16 como service container

Deploy automatico para Heroku acontece em push na `main` se os secrets estiverem configurados no GitHub:

- `HEROKU_API_KEY`
- `HEROKU_APP_NAME`
- `HEROKU_EMAIL`

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/health` | Health check |
| POST | `/auth/register` | Cadastro de usuário |
| POST | `/auth/login` | Login (retorna JWT) |
| GET | `/auth/me` | Perfil do usuário autenticado |
| GET | `/bookstore/v1/product/` | Lista produtos (formato count/next/previous/results) |
| POST | `/bookstore/v1/product/` | Cria um novo produto |

## Deploy no Heroku

```bash
heroku create bookstore-api
heroku addons:create heroku-postgresql:essential-0
heroku config:set SECRET_KEY=sua-chave-secreta
heroku config:set DATABASE_SSL_REQUIRE=true
git push heroku main
```

O Heroku executa migrations no release phase (Procfile) antes de subir o web dyno.
Quando estiver em dyno Heroku (ou com `DATABASE_SSL_REQUIRE=true`), a conexao PostgreSQL usa `sslmode=require` automaticamente.

## Deploy na Vercel

Arquivos usados para Vercel:

- `vercel.json`
- `api/index.py`
- `requirements.txt`

No projeto da Vercel, configure estas variaveis de ambiente:

- `DATABASE_URL` (URL do Postgres)
- `SECRET_KEY` (chave forte para JWT)
- `DEBUG=false`
- `DATABASE_SSL_REQUIRE=true`
- `AUTO_CREATE_TABLES=false`

Observacoes:

- Em ambiente serverless, use migrations via CI/CD antes do deploy (nao criar tabelas no startup).
- O roteamento da Vercel envia todas as rotas para a app FastAPI por meio de `api/index.py`.
