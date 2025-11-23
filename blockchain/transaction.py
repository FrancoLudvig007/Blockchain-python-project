import hashlib
import json
import time
from ecdsa import SigningKey, VerifyingKey, SECP256k1, BadSignatureError

class Transaction:
    def __init__(self, sender, recipient, amount, fee=0, signature=None):
        self.sender = sender  # Endereço público (ou "COINBASE" para mineração)
        self.recipient = recipient
        self.amount = amount
        self.fee = fee
        self.timestamp = time.time()
        self.signature = signature
        self.tx_hash = self.calculate_hash()

    def calculate_hash(self):
        """Calcula hash da transação"""
        tx_string = json.dumps({
            "sender": self.sender,
            "recipient": self.recipient,
            "amount": self.amount,
            "fee": self.fee,
            "timestamp": self.timestamp
        }, sort_keys=True)
        return hashlib.sha256(tx_string.encode()).hexdigest()

    def sign_transaction(self, private_key_hex):
        """Assina a transação com chave privada"""
        if self.sender == "COINBASE":
            return
        
        private_key = SigningKey.from_string(bytes.fromhex(private_key_hex), curve=SECP256k1)
        message = self.calculate_hash().encode()
        self.signature = private_key.sign(message).hex()

    def is_valid(self):
        """Valida a transação"""
        if self.sender == "COINBASE":
            return True
        
        if not self.signature:
            return False
        
        try:
            public_key = VerifyingKey.from_string(bytes.fromhex(self.sender), curve=SECP256k1)
            message = self.calculate_hash().encode()
            public_key.verify(bytes.fromhex(self.signature), message)
            return True
        except (BadSignatureError, ValueError):
            return False

    def to_dict(self):
        """Converte para dicionário"""
        return {
            "sender": self.sender,
            "recipient": self.recipient,
            "amount": self.amount,
            "fee": self.fee,
            "timestamp": self.timestamp,
            "signature": self.signature,
            "tx_hash": self.tx_hash
        }

    @staticmethod
    def from_dict(data):
        """Cria transação a partir de dicionário"""
        tx = Transaction(
            data["sender"],
            data["recipient"],
            data["amount"],
            data.get("fee", 0),
            data.get("signature")
        )
        tx.timestamp = data["timestamp"]
        tx.tx_hash = data["tx_hash"]
        return tx