import time
from block import Block
from transaction import Transaction

class Blockchain:
    # Constantes da PyCoin
    TOTAL_SUPPLY = 21_000_000_00000000  # 21M com 8 casas decimais
    INITIAL_REWARD = 50_00000000  # 50 PYC com 8 casas decimais
    HALVING_INTERVAL = 210_000  # Blocos
    TARGET_BLOCK_TIME = 600  # 10 minutos em segundos
    INITIAL_DIFFICULTY = 4
    DIFFICULTY_ADJUSTMENT_INTERVAL = 2016  # Blocos (~2 semanas)

    def __init__(self):
        self.chain = []
        self.pending_transactions = []
        self.difficulty = self.INITIAL_DIFFICULTY
        self.create_genesis_block()

    def create_genesis_block(self):
        """Cria o bloco gênesis"""
        genesis_tx = Transaction("COINBASE", "GENESIS", 0)
        genesis_block = Block(0, [genesis_tx], time.time(), "0")
        genesis_block.hash = genesis_block.calculate_hash()
        self.chain.append(genesis_block)

    def get_latest_block(self):
        """Retorna o último bloco"""
        return self.chain[-1]

    def get_mining_reward(self):
        """Calcula recompensa atual baseado no halving"""
        current_height = len(self.chain)
        halvings = current_height // self.HALVING_INTERVAL
        reward = self.INITIAL_REWARD // (2 ** halvings)
        return reward if reward > 0 else 0

    def calculate_difficulty(self):
        """Ajusta dificuldade baseado no tempo dos últimos blocos"""
        if len(self.chain) % self.DIFFICULTY_ADJUSTMENT_INTERVAL != 0:
            return self.difficulty
        
        if len(self.chain) < self.DIFFICULTY_ADJUSTMENT_INTERVAL:
            return self.difficulty
        
        start_block = self.chain[-(self.DIFFICULTY_ADJUSTMENT_INTERVAL + 1)]
        end_block = self.chain[-1]
        
        time_taken = end_block.timestamp - start_block.timestamp
        expected_time = self.TARGET_BLOCK_TIME * self.DIFFICULTY_ADJUSTMENT_INTERVAL
        
        # Ajusta dificuldade
        if time_taken < expected_time / 2:
            self.difficulty += 1
        elif time_taken > expected_time * 2:
            self.difficulty = max(1, self.difficulty - 1)
        
        return self.difficulty

    def mine_pending_transactions(self, mining_reward_address):
        """Minera bloco com transações pendentes"""
        reward = self.get_mining_reward()
        
        # Transação de recompensa
        reward_tx = Transaction("COINBASE", mining_reward_address, reward)
        
        # Calcula taxas totais
        total_fees = sum(tx.fee for tx in self.pending_transactions)
        reward_tx.amount += total_fees
        
        # Cria novo bloco
        block = Block(
            len(self.chain),
            [reward_tx] + self.pending_transactions,
            time.time(),
            self.get_latest_block().hash
        )
        
        # Minera o bloco
        print(f"Minerando bloco {block.index}... Dificuldade: {self.difficulty}")
        block.mine_block(self.difficulty)
        print(f"Bloco {block.index} minerado! Hash: {block.hash}")
        
        # Adiciona à cadeia
        self.chain.append(block)
        self.pending_transactions = []
        
        # Ajusta dificuldade
        self.calculate_difficulty()
        
        return block

    def add_transaction(self, transaction):
        """Adiciona transação ao pool"""
        if not transaction.is_valid():
            raise ValueError("Transação inválida")
        
        # Verifica saldo do remetente
        if transaction.sender != "COINBASE":
            balance = self.get_balance(transaction.sender)
            if balance < (transaction.amount + transaction.fee):
                raise ValueError("Saldo insuficiente")
        
        self.pending_transactions.append(transaction)

    def get_balance(self, address):
        """Calcula saldo de um endereço"""
        balance = 0
        
        for block in self.chain:
            for tx in block.transactions:
                if tx.recipient == address:
                    balance += tx.amount
                if tx.sender == address:
                    balance -= (tx.amount + tx.fee)
        
        return balance

    def is_chain_valid(self):
        """Valida toda a blockchain"""
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            if not current_block.is_valid(self.difficulty):
                return False
            
            if current_block.previous_hash != previous_block.hash:
                return False
            
            for tx in current_block.transactions:
                if not tx.is_valid():
                    return False
        
        return True

    def get_transaction_history(self, address):
        """Retorna histórico de transações de um endereço"""
        history = []
        
        for block in self.chain:
            for tx in block.transactions:
                if tx.sender == address or tx.recipient == address:
                    history.append({
                        "block": block.index,
                        "tx_hash": tx.tx_hash,
                        "sender": tx.sender,
                        "recipient": tx.recipient,
                        "amount": tx.amount / 100000000,  # Converte para PYC
                        "fee": tx.fee / 100000000,
                        "timestamp": tx.timestamp,
                        "type": "received" if tx.recipient == address else "sent"
                    })
        
        return history