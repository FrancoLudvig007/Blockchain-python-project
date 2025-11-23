#!/usr/bin/env python3
"""
PyCoin Blockchain - Sistema de Testes
Verifica se todos os componentes estão funcionando corretamente
"""

import sys
import time

def test_imports():
    """Testa importações de bibliotecas"""
    print("=" * 60)
    print("TESTE 1: Verificando Dependências")
    print("=" * 60)
    
    tests = {
        "customtkinter": "Interface Gráfica",
        "ecdsa": "Criptografia de Chaves",
        "mnemonic": "Geração de Seed Phrases",
        "hashlib": "Hashing SHA-256",
        "sqlite3": "Banco de Dados",
        "socket": "Rede P2P",
        "threading": "Multithreading",
        "json": "Serialização"
    }
    
    failed = []
    
    for module, description in tests.items():
        try:
            __import__(module)
            print(f"✓ {module:20s} - {description}")
        except ImportError as e:
            print(f"✗ {module:20s} - FALHOU: {e}")
            failed.append(module)
    
    if failed:
        print(f"\n⚠️  {len(failed)} dependência(s) faltando!")
        print("Execute: pip install -r requirements.txt")
        return False
    
    print("\n✓ Todas as dependências OK!")
    return True

def test_wallet():
    """Testa funcionalidades da wallet"""
    print("\n" + "=" * 60)
    print("TESTE 2: Sistema de Wallet")
    print("=" * 60)
    
    try:
        from wallet import Wallet
        
        # Cria wallet
        print("Criando wallet...")
        wallet = Wallet()
        seed = wallet.generate_wallet()
        
        print(f"✓ Seed phrase gerada: {seed[:30]}...")
        print(f"✓ Endereço público: {wallet.address[:40]}...")
        print(f"✓ Chave privada: {'*' * 40}...")
        
        # Testa restauração
        print("\nTestando restauração de wallet...")
        wallet2 = Wallet()
        wallet2.restore_from_seed(seed)
        
        if wallet.address == wallet2.address:
            print("✓ Restauração bem-sucedida!")
        else:
            print("✗ Erro na restauração!")
            return False
        
        # Testa assinatura
        print("\nTestando assinatura de mensagem...")
        message = "Test message"
        signature = wallet.sign_message(message)
        print(f"✓ Mensagem assinada: {signature[:40]}...")
        
        print("\n✓ Sistema de Wallet OK!")
        return True
        
    except Exception as e:
        print(f"\n✗ Erro no teste de wallet: {e}")
        return False

def test_blockchain():
    """Testa blockchain"""
    print("\n" + "=" * 60)
    print("TESTE 3: Blockchain e PoW")
    print("=" * 60)
    
    try:
        from blockchain import Blockchain
        from transaction import Transaction
        from wallet import Wallet
        
        # Cria blockchain
        print("Criando blockchain...")
        blockchain = Blockchain()
        print(f"✓ Blockchain criada com {len(blockchain.chain)} bloco(s)")
        
        # Cria wallet para teste
        wallet = Wallet()
        wallet.generate_wallet()
        
        # Testa mineração de bloco
        print(f"\nMinerando bloco de teste (dificuldade {blockchain.difficulty})...")
        print("Isso pode levar alguns segundos...")
        
        start_time = time.time()
        block = blockchain.mine_pending_transactions(wallet.address)
        mining_time = time.time() - start_time
        
        print(f"✓ Bloco minerado em {mining_time:.2f} segundos!")
        print(f"  - Índice: {block.index}")
        print(f"  - Hash: {block.hash}")
        print(f"  - Nonce: {block.nonce}")
        print(f"  - Transações: {len(block.transactions)}")
        
        # Testa validação
        print("\nValidando blockchain...")
        if blockchain.is_chain_valid():
            print("✓ Blockchain válida!")
        else:
            print("✗ Blockchain inválida!")
            return False
        
        # Testa saldo
        balance = blockchain.get_balance(wallet.address)
        print(f"\nSaldo da wallet: {balance / 100000000:.8f} PYC")
        
        print("\n✓ Sistema de Blockchain OK!")
        return True
        
    except Exception as e:
        print(f"\n✗ Erro no teste de blockchain: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_transaction():
    """Testa sistema de transações"""
    print("\n" + "=" * 60)
    print("TESTE 4: Sistema de Transações")
    print("=" * 60)
    
    try:
        from transaction import Transaction
        from wallet import Wallet
        
        # Cria wallets
        print("Criando 2 wallets...")
        wallet1 = Wallet()
        wallet1.generate_wallet()
        
        wallet2 = Wallet()
        wallet2.generate_wallet()
        
        # Cria transação
        print("\nCriando transação...")
        amount = 10_00000000  # 10 PYC
        tx = Transaction(wallet1.address, wallet2.address, amount, fee=1000)
        
        print(f"✓ De: {wallet1.address[:40]}...")
        print(f"✓ Para: {wallet2.address[:40]}...")
        print(f"✓ Quantidade: {amount / 100000000:.8f} PYC")
        
        # Assina transação
        print("\nAssinando transação...")
        tx.sign_transaction(wallet1.get_private_key_hex())
        print(f"✓ Assinatura: {tx.signature[:40]}...")
        
        # Valida transação
        print("\nValidando transação...")
        if tx.is_valid():
            print("✓ Transação válida!")
        else:
            print("✗ Transação inválida!")
            return False
        
        print("\n✓ Sistema de Transações OK!")
        return True
        
    except Exception as e:
        print(f"\n✗ Erro no teste de transações: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_database():
    """Testa sistema de banco de dados"""
    print("\n" + "=" * 60)
    print("TESTE 5: Banco de Dados SQLite")
    print("=" * 60)
    
    try:
        from database import Database
        from blockchain import Blockchain
        import os
        
        # Remove banco de teste se existir
        test_db = "test_pycoin.db"
        if os.path.exists(test_db):
            os.remove(test_db)
        
        print(f"Criando banco de dados de teste: {test_db}")
        db = Database(test_db)
        
        print("✓ Banco de dados criado!")
        
        # Cria blockchain para teste
        print("\nCriando blockchain para salvar...")
        blockchain = Blockchain()
        
        # Salva bloco gênesis
        print("Salvando bloco gênesis...")
        db.save_block(blockchain.chain[0])
        print("✓ Bloco salvo!")
        
        # Carrega blockchain
        print("\nCarregando blockchain do banco...")
        loaded_blocks = db.load_blockchain()
        
        if len(loaded_blocks) > 0:
            print(f"✓ {len(loaded_blocks)} bloco(s) carregado(s)!")
        else:
            print("✗ Nenhum bloco carregado!")
            return False
        
        # Testa configurações
        print("\nTestando sistema de configurações...")
        db.save_config("test_key", "test_value")
        value = db.get_config("test_key")
        
        if value == "test_value":
            print("✓ Configurações funcionando!")
        else:
            print("✗ Erro nas configurações!")
            return False
        
        # Limpa
        db.close()
        os.remove(test_db)
        
        print("\n✓ Sistema de Banco de Dados OK!")
        return True
        
    except Exception as e:
        print(f"\n✗ Erro no teste de banco de dados: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_p2p():
    """Testa sistema P2P básico"""
    print("\n" + "=" * 60)
    print("TESTE 6: Sistema P2P (Básico)")
    print("=" * 60)
    
    try:
        from p2p_node import P2PNode
        from blockchain import Blockchain
        import socket
        
        print("Verificando disponibilidade de porta...")
        
        # Testa se pode criar socket
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        try:
            test_socket.bind(('127.0.0.1', 18333))  # Porta de teste
            test_socket.close()
            print("✓ Porta de teste disponível!")
        except OSError:
            print("⚠️  Porta de teste em uso (OK se outro node rodando)")
        
        # Cria node P2P
        print("\nCriando node P2P...")
        blockchain = Blockchain()
        p2p = P2PNode(host='127.0.0.1', port=18333, blockchain=blockchain)
        
        print("✓ Node P2P criado!")
        print(f"  - Host: {p2p.host}")
        print(f"  - Porta: {p2p.port}")
        
        # Para o node
        p2p.stop()
        
        print("\n✓ Sistema P2P (Básico) OK!")
        print("⚠️  Teste completo de rede requer múltiplos nodes rodando")
        return True
        
    except Exception as e:
        print(f"\n✗ Erro no teste P2P: {e}")
        import traceback
        traceback.print_exc()
        return False

def run_all_tests():
    """Executa todos os testes"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║            PYCOIN BLOCKCHAIN - TESTES DO SISTEMA          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    tests = [
        ("Dependências", test_imports),
        ("Wallet", test_wallet),
        ("Blockchain", test_blockchain),
        ("Transações", test_transaction),
        ("Banco de Dados", test_database),
        ("P2P", test_p2p)
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Erro crítico no teste {name}: {e}")
            results.append((name, False))
        
        time.sleep(1)  # Pausa entre testes
    
    # Sumário
    print("\n" + "=" * 60)
    print("SUMÁRIO DOS TESTES")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASSOU" if result else "✗ FALHOU"
        print(f"{name:20s} - {status}")
    
    print("=" * 60)
    print(f"\nResultado: {passed}/{total} testes passaram")
    
    if passed == total:
        print("\n🎉 TODOS OS TESTES PASSARAM!")
        print("✓ O sistema está pronto para uso!")
        return True
    else:
        print(f"\n⚠️  {total - passed} teste(s) falharam")
        print("Verifique os erros acima e corrija antes de usar em produção")
        return False

def main():
    """Função principal"""
    try:
        success = run_all_tests()
        
        if success:
            print("\n" + "=" * 60)
            print("PRÓXIMOS PASSOS:")
            print("=" * 60)
            print("1. Execute: python main.py")
            print("2. Crie uma wallet nova")
            print("3. Comece a minerar!")
            print("4. Distribua para amigos e forme uma rede!")
            print("=" * 60)
        
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        print("\n\nTestes interrompidos pelo usuário")
        sys.exit(1)

if __name__ == "__main__":
    main()