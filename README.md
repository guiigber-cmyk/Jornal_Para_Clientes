# 📰 Projeto Automação: Jornal para Clientes

Sistema de envio automatizado de mensagens via WhatsApp para clientes cadastrados, desenvolvido em Python.

---

## 📋 Visão Geral

O projeto simula um sistema de newsletter via WhatsApp, composto por duas frentes principais: uma tela de cadastro voltada ao cliente e um painel administrativo para gerenciamento e envio de mensagens.

---

## 🖥️ Telas

### 1. Tela de Cadastro de Clientes (`frontend.py`)
Simula uma interface que rodaria na nuvem, onde o cliente acessa um link e insere seus dados para receber as mensagens.

**Funcionalidades:**
- Campo para inserção de nome
- Campo para inserção de número de telefone
- Validação de campos obrigatórios
- Validação de formato do número (adiciona `+55` automaticamente se necessário)
- Verificação de número já cadastrado (evita duplicatas)
- Armazenamento dos dados no banco de dados SQLite

---

### 2. Painel Administrativo (`frontend-digitar-mensagem.py`)
Interface exclusiva para o administrador, onde é possível redigir e disparar a mensagem para todos os clientes cadastrados.

**Funcionalidades:**
- Campo para digitação da mensagem personalizada
- Suporte à variável `fulano`, substituída automaticamente pelo nome de cada cliente no momento do envio
- Botão para salvar a mensagem no banco de dados
- Botão para disparar o envio via WhatsApp para todos os clientes

---

## ⚙️ Backend (`backend.py`)

Camada responsável pela lógica de negócio do sistema.

**Funcionalidades:**
- Validação dos dados recebidos do frontend
- Comunicação com o banco de dados para cadastro e consulta de clientes
- Armazenamento e atualização da mensagem universal
- Acionamento da automação de envio

---

## 🗄️ Banco de Dados (`db.py`)

Banco de dados SQLite com duas tabelas:

### Tabela `clientes`
| Coluna | Tipo | Descrição |
|---|---|---|
| name | VARCHAR(20) | Nome do cliente |
| number | VARCHAR(50) | Número de telefone (único) |

### Tabela `mensagem`
| Coluna | Tipo | Descrição |
|---|---|---|
| msg | TEXT | Mensagem universal a ser enviada |

---

## 🤖 Automação WhatsApp (`automacao_whatsapp.py`)

Script de automação desenvolvido com Selenium que realiza o envio das mensagens.

**Funcionamento:**
1. Abre o navegador Chrome e acessa o WhatsApp Web
2. Aguarda o carregamento completo da interface
3. Lê todos os clientes cadastrados no banco de dados
4. Para cada cliente, gera um link personalizado com o número e a mensagem
5. Substitui a variável `fulano` pelo nome real do cliente
6. Aguarda o campo de texto ser preenchido antes de clicar em enviar
7. Pula automaticamente contatos inválidos e segue para o próximo

---

## 🛠️ Tecnologias Utilizadas

- **Python** — linguagem principal
- **CustomTkinter** — interface gráfica moderna
- **SQLite3** — banco de dados local
- **Pandas** — leitura e manipulação dos dados do banco
- **Selenium** — automação do navegador
- **urllib** — formatação da mensagem para URL

---

## 📁 Estrutura do Projeto

```
projeto_automacao/
├── BackEnd/
│   └── backend.py
├── DataBase/
│   └── db.py
├── AutomacaoWhatsApp/
│   └── automacao_whatsapp.py
├── Arquivos/
│   └── vivi.png
├── frontend-digitar-mensagem.py
├── frontend.py
└── .gitignore
```

---

## ▶️ Como Usar

1. Execute `frontend.py` para cadastrar clientes
2. Execute `frontend-digitar-mensagem.py` para acessar o painel administrativo
3. Digite a mensagem desejada e clique em **Salvar**
4. Clique em **Enviar** para disparar as mensagens via WhatsApp
5. Escaneie o QR Code do WhatsApp Web na primeira execução
