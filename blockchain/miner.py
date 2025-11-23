import threading
import time

class Miner:
    def __init__(self, blockchain, wallet_address, p2p_node=None, database=None):
        self.blockchain = blockchain
        self.wallet_address = wallet_address
        self.p2p_node = p2p_node
        self.database = database
        self.mining = False
        self.mining_thread = None
        self.blocks_mined = 0
        self.total_rewards = 0

    def start_mining(self):
        """Inicia mineração em thread separada"""
        if self.mining:
            print("[Minerador] Já está minerando!")
            return
        
        self.mining = True
        self.mining_thread = threading.Thread(target=self._mining_loop, daemon=True)
        self.mining_thread.start()
        print("[Minerador] Mineração iniciada!")

    def stop_mining(self):
        """Para a mineração"""
        if not self.mining:
            print("[Minerador] Mineração já está parada!")
            return
        
        self.mining = False
        if self.mining_thread:
            self.mining_thread.join(timeout=5)
        print("[Minerador] Mineração parada!")

    def _mining_loop(self):
        """Loop principal de mineração"""
        while self.mining:
            try:
                # Minera novo bloco
                block = self.blockchain.mine_pending_transactions(self.wallet_address)
                
                # Atualiza estatísticas
                self.blocks_mined += 1
                reward = self.blockchain.get_mining_reward()
                self.total_rewards += reward
                
                print(f"\n{'='*60}")
                print(f"[Minerador] ✓ BLOCO MINERADO!")
                print(f"[Minerador] Bloco: #{block.index}")
                print(f"[Minerador] Hash: {block.hash}")
                print(f"[Minerador] Recompensa: {reward/100000000:.8f} PYC")
                print(f"[Minerador] Dificuldade: {self.blockchain.difficulty}")
                print(f"[Minerador] Total minerado: {self.blocks_mined} blocos")
                print(f"[Minerador] Recompensas totais: {self.total_rewards/100000000:.8f} PYC")
                print(f"{'='*60}\n")
                
                # Salva no banco de dados
                if self.database:
                    self.database.save_block(block)
                    self.database.save_config('last_block_index', block.index)
                
                # Transmite para a rede
                if self.p2p_node:
                    self.p2p_node.broadcast_block(block)
                
                # Informações de halving
                next_halving = ((block.index // self.blockchain.HALVING_INTERVAL) + 1) * self.blockchain.HALVING_INTERVAL
                blocks_until_halving = next_halving - block.index
                
                if blocks_until_halving <= 100:
                    print(f"[Minerador] ⚠️  {blocks_until_halving} blocos até próximo halving!")
                
                # Pequeno delay para não sobrecarregar
                time.sleep(1)
                
            except Exception as e:
                print(f"[Minerador] Erro durante mineração: {e}")
                time.sleep(5)  # Espera antes de tentar novamente

    def get_stats(self):
        """Retorna estatísticas de mineração"""
        return {
            "mining": self.mining,
            "blocks_mined": self.blocks_mined,
            "total_rewards": self.total_rewards / 100000000,
            "current_reward": self.blockchain.get_mining_reward() / 100000000,
            "difficulty": self.blockchain.difficulty,
            "chain_height": len(self.blockchain.chain)
        }

    def get_halving_info(self):
        """Retorna informações sobre halving"""
        current_height = len(self.blockchain.chain)
        current_halving = current_height // self.blockchain.HALVING_INTERVAL
        next_halving_block = (current_halving + 1) * self.blockchain.HALVING_INTERVAL
        blocks_until_halving = next_halving_block - current_height
        current_reward = self.blockchain.get_mining_reward() / 100000000
        next_reward = current_reward / 2 if current_reward > 0 else 0
        
        return {
            "current_halving_era": current_halving,
            "current_reward": current_reward,
            "next_reward": next_reward,
            "next_halving_block": next_halving_block,
            "blocks_until_halving": blocks_until_halving,
            "percentage_to_halving": (1 - (blocks_until_halving / self.blockchain.HALVING_INTERVAL)) * 100
        }