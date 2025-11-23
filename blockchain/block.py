import hashlib
import json
import time

class Block:
    def __init__(self, index, transactions, timestamp, previous_hash, nonce=0):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """Calcula o hash SHA-256 do bloco"""
        block_string = json.dumps({
            "index": self.index,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        """Minera o bloco com PoW"""
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()
        return self.hash

    def to_dict(self):
        """Converte bloco para dicionário"""
        return {
            "index": self.index,
            "transactions": [tx.to_dict() for tx in self.transactions],
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash
        }

    @staticmethod
    def from_dict(data):
        """Cria bloco a partir de dicionário"""
        from transaction import Transaction
        block = Block(
            data["index"],
            [Transaction.from_dict(tx) for tx in data["transactions"]],
            data["timestamp"],
            data["previous_hash"],
            data["nonce"]
        )
        block.hash = data["hash"]
        return block

    def is_valid(self, difficulty):
        """Valida o bloco"""
        if self.hash != self.calculate_hash():
            return False
        if not self.hash.startswith("0" * difficulty):
            return False
        return True