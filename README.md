# 📝 To-Do API com Django + Frontend Simples

Projeto de estudo focado em construção de uma API REST com Django e Django REST Framework, integrada a um frontend simples em JavaScript puro.

---

## 🚀 Funcionalidades

- ➕ Criar tarefas
- 📄 Listar tarefas
- ✅ Marcar como concluída
- ❌ Deletar tarefas
- 📊 Endpoint de estatísticas (tarefas totais, concluídas e pendentes)

---

## 🧠 Objetivo do Projeto

Este projeto foi desenvolvido com foco em:

- Entender a estrutura de uma API REST com Django
- Aprender o papel de serializers e viewsets
- Praticar integração entre frontend e backend
- Trabalhar com requisições HTTP (GET, POST, PATCH, DELETE)
- Lidar com CORS e comunicação entre diferentes origens

---

## 🛠️ Tecnologias utilizadas

### Backend

- Python
- Django
- Django REST Framework

### Frontend

- HTML
- JavaScript (Fetch API)
- CSS básico

---

## ⚙️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone git@github.com:milamazim/django-api-tarefas.git
cd django-api-tarefas
```

---

### 2. Criar ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

---

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz:

```env
SECRET_KEY=sua-chave
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost
```

---

### 5. Rodar migrações

```bash
python manage.py migrate
```

---

### 6. Iniciar servidor backend

```bash
python manage.py runserver
```

---

### 7. Rodar frontend

Dentro da pasta `frontend`:

```bash
python -m http.server 5500
```

Acesse:

```
http://127.0.0.1:5500/teste.html
```

---

## 🔗 Endpoints principais

| Método | Endpoint     | Descrição       |
| ------ | ------------ | --------------- |
| GET    | /tasks/      | Lista tarefas   |
| POST   | /tasks/      | Cria tarefa     |
| PATCH  | /tasks/{id}/ | Atualiza tarefa |
| DELETE | /tasks/{id}/ | Remove tarefa   |
| GET    | /stats/      | Estatísticas    |

---

## 🔐 CORS

Durante o desenvolvimento foi utilizado:

```python
CORS_ALLOW_ALL_ORIGINS = True
```

⚠️ Em produção, o ideal é restringir as origens permitidas.

---

## 📌 Melhorias futuras

- Autenticação de usuários
- Filtros (tarefas concluídas/pendentes)
- Interface com framework (React)
- Deploy em produção

---

## 📚 Aprendizados

- Funcionamento interno de serializers
- Diferença entre ViewSet e views customizadas
- Fluxo completo de uma requisição HTTP
- Integração frontend/backend na prática
