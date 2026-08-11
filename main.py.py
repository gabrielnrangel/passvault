import base64
import json
import os
import random
import string
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

DATA_FILE = "passwords.json"
SALT_FILE = "salt.key"

def gerar_chave(senha_mestra: str, salt: bytes) -> bytes:
    """Deriva uma chave de criptografia a partir da senha mestra usando PBKDF2."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    return base64.urlsafe_b64encode(kdf.derive(senha_mestra.encode()))

def obter_ou_criar_salt() -> bytes:
    """Gera um salt aleatório para derivação de chave e salva em arquivo se não existir."""
    if not os.path.exists(SALT_FILE):
        salt = os.urandom(16)
        with open(SALT_FILE, "wb") as f:
            f.write(salt)
        return salt
    with open(SALT_FILE, "rb") as f:
        return f.read()

def carregar_cofre() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def salvar_cofre(dados: dict):
    with open(DATA_FILE, "w") as f:
        json.dump(dados, f, indent=4)

def gerar_senha_forte(tamanho=16) -> str:
    caracteres = string.ascii_letters + string.digits + "!@#$%^&*()_+"
    return ''.join(random.choice(caracteres) for _ in range(tamanho))

def salvar_credencial(fernet: Fernet):
    servico = input("Nome do serviço/site (ex: Github, Netflix): ").strip().lower()
    usuario = input("Usuário/E-mail: ").strip()
    
    op = input("Deseja gerar uma senha aleatória forte? (s/n): ").strip().lower()
    if op == 's':
        senha = gerar_senha_forte()
        print(f"👉 Senha gerada: {senha}")
    else:
        senha = input("Digite a senha: ").strip()

    # Criptografa a senha
    senha_criptografada = fernet.encrypt(senha.encode()).decode()

    cofre = carregar_cofre()
    cofre[servico] = {
        "usuario": usuario,
        "senha": senha_criptografada
    }
    salvar_cofre(cofre)
    print(f"✅ Credencial para '{servico}' salva com sucesso!")

def buscar_credencial(fernet: Fernet):
    servico = input("Digite o nome do serviço para buscar: ").strip().lower()
    cofre = carregar_cofre()

    if servico in cofre:
        item = cofre[servico]
        try:
            senha_descriptografada = fernet.decrypt(item["senha"].encode()).decode()
            print("\n--- Credencial Encontrada ---")
            print(f"Serviço: {servico.capitalize()}")
            print(f"Usuário: {item['usuario']}")
            print(f"Senha:   {senha_descriptografada}")
            print("-----------------------------\n")
        except Exception:
            print("❌ Erro ao descriptografar! Senha mestra incorreta.")
    else:
        print("❌ Serviço não encontrado no cofre.")

def main():
    print("====================================")
    print("🔒 PassVault - Gerenciador de Senhas")
    print("====================================")
    
    senha_mestra = input("Digite sua Senha Mestra: ").strip()
    if not senha_mestra:
        print("Senha mestra não pode ser vazia.")
        return

    salt = obter_ou_criar_salt()
    chave = gerar_chave(senha_mestra, salt)
    fernet = Fernet(chave)

    while True:
        print("\nMenu:")
        print("1. Salvar nova senha")
        print("2. Buscar senha armazenada")
        print("3. Gerar apenas uma senha forte")
        print("4. Sair")
        
        opcao = input("Escolha uma opção (1-4): ").strip()
        
        if opcao == "1":
            salvar_credencial(fernet)
        elif opcao == "2":
            buscar_credencial(fernet)
        elif opcao == "3":
            print(f"\n👉 Senha forte recomendada: {gerar_senha_forte()}\n")
        elif opcao == "4":
            print("Encerrando o programa. Até logo!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()