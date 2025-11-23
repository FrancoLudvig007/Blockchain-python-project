#!/usr/bin/env python3
"""
PyCoin Blockchain - Sistema Completo de Blockchain Descentralizado
Autor: Sistema de Blockchain Python
Versão: 1.0.0

Características:
- Blockchain com validação de blocos
- P2P real e funcional
- Wallet com seed phrase de 12 palavras
- Coin PyCOIN (PYC) - 21M unidades, 8 casas decimais
- Consenso PoW com mineração
- Halving a cada 210k blocos
- Interface gráfica CustomTkinter
"""

import sys
import os

# Adiciona o diretório atual ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from blockchain import Blockchain
from wallet import Wallet
from miner import Miner
from p2p_node import P2PNode
from database import Database
from gui import PyCoinGUI

def main():
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              PYCOIN BLOCKCHAIN SYSTEM                     ║
║                                                           ║
║              Blockchain Descentralizado                   ║
║              Proof of Work (PoW)                          ║
║              21 Milhões de PYC                            ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    print("[Sistema] Inicializando componentes...")
    
    # Inicializa banco de dados
    print("[Sistema] Carregando banco de dados...")
    database = Database("pycoin.db")
    
    # Inicializa blockchain
    print("[Sistema] Inicializando blockchain...")
    blockchain = Blockchain()
    
    # Carrega blockchain do banco de dados
    saved_blocks = database.load_blockchain()
    if saved_blocks:
        print(f"[Sistema] Blockchain carregada do banco: {len(saved_blocks)} blocos")
        blockchain.chain = saved_blocks
        
        # Restaura dificuldade
        saved_difficulty = database.get_config('difficulty')
        if saved_difficulty:
            blockchain.difficulty = int(saved_difficulty)
    else:
        print("[Sistema] Nova blockchain criada (Bloco Gênesis)")
        database.save_block(blockchain.chain[0])
    
    # Inicializa wallet (será configurada na GUI)
    print("[Sistema] Preparando wallet...")
    wallet = Wallet()
    
    # Inicializa P2P
    print("[Sistema] Inicializando rede P2P...")
    p2p_node = P2PNode(host='0.0.0.0', port=8333, blockchain=blockchain)
    p2p_node.start_server()
    
    # Inicializa minerador
    print("[Sistema] Inicializando minerador...")
    miner = Miner(
        blockchain=blockchain,
        wallet_address=None,  # Será definido após login
        p2p_node=p2p_node,
        database=database
    )
    
    # Inicia interface gráfica
    print("[Sistema] Iniciando interface gráfica...")
    print("\n[Sistema] ✓ Sistema pronto!\n")
    
    gui = PyCoinGUI(
        blockchain=blockchain,
        wallet=wallet,
        miner=miner,
        p2p_node=p2p_node,
        database=database
    )
    
    try:
        gui.run()
    except KeyboardInterrupt:
        print("\n[Sistema] Encerrando...")
    finally:
        # Cleanup
        print("[Sistema] Parando mineração...")
        miner.stop_mining()
        
        print("[Sistema] Salvando estado...")
        database.save_config('difficulty', blockchain.difficulty)
        
        print("[Sistema] Encerrando P2P...")
        p2p_node.stop()
        
        print("[Sistema] Fechando banco de dados...")
        database.close()
        
        print("\n[Sistema] ✓ Encerrado com sucesso!")

if __name__ == "__main__":
    main()