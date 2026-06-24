
# Desafio b2bflow - Integração Python + Supabase + Z-API

Projeto desenvolvido como desafio técnico para estágio em Desenvolvimento Python.

A aplicação busca contatos armazenados no Supabase, personaliza mensagens utilizando o nome do contato e realiza o envio automático via WhatsApp através da API da Z-API.

## Tecnologias utilizadas

- Python
- Supabase
- Z-API
- Requests
- python-dotenv

## Funcionamento

O fluxo da aplicação:

1. Conecta ao banco de dados Supabase;
2. Busca os contatos cadastrados na tabela `contacts`;
3. Formata o número de telefone para o padrão internacional;
4. Cria uma mensagem personalizada utilizando o nome do contato;
5. Envia a mensagem através da API da Z-API.

Exemplo de mensagem enviada:

"Olá, Priscila Sabino tudo bem com você?"

## Configuração do projeto

Clone o repositório:

```bash
git clone https://github.com/PriscilaMSabino/desafio-b2bflow.git
```

Entre na pasta do projeto:

```bash
cd desafio-b2bflow
```

Crie e ative o ambiente virtual:

Linux:

```bash
python -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração das variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SUPABASE_URL=sua_url_supabase
SUPABASE_KEY=sua_chave_supabase

ZAPI_INSTANCE_ID=sua_instance_id
ZAPI_TOKEN=seu_token
ZAPI_CLIENT_TOKEN=seu_client_token
```

## Estrutura do projeto

```text
desafio-b2bflow/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── venv/
```

## Executando o projeto

Com o ambiente virtual ativado:

```bash
python main.py
```

A aplicação irá:

- conectar ao Supabase;
- buscar contatos cadastrados;
- criar mensagens personalizadas;
- enviar mensagens via WhatsApp utilizando a API da Z-API.

## Observações

As credenciais da aplicação são armazenadas através de variáveis de ambiente e protegidas pelo arquivo `.gitignore`.

O envio foi realizado com os contatos cadastrados na tabela `contacts` para validação da integração.
