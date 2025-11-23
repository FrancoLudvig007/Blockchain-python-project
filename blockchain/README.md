# 🪙 PyCoin Blockchain - Sistema Completo

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Sistema completo de blockchain descentralizado com mineração PoW, rede P2P e interface gráfica.

## 🌟 Características

### Blockchain
- ✅ Blockchain completa com validação de blocos
- ✅ Consenso Proof of Work (PoW)
- ✅ Criptografia SHA-256 nativa
- ✅ Persistência com SQLite3

### Coin (PyCOIN - PYC)
- 💰 Total Supply: 21.000.000 PYC
- 🔢 8 casas decimais
- ⛏️ Recompensa inicial: 50 PYC por bloco
- 📉 Halving a cada 210.000 blocos
- ⏱️ Tempo por bloco: ~10 minutos
- 📊 Ajuste automático de dificuldade

### Mineração
- ⚡ Minerador integrado
- 🔄 Halving automático (recompensa / 2 a cada 210k blocos)
- 📈 Dificuldade dobra a cada halving
- ⏳ Aproximadamente 140 anos para minerar o último bloco

### Wallet
- 🔐 Seed phrase de 12 palavras (BIP39)
- 🔑 Par de chaves pública/privada (ECDSA)
- 💼 Gerenciamento completo de saldo
- 📤 Envio de transações

### Rede P2P
- 🌐 Rede P2P real e funcional
- 🔄 Sincronização automática de blocos
- 📡 Broadcast de transações e blocos
- 👥 Fácil configuração de peers

### Interface Gráfica
- 🖥️ Interface moderna com CustomTkinter
- 📊 Dashboard de mineração em tempo real
- 💰 Gerenciador de wallet integrado
- 🔍 Block Explorer para visualizar transações

## 📋 Requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

## 🚀 Instalação

### 1. Clone ou baixe o projeto

Coloque todos os arquivos na mesma pasta (raiz do projeto).

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Execute o sistema

```bash
python main.py
```

## 📁 Estrutura do Projeto

```
pycoin/
│
├── main.py              # Arquivo principal
├── blockchain.py        # Lógica da blockchain
├── block.py             # Classe do bloco
├── transaction.py       # Classe de transação
├── wallet.py            # Gerenciador de carteiras
├── miner.py             # Sistema de mineração
├── p2p_node.py          # Rede P2P
├── database.py          # Persistência SQLite
├── gui.py               # Interface gráfica
├── requirements.txt     # Dependências
├── README.md            # Este arquivo
└── pycoin.db            # Banco de dados (criado automaticamente)
```

## 🎮 Como Usar

### Primeira Vez

1. **Execute o programa:**
   ```bash
   python main.py
   ```

2. **Crie uma wallet:**
   - Clique em "Gerar Nova Seed"
   - **IMPORTANTE:** Anote as 12 palavras em local seguro!
   - Clique em "Restaurar Wallet"

3. **Tela Principal:**
   - Você verá seu saldo (inicialmente 0 PYC)
   - Estatísticas da rede
   - Botões de controle

### Mineração

1. **Iniciar Mineração:**
   - Clique em "⛏️ Start Mining"
   - A mineração começará automaticamente
   - Acompanhe no terminal/CMD as mensagens

2. **Recompensas:**
   - A cada ~10 minutos, um bloco é minerado
   - Você recebe a recompensa + taxas das transações
   - O saldo é atualizado automaticamente

3. **Parar Mineração:**
   - Clique em "⏹️ Stop Mining"

### Wallet

1. **Visualizar Wallet:**
   - Clique em "💰 Wallet"
   - Veja seu saldo atual
   - Copie seu endereço público

2. **Ver Seed/Private Key:**
   - Clique em "Mostrar/Ocultar Seed"
   - **ATENÇÃO:** Nunca compartilhe sua seed ou private key!

3. **Enviar PYC:**
   - Digite o endereço de destino
   - Digite a quantidade
   - Clique em "Enviar"
   - A transação será transmitida pela rede

### Block Explorer

1. **Visualizar Blocos:**
   - Clique em "📊 Block Explorer"
   - Veja os últimos 20 blocos minerados
   - Informações de hash, transações, timestamp

## 🌐 Rede P2P

### Configuração Básica

O node P2P inicia automaticamente na porta **8333**.

### Conectar a Outros Peers

Para criar uma rede com amigos:

1. **Certifique-se que a porta 8333 está aberta** no firewall
2. **Compartilhe seu IP público** com amigos
3. **No código**, adicione peers manualmente:

```python
# Em main.py, após inicializar p2p_node:
p2p_node.connect_to_peer('IP_DO_AMIGO', 8333)
```

### Distribuir para Amigos

1. **Empacote o projeto** completo
2. **Compartilhe** todos os arquivos .py e requirements.txt
3. **Instrua** para instalar dependências e executar main.py
4. **Configure** peers para se conectarem

## 🔧 Configurações Avançadas

### Alterar Porta P2P

No `main.py`, linha do P2PNode:

```python
p2p_node = P2PNode(host='0.0.0.0', port=8333, blockchain=blockchain)
```

### Alterar Parâmetros da Coin

No `blockchain.py`, altere as constantes:

```python
TOTAL_SUPPLY = 21_000_000_00000000  # Total de coins
INITIAL_REWARD = 50_00000000         # Recompensa inicial
HALVING_INTERVAL = 210_000            # Blocos até halving
TARGET_BLOCK_TIME = 600               # Segundos por bloco
```

## 📊 Informações Técnicas

### Halving Schedule

| Era | Blocos | Recompensa | Coins Emitidos | % Total |
|-----|--------|------------|----------------|---------|
| 0   | 0-210k | 50 PYC     | 10.5M PYC      | 50%     |
| 1   | 210k-420k | 25 PYC  | 5.25M PYC      | 75%     |
| 2   | 420k-630k | 12.5 PYC| 2.625M PYC     | 87.5%   |
| ... | ...    | ...        | ...            | ...     |

### Tempo Estimado

- **Blocos por dia:** ~144 (assumindo 10min/bloco)
- **Primeira halving:** ~1.458 dias (~4 anos)
- **Emissão total:** ~140 anos

### Ajuste de Dificuldade

- A cada 2.016 blocos (~2 semanas)
- Aumenta se blocos muito rápidos
- Diminui se blocos muito lentos

## 🛡️ Segurança

### Boas Práticas

1. ✅ **NUNCA** compartilhe sua seed phrase ou private key
2. ✅ **SEMPRE** faça backup da seed phrase
3. ✅ Use senhas fortes para proteger backups
4. ✅ Verifique endereços antes de enviar transações
5. ✅ Mantenha seu sistema operacional atualizado

### Avisos

⚠️ Este é um projeto educacional/demonstrativo
⚠️ Não use em produção sem auditoria de segurança completa
⚠️ A seed phrase é gerada com mnemonic padrão BIP39
⚠️ As chaves são ECDSA com curva SECP256k1 (mesma do Bitcoin)

## 🐛 Solução de Problemas

### Erro ao instalar customtkinter

```bash
pip install --upgrade pip
pip install customtkinter --force-reinstall
```

### Erro "Address already in use" (Porta 8333)

Altere a porta no código ou feche o programa que está usando a porta 8333.

### Banco de dados corrompido

Delete o arquivo `pycoin.db` e reinicie o programa (perderá a blockchain).

### Mineração não inicia

Verifique se a wallet está conectada. Deve haver uma seed phrase ou private key configurada.

## 📜 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

- Reportar bugs
- Sugerir novas features
- Melhorar documentação
- Otimizar código

## 📞 Suporte

Para questões e suporte:
- Abra uma issue no repositório
- Verifique a documentação
- Consulte o código fonte

## 🎯 Roadmap Futuro

- [ ] Mining pools
- [ ] Smart contracts
- [ ] Token padrão (ERC-20 like)
- [ ] Web interface
- [ ] Mobile app
- [ ] Exchange integrada
- [ ] Multi-signature wallets
- [ ] Lightning Network

## ⭐ Agradecimentos

Projeto desenvolvido para fins educacionais e demonstração de conceitos de blockchain.

---

**Desenvolvido com ❤️ em Python**

🚀 Happy Mining! ⛏️