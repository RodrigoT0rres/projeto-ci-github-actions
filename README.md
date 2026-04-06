# 🛡️ Projeto CI com GitHub Actions

API de calculadora em FastAPI com pipeline de Integração Contínua configurado.

## Estrutura do Projeto

```
projeto-ci/
├── .github/
│   └── workflows/
│       └── ci.yml        # Pipeline do GitHub Actions
├── main.py               # API FastAPI
├── test_main.py          # Testes com Pytest
├── requirements.txt      # Dependências
└── README.md
```

## Rotas da API

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Health check |
| GET | `/somar/{a}/{b}` | Soma dois números |
| GET | `/multiplicar/{a}/{b}` | Multiplica dois números |

---

## Passo a Passo do Exercício

### Parte 1 — Subir o repositório

```bash
git init
git add .
git commit -m "feat: setup inicial do projeto CI"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/SEU_REPO.git
git push -u origin main
```

Após o push, vá em **Actions** no GitHub e acompanhe o workflow rodar. ✅

---

### Parte 2 — Simular o erro do estagiário

Edite `main.py` e troque `a + b` por `a - b` na rota `/somar`:

```python
return {"resultado": a - b}  # ERRO INTENCIONAL
```

```bash
git add main.py
git commit -m "bug: estagiario quebrou a soma"
git push
```

Vá em **Actions** e veja o workflow falhar ❌. Clique em "Rodar Testes" para ver a mensagem do Pytest.

**Depois corrija** voltando para `a + b` e faça novo push para ficar verde ✅.

---

### Parte 3 — Trabalhar com Pull Requests

#### Proteger a branch main

No GitHub: **Settings > Branches > Add rule**
- Branch name pattern: `main`
- ✅ Require a pull request before merging
- ✅ Require status checks to pass → pesquise `verificar-api`

#### Criar branch com bug intencional no teste

```bash
git checkout -b feature-multiplicacao
```

Em `test_main.py`, troque o teste de multiplicar para falhar de propósito:

```python
def test_multiplicar():
    response = client.get("/multiplicar/2/2")
    assert response.json() == {"resultado": 5}  # ERRADO de propósito
```

```bash
git add .
git commit -m "test: adiciona rota multiplicar (teste com bug)"
git push origin feature-multiplicacao
```

Abra um **Pull Request** no GitHub → veja o botão Merge **bloqueado** ❌.

#### Corrigir e finalizar

Corrija o teste para `{"resultado": 4}`, faça push e veja o PR ser liberado ✅. Faça o **Merge**!

---

### Parte 4 — Strategy Matrix

Já está configurado no `ci.yml`! O pipeline roda nas versões **3.10, 3.11 e 3.12** do Python automaticamente.

---

### Parte 5 — Teste de Integração

Também já está no `ci.yml`! O passo final sobe a API no Runner e faz requisições reais com `curl`.

---

### Parte 6 (OPCIONAL) — Rodar localmente

```bash
# Criar ambiente virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# Instalar dependências
pip install -r requirements.txt

# Rodar a API
fastapi dev main.py

# Acesse no navegador:
# http://localhost:8000/docs   ← Swagger UI
# http://localhost:8000/       ← Health check
```
#CI com Github Actions
