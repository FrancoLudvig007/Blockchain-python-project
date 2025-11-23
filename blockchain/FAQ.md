# ❓ PyCoin Blockchain - FAQ & Troubleshooting

## 📚 Perguntas Frequentes

### 🚀 Instalação e Configuração

**Q: Quais são os requisitos mínimos do sistema?**
- Python 3.8 ou superior
- 100MB de espaço em disco
- 2GB de RAM (mínimo), 4GB recomendado
- Conexão com internet (para rede P2P)

**Q: Posso usar em Windows, Mac e Linux?**
- Sim! O projeto é multiplataforma e funciona em todos os sistemas operacionais principais.

**Q: Como instalo as dependências?**
```bash
pip install -r requirements.txt
```

**Q: Recebo erro ao instalar customtkinter. O que fazer?**
```bash
# Tente atualizar o pip primeiro
python -m pip install --upgrade pip

# Depois instale novamente
pip install customtkinter --force-reinstall
```

---

### 💰 Wallet e Segurança

**Q: O que é a seed phrase de 12 palavras?**
- É a chave mestra da sua wallet. Com ela você pode restaurar sua carteira em qualquer lugar.
- **NUNCA** compartilhe com ninguém!
- **SEMPRE** faça backup em local seguro (papel, não digital).

**Q: Perdi minha seed phrase. Posso recuperar?**
- Não. Se você perder a seed phrase e não tiver a private key, **perderá acesso permanente à sua wallet e fundos**.

**Q: Posso usar a mesma wallet em dois computadores?**
- Sim! Use a mesma seed phrase para restaurar a wallet em outro computador.
- ⚠️ Cuidado com sincronização de transações se usar simultaneamente.

**Q: Qual a diferença entre seed phrase e private key?**
- **Seed Phrase**: 12 palavras legíveis, mais fácil de anotar e guardar
- **Private Key**: String hexadecimal longa, deriva da seed
- Ambas dão acesso total à wallet, mas a seed é mais user-friendly.

---

### ⛏️ Mineração

**Q: Quanto tempo leva para minerar um bloco?**
- Aproximadamente 10 minutos, mas pode variar dependendo da dificuldade e poder computacional.

**Q: Quanto PYC ganho por bloco minerado?**
- Inicialmente: 50 PYC
- Após 210.000 blocos: 25 PYC
- Após 420.000 blocos: 12.5 PYC
- E assim por diante (halving)

**Q: Posso minerar em múltiplos computadores?**
- Sim! Cada computador pode rodar um node e minerar para sua wallet.
- Conecte-os via P2P para compartilhar a mesma blockchain.

**Q: A mineração consome muita energia/CPU?**
- Sim, a mineração PoW é intensiva em CPU.
- Dica: Ajuste a prioridade do processo ou mine apenas quando necessário.

**Q: Por que a dificuldade aumenta?**
- Para manter o tempo de ~10 minutos por bloco.
- Se blocos são minerados muito rápido, a dificuldade sobe.
- Se muito devagar, a dificuldade cai.

**Q: Quando acontece o halving?**
- A cada 210.000 blocos minerados.
- A recompensa cai pela metade a cada halving.
- Isso simula a escassez e controla a inflação.

---

### 🌐 Rede P2P

**Q: Como conecto a outros peers?**
```python
# No main.py, após p2p_node.start_server():
p2p_node.connect_to_peer('IP_DO_PEER', 8333)
```

**Q: Preciso abrir portas no firewall?**
- Sim, a porta 8333 (padrão) precisa estar aberta para aceitar conexões.
- Configure port forwarding no seu roteador se quiser aceitar conexões externas.

**Q: Como descubro meu IP público?**
- Acesse: https://www.whatismyip.com/
- Use este IP para que amigos se conectem a você.

**Q: A rede P2P não conecta. O que fazer?**
1. Verifique se a porta está aberta (use ferramenta como canyouseeme.org)
2. Verifique firewall do Windows/antivírus
3. Configure port forwarding no roteador
4. Use IP local (192.168.x.x) para testes na mesma rede

**Q: Posso mudar a porta P2P?**
```python
# No main.py, altere:
p2p_node = P2PNode(host='0.0.0.0', port=9999, blockchain=blockchain)
```

---

### 📊 Transações

**Q: Como envio PYC para outra pessoa?**
1. Clique em "💰 Wallet"
2. Digite o endereço público do destinatário
3. Digite a quantidade
4. Clique em "Enviar"
5. A transação será incluída no próximo bloco minerado

**Q: Quanto custa enviar uma transação?**
- Taxa padrão: 0.00001 PYC (1000 satoshis)
- Mineradores recebem as taxas como recompensa adicional

**Q: Quanto tempo leva para uma transação confirmar?**
- ~10 minutos (1 bloco)
- Para maior segurança, espere 3-6 confirmações

**Q: Posso cancelar uma transação enviada?**
- Não. Uma vez transmitida para a rede, a transação é irreversível.

---

### 🗄️ Banco de Dados

**Q: Onde ficam armazenados os blocos?**
- No arquivo `pycoin.db` (SQLite3) na pasta raiz.

**Q: Posso deletar o banco de dados?**
- Sim, mas você perderá toda a blockchain local.
- Você precisará sincronizar novamente com a rede.

**Q: Como faço backup?**
- Copie o arquivo `pycoin.db` para local seguro.
- Guarde também sua seed phrase!

**Q: O banco de dados cresce muito?**
- Sim, a cada bloco minerado o banco cresce.
- 1.000 blocos ≈ ~10-50 MB (depende das transações)
- 210.000 blocos ≈ 2-10 GB

---

### 🖥️ Interface Gráfica

**Q: A interface não abre. O que fazer?**
```bash
# Reinstale customtkinter
pip uninstall customtkinter
pip install customtkinter

# Se persistir, execute com debug:
python main.py
# Verifique erros no terminal
```

**Q: Posso usar apenas terminal/CMD sem GUI?**
- Sim, mas você precisará modificar o código para criar uma interface CLI.

**Q: Como mudo o tema da interface?**
```python
# No gui.py, altere:
ctk.set_appearance_mode("dark")  # ou "light"
ctk.set_default_color_theme("blue")  # ou "green", "dark-blue"
```

---

## 🔧 Troubleshooting

### Erros Comuns

#### 1. "ModuleNotFoundError: No module named 'customtkinter'"
**Solução:**
```bash
pip install customtkinter
```

#### 2. "Address already in use" (Porta 8333)
**Solução:**
- Feche outras instâncias do PyCoin
- Ou mude a porta no código
- Ou mate o processo usando a porta:
```bash
# Windows
netstat -ano | findstr :8333
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8333 | xargs kill -9
```

#### 3. "Permission denied" ao abrir porta
**Solução:**
- Execute como administrador (Windows) ou com sudo (Linux/Mac)
- Ou use porta > 1024 que não precisa privilégios

#### 4. Database locked
**Solução:**
- Feche todas as instâncias do programa
- Delete o arquivo `pycoin.db-journal` se existir
- Reinicie o programa

#### 5. Mineração não inicia
**Solução:**
- Verifique se a wallet está conectada (seed phrase configurada)
- Olhe o terminal para mensagens de erro
- Reinicie o programa

#### 6. "Seed phrase inválida"
**Solução:**
- Verifique se as 12 palavras estão corretas
- Certifique-se de não ter espaços extras
- Palavras devem ser em inglês (padrão BIP39)

#### 7. Saldo não atualiza
**Solução:**
- Aguarde o próximo bloco ser minerado
- Verifique se está conectado à rede
- Sincronize a blockchain com peers

---

## 🎯 Otimizações e Dicas

### Performance

**Mineração mais rápida:**
- Use computador com CPU mais potente
- Feche outros programas que usam CPU
- Mineração 24/7 aumenta chances de minerar blocos

**Reduzir uso de memória:**
```python
# No blockchain.py, limite o histórico mantido em memória
# (implementação futura)
```

**Acelerar sincronização:**
- Conecte-se a múltiplos peers confiáveis
- Use conexão de internet rápida

### Segurança

**Proteja sua wallet:**
1. Guarde seed phrase offline (papel)
2. Use criptografia de disco (BitLocker/FileVault)
3. Não compartilhe endereço público publicamente se quiser privacidade
4. Faça backups regulares de `pycoin.db`

**Proteja sua rede:**
1. Use firewall apropriadamente
2. Considere usar VPN
3. Não exponha portas desnecessárias
4. Valide peers antes de confiar

### Distribuição

**Para compartilhar com amigos:**
1. Crie executável com PyInstaller:
```bash
python build_executable.py
```
2. Ou compartilhe o código fonte em ZIP
3. Forneça instruções claras
4. Configure peers para formar rede

---

## 📞 Suporte

**Ainda com problemas?**

1. Verifique o terminal/CMD para mensagens de erro detalhadas
2. Consulte o README.md
3. Revise este FAQ novamente
4. Abra uma issue no GitHub (se aplicável)

---

## 🔬 Para Desenvolvedores

### Modificar Parâmetros da Coin

**Edite blockchain.py:**
```python
class Blockchain:
    TOTAL_SUPPLY = 21_000_000_00000000  # Total coins
    INITIAL_REWARD = 50_00000000         # Initial reward
    HALVING_INTERVAL = 210_000            # Blocks until halving
    TARGET_BLOCK_TIME = 600               # Seconds per block
    INITIAL_DIFFICULTY = 4                # Starting difficulty
```

### Adicionar Novos Recursos

**Estrutura modular permite fácil extensão:**
- Novos tipos de transações → `transaction.py`
- Algoritmos de consenso → `blockchain.py`
- Protocolos P2P → `p2p_node.py`
- Features da GUI → `gui.py`

### Testes

**Teste localmente primeiro:**
```python
# Crie blockchain de teste com dificuldade baixa
blockchain.INITIAL_DIFFICULTY = 1
blockchain.TARGET_BLOCK_TIME = 10  # 10 segundos
```

---

## 📚 Recursos Adicionais

**Entenda Blockchain:**
- Bitcoin Whitepaper: https://bitcoin.org/bitcoin.pdf
- Mastering Bitcoin (livro gratuito)

**Aprenda Python:**
- Python.org/doc
- Real Python (tutoriais)

**Criptografia:**
- Documentação ECDSA
- BIP39 (seed phrases)

---

**Última Atualização:** Novembro 2024

💡 **Lembre-se:** Este é um projeto educacional. Use com responsabilidade!