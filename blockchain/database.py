import sqlite3
import json
from block import Block
from transaction import Transaction

class Database:
    def __init__(self, db_name="pycoin.db"):
        self.db_name = db_name
        self.conn = None
        self.init_database()

    def init_database(self):
        """Inicializa o banco de dados"""
        self.conn = sqlite3.connect(self.db_name, check_same_thread=False)
        cursor = self.conn.cursor()
        
        # Tabela de blocos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS blocks (
                id INTEGER PRIMARY KEY,
                block_index INTEGER UNIQUE,
                timestamp REAL,
                previous_hash TEXT,
                nonce INTEGER,
                hash TEXT,
                difficulty INTEGER,
                transactions TEXT
            )
        ''')
        
        # Tabela de transações
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY,
                tx_hash TEXT UNIQUE,
                block_index INTEGER,
                sender TEXT,
                recipient TEXT,
                amount INTEGER,
                fee INTEGER,
                timestamp REAL,
                signature TEXT
            )
        ''')
        
        # Tabela de configurações
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS config (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        
        self.conn.commit()

    def save_block(self, block):
        """Salva bloco no banco"""
        cursor = self.conn.cursor()
        
        transactions_json = json.dumps([tx.to_dict() for tx in block.transactions])
        
        cursor.execute('''
            INSERT OR REPLACE INTO blocks 
            (block_index, timestamp, previous_hash, nonce, hash, difficulty, transactions)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            block.index,
            block.timestamp,
            block.previous_hash,
            block.nonce,
            block.hash,
            0,  # difficulty será salvo separadamente
            transactions_json
        ))
        
        # Salva transações individuais
        for tx in block.transactions:
            cursor.execute('''
                INSERT OR REPLACE INTO transactions
                (tx_hash, block_index, sender, recipient, amount, fee, timestamp, signature)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                tx.tx_hash,
                block.index,
                tx.sender,
                tx.recipient,
                tx.amount,
                tx.fee,
                tx.timestamp,
                tx.signature
            ))
        
        self.conn.commit()

    def load_blockchain(self):
        """Carrega blockchain do banco"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM blocks ORDER BY block_index')
        rows = cursor.fetchall()
        
        blocks = []
        for row in rows:
            transactions_data = json.loads(row[7])
            transactions = [Transaction.from_dict(tx) for tx in transactions_data]
            
            block = Block(
                row[1],  # block_index
                transactions,
                row[2],  # timestamp
                row[3],  # previous_hash
                row[4]   # nonce
            )
            block.hash = row[5]
            blocks.append(block)
        
        return blocks

    def save_config(self, key, value):
        """Salva configuração"""
        cursor = self.conn.cursor()
        cursor.execute('INSERT OR REPLACE INTO config (key, value) VALUES (?, ?)', 
                      (key, str(value)))
        self.conn.commit()

    def get_config(self, key, default=None):
        """Recupera configuração"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT value FROM config WHERE key = ?', (key,))
        row = cursor.fetchone()
        return row[0] if row else default

    def get_block_by_index(self, index):
        """Recupera bloco por índice"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM blocks WHERE block_index = ?', (index,))
        row = cursor.fetchone()
        
        if not row:
            return None
        
        transactions_data = json.loads(row[7])
        transactions = [Transaction.from_dict(tx) for tx in transactions_data]
        
        block = Block(row[1], transactions, row[2], row[3], row[4])
        block.hash = row[5]
        return block

    def get_transaction_by_hash(self, tx_hash):
        """Recupera transação por hash"""
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM transactions WHERE tx_hash = ?', (tx_hash,))
        row = cursor.fetchone()
        
        if not row:
            return None
        
        tx = Transaction(row[3], row[4], row[5], row[6], row[8])
        tx.tx_hash = row[1]
        tx.timestamp = row[7]
        return tx

    def get_latest_blocks(self, limit=10):
        """Retorna últimos blocos"""
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT block_index, hash, timestamp, previous_hash, 
                   (SELECT COUNT(*) FROM transactions WHERE block_index = blocks.block_index) as tx_count
            FROM blocks 
            ORDER BY block_index DESC 
            LIMIT ?
        ''', (limit,))
        
        return cursor.fetchall()

    def close(self):
        """Fecha conexão"""
        if self.conn:
            self.conn.close()