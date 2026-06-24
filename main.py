import os
import requests
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

zapi_instance = os.getenv("ZAPI_INSTANCE_ID")
zapi_token = os.getenv("ZAPI_TOKEN")
zapi_client_token = os.getenv("ZAPI_CLIENT_TOKEN")


supabase = create_client(url, key)

print("Conectado ao Supabase!")


def enviar_mensagem(nome, telefone):
    telefone_limpo = (
        telefone
        .replace("(", "")
        .replace(")", "")
        .replace("-", "")
        .replace(" ", "")
    )

    if not telefone_limpo.startswith("55"):
        telefone_limpo = "55" + telefone_limpo

    mensagem = f"Olá, {nome} tudo bem com você?"

    url_api = (
        f"https://api.z-api.io/instances/{zapi_instance}"
        f"/token/{zapi_token}/send-text"
    )

    payload = {
        "phone": telefone_limpo,
        "message": mensagem
    }

    headers = {
        "Client-Token": zapi_client_token
    }

    resposta = requests.post(
        url_api,
        json=payload,
        headers=headers
    )

    if resposta.status_code == 200:
        print(f"Mensagem enviada para {nome}")
    else:
        print(f"Erro ao enviar mensagem para {nome}")
        print(resposta.text)

    print("Status:", resposta.status_code)


response = supabase.table("contacts").select("*").execute()


print("\nContatos encontrados:")
print(len(response.data))


for contato in response.data[:3]:
    nome = contato["Nome"]
    telefone = contato["Telefone"]

    enviar_mensagem(nome, telefone)