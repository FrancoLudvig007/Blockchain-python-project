from ecdsa import SigningKey, SECP256k1
from mnemonic import Mnemonic
import hashlib

class Wallet:
    def __init__(self):
        self.private_key = None
        self.public_key = None
        self.address = None
        self.seed_phrase = None

    def generate_wallet(self):
        """Gera uma nova carteira com seed phrase de 12 palavras"""
        mnemo = Mnemonic("english")
        self.seed_phrase = mnemo.generate(strength=128)  # 12 palavras
        
        seed = mnemo.to_seed(self.seed_phrase)
        seed_hash = hashlib.sha256(seed).digest()
        
        self.private_key = SigningKey.from_string(seed_hash[:32], curve=SECP256k1)
        self.public_key = self.private_key.get_verifying_key()
        self.address = self.public_key.to_string().hex()
        
        return self.seed_phrase

    def restore_from_seed(self, seed_phrase):
        """Restaura carteira a partir da seed phrase"""
        mnemo = Mnemonic("english")
        if not mnemo.check(seed_phrase):
            raise ValueError("Seed phrase inválida")
        
        self.seed_phrase = seed_phrase
        seed = mnemo.to_seed(seed_phrase)
        seed_hash = hashlib.sha256(seed).digest()
        
        self.private_key = SigningKey.from_string(seed_hash[:32], curve=SECP256k1)
        self.public_key = self.private_key.get_verifying_key()
        self.address = self.public_key.to_string().hex()

    def restore_from_private_key(self, private_key_hex):
        """Restaura carteira a partir da chave privada"""
        self.private_key = SigningKey.from_string(bytes.fromhex(private_key_hex), curve=SECP256k1)
        self.public_key = self.private_key.get_verifying_key()
        self.address = self.public_key.to_string().hex()

    def get_private_key_hex(self):
        """Retorna chave privada em hexadecimal"""
        if self.private_key:
            return self.private_key.to_string().hex()
        return None

    def get_public_key_hex(self):
        """Retorna chave pública em hexadecimal"""
        if self.public_key:
            return self.public_key.to_string().hex()
        return None

    def sign_message(self, message):
        """Assina uma mensagem"""
        if not self.private_key:
            raise ValueError("Carteira não inicializada")
        return self.private_key.sign(message.encode()).hex()