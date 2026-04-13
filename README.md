# 📊 Bitcoin Price ETL

Pipeline ETL automatizado que extrai o preço do Bitcoin em tempo real via API, transforma os dados e os armazena em arquivo CSV com logging completo.

---

## 🚀 Funcionalidades

- **Extração** — Consulta o preço do Bitcoin via API configurável por variável de ambiente
- **Transformação** — Converte e formata o preço BRL com timestamp preciso
- **Carregamento** — Salva os dados em `historico_precos.csv` com append incremental
- **Logging** — Registra todas as etapas em `logs/projeto.log`
- **Execução contínua** — Loop automático a cada 5 segundos

---

## 🗂️ Estrutura do Projeto

```
Projeto/
├── data/
│   └── historico_precos.csv   # Histórico de preços coletados
├── logs/
│   └── projeto.log            # Logs de execução
├── .env                       # Variáveis de ambiente (não versionar)
├── .gitignore
└── Projeto.py                 # Script principal
```

---

## ⚙️ Configuração

### Pré-requisitos

- Python 3.8+
- pip

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio

# Instale as dependências
pip install requests pandas python-dotenv
```

### Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
API_URL=https://sua-api-de-precos.com/endpoint
NOME_ARQUIVO=historico_precos.csv
```

> ⚠️ **Nunca versione o arquivo `.env`** — ele já está incluído no `.gitignore`.

---

## ▶️ Como Usar

```bash
python Projeto.py
```

O script irá executar continuamente, coletando o preço do Bitcoin a cada 5 segundos e salvando em `data/historico_precos.csv`.

Para interromper, pressione `Ctrl + C`.

---

## 📄 Formato dos Dados

O arquivo CSV gerado contém as seguintes colunas:

| Coluna      | Descrição                          |
|-------------|-------------------------------------|
| `moeda`     | Nome da moeda (Bitcoin)             |
| `preco_brl` | Preço de compra (bid) em BRL        |
| `data`      | Data e hora da consulta (timestamp) |

**Exemplo:**

```
moeda,preco_brl,data
Bitcoin,320450.12,2024-05-01 14:32:10
Bitcoin,320512.87,2024-05-01 14:32:15
```

---

## 🪵 Logs

Os logs são salvos em `logs/projeto.log` com o formato:

```
2024-05-01 14:32:10 - INFO - Extraindo dados da API...
2024-05-01 14:32:11 - INFO - Dados extraidos com sucesso!
2024-05-01 14:32:11 - INFO - Limpando e transformando...
2024-05-01 14:32:12 - INFO - Transformacao concluida!
2024-05-01 14:32:12 - INFO - Salvando em Arquivo.cvs...
2024-05-01 14:32:13 - INFO - Dados salvos com sucesso!
```

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/)
- [Requests](https://docs.python-requests.org/) — Requisições HTTP
- [Pandas](https://pandas.pydata.org/) — Manipulação e exportação de dados
- [python-dotenv](https://pypi.org/project/python-dotenv/) — Gerenciamento de variáveis de ambiente
