# Filmes_Series 🎬📺

## 📖 Descrição
O **Filmes_Series** é um sistema Full-Stack para gerenciar filmes, séries, temporadas e episódios.  
O backend usa **Django + Django REST Framework** integrado ao **MySQL**, enquanto o frontend é feito em **React**, consumindo a API via **Axios**.  
Possui autenticação via **JWT**, CRUD completo para todas as entidades e uma interface simples para interação do usuário.

---

## 🚀 Funcionalidades
- Login e registro de usuários com JWT
- CRUD de Séries, Temporadas e Episódios
- Integração total entre Frontend, Backend e Banco de Dados
- Documentação detalhada da API
- Interface simples e responsiva

---

## 🛠 Tecnologias Utilizadas
### Backend:
- Django
- Django REST Framework
- MySQL
- JWT para autenticação
- CORS Headers

### Frontend:
- React
- Axios
- Bootstrap / TailwindCSS (opcional)

---

## 📂 Estrutura do Projeto
filmes_series/
│── backend/
│ ├── core/ # Configurações Django
│ ├── series/ # App principal (models, views, serializers)
│ ├── users/ # App de usuários e autenticação
│ └── manage.py
│
│── frontend/
│ ├── src/ # Componentes React
│ ├── public/
│ └── package.json
│
│── docs/
│ └── projeto_series.md
│
└── README.md

yaml
Copiar código

---

## ⚙️ Configuração e Instalação
### 1️⃣ Clonar o Repositório
```bash
git clone https://github.com/seu-usuario/filmes_series.git
cd filmes_series
2️⃣ Backend (Django)
bash
Copiar código
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
3️⃣ Frontend (React)
bash
Copiar código
cd frontend
npm install
npm start
📡 Endpoints Principais
Método	Endpoint	Descrição
POST	/api/token/	Login e geração do JWT
GET	/series/	Listar todas as séries
POST	/series/	Criar nova série
GET	/series/{id}/	Detalhes de uma série
PUT	/series/{id}/	Atualizar uma série
DELETE	/series/{id}/	Excluir uma série

👨‍💻 Autor
Desenvolvido por Elvis Marcelo Pereira de Souza
LinkedIn | GitHub

📜 Licença
Este projeto está sob a licença MIT.
Sinta-se livre para usar, modificar e distribuir.

yaml
Copiar código

💌 Contato Elvis Marcelo pereira de souza

E-mail: 📧 elvishootsrockreggae@hotmail.com - djpetrelli239@gmail.com

GitHub: 🔗 https://github.com/domelvis

LinkedIn: 🔗 https://www.linkedin.com/in/elvis-marcelo-pereira-de-souza-1690bb259/

Feito com ❤️ por Dom Elvis.
💌 Contato Elvis Marcelo pereira de souza

E-mail: 📧 elvishootsrockreggae@hotmail.com - djpetrelli239@gmail.com

GitHub: 🔗 https://github.com/domelvis

LinkedIn: 🔗 https://www.linkedin.com/in/elvis-marcelo-pereira-de-souza-1690bb259/

Feito com ❤️ por Dom Elvis.
