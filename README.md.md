# 🔒 PassVault - Gerenciador de Senhas CLI

Um cofre de senhas seguro e leve via linha de comando desenvolvido em Python, focado em práticas de criptografia simétrica e segurança da informação.

## 🚀 Funcionalidades
- **Criptografia Forte:** Utiliza o algoritmo **AES-128 / Fernet** e derivação de chaves via **PBKDF2HMAC** com SHA-256.
- **Gerador de Senhas:** Cria senhas aleatórias e seguras com letras, números e símbolos.
- **Armazenamento Local:** As senhas ficam criptografadas em um arquivo local em formato JSON.

## 🛠️ Tecnologias Utilizadas
- Python 3
- Biblioteca `cryptography`

## ⚙️ Como Executar

1. Clone este repositório:
   ```bash
   git clone [https://github.com/seu-usuario/passvault.git](https://github.com/seu-usuario/passvault.git)
   cd passvault
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute a aplicação:
   ```bash
   python main.py
   ```