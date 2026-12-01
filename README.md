# santander-ciberseguranca-ransom-keylogger

# 🛡️ Simulação Educacional de Ransomware e Keylogger em Python

> **Projeto prático desenvolvido para o Bootcamp Santander - Cibersegurança do Zero à Prática na [DIO (Digital Innovation One)](https://dio.me).**

---

## ⚠️ Aviso Legal e Propósito Educacional

Este repositório contém scripts **estritamente didáticos**, desenvolvidos e executados exclusivamente em ambiente de laboratório controlado e isolado, como parte dos desafios práticos do **Bootcamp de Cibersegurança do Santander na DIO**.

O objetivo deste projeto é compreender o funcionamento interno de ameaças comuns (criptografia maliciosa de arquivos e captura/exfiltração de eventos de teclado) para capacitar a **análise defensiva, detecção e mitigação** desses vetores de ataque. **Nunca execute este código fora de um ambiente de testes autorizado.**

---

## 📁 Estrutura do Repositório

```text
├── Ransom/
│   ├── ransomware_sim.py      # Simulador didático de criptografia (Fernet/AES)
│   └── descriptografa.py      # Script de reversão e restauração dos arquivos
└── keylogger_exfil.py         # Simulador didático de captura de teclas e envio SMTP
```

*(Observação: caso mantenha os arquivos com extensão `.txt`, renomeie-os para `.py` antes da execução em laboratório.)*

---

## ⚙️ Pré-requisitos do Laboratório

* **Python 3.10+**
* Ambiente isolado (Máquina Virtual ou pasta dedicada de testes)
* Bibliotecas Python necessárias:
  ```bash
  pip install cryptography pynput
  ```

---

## 🔐 Módulo 1: Simulação de Ransomware e Descriptografia (`Ransom/`)

Os scripts deste módulo demonstram como um ransomware utiliza criptografia simétrica para bloquear arquivos e como a posse da chave permite a recuperação integral dos dados.

### 1. Criptografia Simulada (`ransomware_sim.py`)
* **Biblioteca principal:** `cryptography.fernet` (implementação baseada em AES-128).
* **Trava de segurança do laboratório:** Atua **somente** sobre a pasta especificada via argumento `--pasta` (padrão: `./arquivos_teste`), evitando impacto no restante do sistema.
* **Funcionamento:**
  1. Gera uma chave criptográfica única com `Fernet.generate_key()` e a salva em `chave.key` (ou no caminho passado em `--chave`).
  2. Percorre recursivamente a pasta alvo (`rglob("*")`), ignorando a própria chave, a nota de instruções e arquivos já marcados com `.locked`.
  3. Criptografa cada arquivo, salva com a extensão `.locked` e remove o arquivo original.
  4. Cria o arquivo `LEIA-ME.txt` dentro da pasta simulando uma nota de resgate didática.

**Uso em laboratório:**
```bash
# Crie uma pasta de teste com arquivos fictícios antes de rodar
mkdir arquivos_teste
echo "documento de exemplo" > arquivos_teste/teste.txt

# Execute a criptografia simulada
python ransomware_sim.py --pasta arquivos_teste --chave chave.key
```

### 2. Restauração dos Arquivos (`descriptografa.py`)
* **Funcionamento:**
  1. Lê a chave gerada anteriormente (`chave.key`).
  2. Localiza todos os arquivos `*.locked` dentro da pasta alvo.
  3. Descriptografa o conteúdo usando `Fernet.decrypt()` (tratando erros de chave inválida com `InvalidToken`).
  4. Restaura o nome original removendo o sufixo `.locked`, remove o arquivo criptografado e exclui a nota `LEIA-ME.txt`.

**Uso em laboratório:**
```bash
python descriptografa.py --pasta arquivos_teste --chave chave.key
```

---

## ⌨️ Módulo 2: Simulação de Keylogger e Exfiltração (`keylogger_exfil.py`)

Este script ilustra como aplicações em espaço de usuário conseguem interceptar eventos de teclado e automatizar o envio de registros em segundo plano.

### Funcionamento Técnico
* **Captura de eventos:** Utiliza `pynput.keyboard.Listener` para registrar caracteres digitados (`key.char`) e teclas especiais formatadas entre colchetes (ex.: `[space]`, `[enter]`).
* **Controle de concorrência:** Armazena as teclas em um buffer em memória protegido por `threading.Lock()` para evitar conflitos de leitura/escrita.
* **Envio periódico em lote:** Uma thread em segundo plano (`daemon=True`) descarrega o buffer a cada `INTERVALO_ENVIO` segundos (padrão: `60s`), grava localmente em `keylog.txt` e realiza o envio via `smtplib.SMTP_SSL` (`smtp.gmail.com`, porta `465`).
* **Encerramento seguro:** Ao pressionar a tecla **`ESC`**, o script descarrega o conteúdo restante e encerra o listener imediatamente.
* **Configuração via variável de ambiente:** A senha de app é lida de forma segura pela variável `SENHA_APP`, evitando expor credenciais no código-fonte.

**Uso em laboratório:**
```bash
# Defina a variável de ambiente na sessão de testes
export SENHA_APP="sua_senha_de_app_de_teste"

# Execute o simulador (pressione ESC para encerrar)
python keylogger_exfil.py
```

---

## 🛡️ Estratégias de Defesa e Mitigação

Compreender esses mecanismos reforça a importância de controles de segurança em camadas:

### Contra Ransomware
1. **Backups Imutáveis e Offline (Regra 3-2-1):** Manter cópias de segurança isoladas da rede impede a perda de dados sem depender de recuperação de chaves.
2. **Princípio do Menor Privilégio:** Restringir permissões de escrita e exclusão em pastas críticas reduz o alcance de processos não autorizados.
3. **EDR / Antivírus Comportamental:** Monitorar alterações em massa de arquivos, renomeações rápidas em lote e criação suspeita de arquivos de instrução.

### Contra Keyloggers e Exfiltração
1. **Autenticação Multifator (MFA/2FA):** Impede que senhas eventualmente capturadas sejam suficientes para invadir contas.
2. **Controle de Egresso e Firewall / DLP:** Monitorar e restringir conexões de saída não autorizadas para portas SMTP (`465`, `587`) a partir de estações de trabalho comuns.
3. **Gerenciadores de Senhas e Preenchimento Automático:** Reduzem a exposição de senhas digitadas manualmente no teclado.
4. **Hardening de Endpoints:** Bloquear a execução de scripts não assinados e monitorar processos que registram *hooks* globais de teclado.

---

## 📚 Referências
* [DIO — Digital Innovation One](https://dio.me)
* [Documentação Oficial — Biblioteca `cryptography` (Fernet)](https://cryptography.io/en/latest/fernet/)
* [Documentação Oficial — Biblioteca `pynput`](https://pynput.readthedocs.io/)
* [Documentação Oficial — Python `smtplib`](https://docs.python.org/3/library/smtplib.html)
