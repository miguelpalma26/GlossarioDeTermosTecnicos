# 📚 Anotaí — Seu Glossário Pessoal Inteligente

> **Grife o que importa. Organize seu próprio dicionário de ideias com a ajuda do Dewey!**

O **Anotaí** é uma aplicação desktop desenvolvida em **Python** com o framework **Flet** e banco de dados **MySQL**, projetada para ajudar estudantes, desenvolvedores e profissionais a registrar, categorizar e consultar termos, conceitos e definições técnicas de forma rápida, visual e intuitiva.

---

## 🤖 Conheça o Dewey

Para tornar a experiência de aprendizado mais leve e acolhedora, o **Anotaí** conta com o **Dewey**, um robô bibliotecário retrô com corpo de gaveteiro de fichas que guia o usuário em cada etapa do sistema:

* **`dewey_oi.png`** — Dá as boas-vindas na tela inicial e convida o usuário a iniciar seu acervo[cite: 10, 14].
* **`dewey_lapis.png`** — Acompanha o cadastro de novos termos e definições com seu lápis gigante[cite: 10, 15].
* **`dewey_lupa.png`** — Auxilia na visualização, revisão e filtragem dos conceitos salvos[cite: 10, 16].
* **`dewey_procura.png`** — Representa a busca instantânea em tempo real a cada letra digitada[cite: 10].

---

## ✨ Funcionalidades Principais

* **Autenticação de Usuários:** Tela de login (`login_usuario_view.py`) e criação de conta (`cadastro_usuario_view.py`) para manter o acervo individualizado[cite: 10, 12, 13].
* **Cadastro de Termos:** Adição rápida de palavras/expressões, definições personalizadas e associação a categorias[cite: 15].
* **Visualização e Gestão do Acervo:** Listagem organizada em tabela/cards com identificação de ID, termo, definição, categoria e opção de exclusão[cite: 16].
* **Busca Instantânea (Tempo Real):** Filtragem dinâmica que exibe os resultados correspondentes conforme o usuário digita as primeiras letras.
* **Identidade Visual Consistente:** Paleta baseada em **Verde-Petróleo (`#112A30` / `#1A535C`)** e **Amarelo Marca-Texto (`#FACC15` / `#FEF9C3`)**, com barra de navegação inferior (`NavigationBar`) e feedback visual via `SnackBar`[cite: 12, 14, 15, 16].

---

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.x
* **Interface Gráfica (UI):** [Flet](https://flet.dev/)
* **Banco de Dados:** MySQL / MySQL Workbench
* **Conector MySQL:** `mysql-connector-python` (conforme `requirements.txt`)[cite: 10]
* **Arquitetura:** Padrão **MVC** (*Model - View - Database*)[cite: 10]

---

## 📂 Estrutura do Projeto

```text
GLOSSARIODETERMOSTECNICOS/
├── documents/
│   └── DER_glossariodetermostecnicos...   # Diagrama Entidade-Relacionamento do banco
├── img/
│   ├── dewey_lapis.png                    # Mascote na aba de cadastro
│   ├── dewey_lupa.png                     # Mascote na aba de visualização
│   ├── dewey_oi.png                       # Mascote na tela de boas-vindas
│   ├── dewey_procura.png                  # Mascote na aba de busca
│   ├── dewey.png                          # Mascote padrão
│   └── logo_app.png                       # Logo oficial do Anotaí
├── migrate/
│   ├── glossario_c_d_d_exemplos.sql       # Script SQL com dados de exemplo
│   └── glossariodetermostecnicos.sql      # Script SQL de criação do banco e tabelas
├── src/
│   ├── database/
│   │   └── conexao.py                     # Configuração e conexão com o MySQL
│   ├── models/
│   │   ├── termos_model.py                # Regras de negócio e queries de termos
│   │   └── usuario_model.py               # Regras de negócio e queries de usuários
│   └── view/
│       ├── buscar_termos_view.py          # Tela de busca em tempo real
│       ├── cadastrar_termo_view.py        # Tela de cadastro de termos
│       ├── cadastro_usuario_view.py       # Tela de registro de novo usuário
│       ├── login_usuario_view.py          # Tela de autenticação
│       ├── principal_view.py              # Tela inicial (boas-vindas) e navegação
│       └── visualizar_termos_view.py      # Tela de listagem e exclusão de termos
├── main.py                                # Ponto de entrada da aplicação Flet
├── requirements.txt                       # Dependências do projeto
└── README.md                              # Documentação do projeto
```[cite: 10]

```
---

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos
* **Python 3.10+** instalado
* **MySQL Server** e **MySQL Workbench** ativos

### 2. Clonar o repositório e instalar dependências

```
# Acesse a pasta do projeto
cd GLOSSARIODETERMOSTECNICOS

# Crie e ative um ambiente virtual (opcional, mas recomendado)
python -m venv venv
venv\Scripts\activate  # Windows

# Instale as bibliotecas necessárias
pip install -r requirements.txt

```

### 3. Configurar o Banco de Dados (MySQL Workbench)
1. Abra o **MySQL Workbench** e conecte-se à sua instância local.
2. Abra e execute o script `migrate/glossariodetermostecnicos.sql` para criar o schema e as tabelas[cite: 10].
3. *(Opcional)* Execute o script `migrate/glossario_c_d_d_exemplos.sql` para popular o banco com termos de exemplo.
4. Verifique e ajuste as credenciais (`host`, `user`, `password`, `database`) no arquivo `src/database/conexao.py`.

### 4. Iniciar o Anotaí
```bash
python main.py
```

---

## 🎨 Identidade Visual

| Elemento | Cor / Hex | Uso no App |
| :--- | :--- | :--- |
| **Primária (Petróleo)** | `#1A535C` / `#112A30` | Botões principais, títulos e estrutura da logo |
| **Destaque (Marca-Texto)** | `#FACC15` / `#FEF9C3` | Grifo nos títulos, ícones ativos e indicadores |
| **Fundo Principal** | `#F8F9FA` / `#FFFFFF` | Fundo das telas e cards centrais |

```