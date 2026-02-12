::: {align="center"}
# 🚀 Kits de Comandos 

💻 Front-End • ⚙️ Back-End • 🧠 Iniciantes • 🏗️ Full Stack • 📁 Powershell\

------------------------------------------------------------------------

# 🖥️ 📁 COMANDOS ÚTEIS -- POWERSHELL

## 📂 Criar arquivos

``` powershell
New-Item -Path arquivo.txt -ItemType File
```

### Criar vários arquivos

``` powershell
New-Item -Name "index.html","style.css","script.js" -ItemType File
```

------------------------------------------------------------------------

## 📁 Criar pasta

``` powershell
New-Item -Path pasta -ItemType Directory
```

### Ou versão curta

``` powershell
mkdir pasta
```

------------------------------------------------------------------------

## 📂 Entrar em pasta

``` powershell
cd nomeDaPasta
```

### Voltar

``` powershell
cd ..
```

------------------------------------------------------------------------

## 📄 Listar arquivos

``` powershell
ls
```

### Ou

``` powershell
Get-ChildItem
```

------------------------------------------------------------------------

## 🗑️ Deletar arquivo

``` powershell
Remove-Item arquivo.txt
```

### Deletar pasta

``` powershell
Remove-Item pasta -Recurse
```

------------------------------------------------------------------------

## 🧹 Limpar terminal

``` powershell
cls
```

------------------------------------------------------------------------

# 🌐 ⚙️ COMANDOS NODE.JS

## 🚀 Iniciar projeto

``` bash
npm init -y
```

## 📦 Instalar pacote

``` bash
npm install nome-do-pacote
```

## 🛠️ Instalar como dependência de desenvolvimento

``` bash
npm install nome --save-dev
```

## ▶️ Rodar projeto

``` bash
npm run dev
```

------------------------------------------------------------------------

# ⚛️ COMANDOS VITE (React Moderno)

## ✨ Criar projeto

``` bash
npm create vite@latest
```

## 📦 Instalar dependências

``` bash
npm install
```

## ▶️ Rodar

``` bash
npm run dev
```

## 🏗️ Build

``` bash
npm run build
```

------------------------------------------------------------------------

# 🐙 COMANDOS GIT ESSENCIAIS

## 🔹 Iniciar repositório

``` bash
git init
```

## ➕ Adicionar tudo

``` bash
git add .
```

## 💾 Commit

``` bash
git commit -m "mensagem"
```

## 🔗 Conectar ao GitHub

``` bash
git remote add origin URL
```

## 🚀 Enviar

``` bash
git push -u origin main
```

## 📊 Ver status

``` bash
git status
```

------------------------------------------------------------------------

# 🧠 DICA PROFISSIONAL (ALIAS)

``` powershell
Set-Alias ni New-Item
```

Depois basta usar:

``` powershell
ni teste.txt -ItemType File
```
------------------------------------------------------------------------

## 🔥 Front-End Developer Kit

### 📁 Estrutura HTML/CSS/JS

``` powershell
mkdir projeto-frontend
cd projeto-frontend
mkdir css js img
New-Item index.html -ItemType File
New-Item css/style.css -ItemType File
New-Item js/script.js -ItemType File
code .
```

### ⚛️ Criar Projeto React (Vite)

``` bash
npm create vite@latest meu-app
cd meu-app
npm install
npm run dev
```

### 🎨 Estilização

``` bash
npm install bootstrap
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p
```

### 📦 Dependências Comuns

``` bash
npm install axios react-router-dom
```

------------------------------------------------------------------------

## ⚙️ Back-End Node.js Kit

### 🟢 Criar Projeto

``` bash
mkdir backend
cd backend
npm init -y
```

### 📦 Instalar Pacotes Essenciais

``` bash
npm install express cors
npm install mysql2
npm install bcrypt jsonwebtoken dotenv
npm install nodemon --save-dev
```

### 🌍 Servidor Base

``` javascript
const express = require('express');
const app = express();

app.use(express.json());

app.get('/', (req, res) => {
  res.send('Servidor rodando 🚀');
});

app.listen(3000, () => console.log('Servidor na porta 3000'));
```

Rodar com:

``` bash
npx nodemon index.js
```

------------------------------------------------------------------------

## 🧠 Kit para Estudantes Iniciantes

### 📂 Terminal Básico

``` powershell
ls
cd pasta
cd ..
mkdir nome
cls
```

### 🟢 Executar Arquivos

``` bash
python arquivo.py
node arquivo.js
```

### 🐙 Git Essencial

``` bash
git init
git add .
git commit -m "primeiro commit"
git status
```

------------------------------------------------------------------------

## 🏗️ Projeto Full Stack em 1 Minuto

``` powershell
mkdir fullstack-app
cd fullstack-app

# Frontend
npm create vite@latest frontend
cd frontend
npm install
cd ..

# Backend
mkdir backend
cd backend
npm init -y
npm install express cors
cd ..

code .
```

### 🚀 Executar

Frontend:

``` bash
cd frontend
npm run dev
```

Backend:

``` bash
cd backend
node index.js
```

------------------------------------------------------------------------

## 💎 Estrutura Web Automática (One-Liner)

``` powershell
mkdir projeto && cd projeto && mkdir css js img && ni index.html -ItemType File && ni css/style.css -ItemType File && ni js/script.js -ItemType File && code .
```

------------------------------------------------------------------------

::: {align="center"}
### ⭐ Se este material te ajudou, considere dar uma estrela no repositório!

:::
