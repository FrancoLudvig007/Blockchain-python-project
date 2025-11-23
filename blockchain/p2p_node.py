import socket
import threading
import json
import time
from block import Block
from transaction import Transaction

class P2PNode:
    def __init__(self, host='0.0.0.0', port=8333, blockchain=None):
        self.host = host
        self.port = port
        self.blockchain = blockchain
        self.peers = []  # Lista de peers conectados
        self.server_socket = None
        self.running = False
        self.known_peers = set()  # IPs conhecidos
        
    def start_server(self):
        """Inicia servidor P2P"""
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(5)
            self.running = True
            print(f"[P2P] Servidor iniciado em {self.host}:{self.port}")
            
            # Thread para aceitar conexões
            accept_thread = threading.Thread(target=self.accept_connections, daemon=True)
            accept_thread.start()
            
        except Exception as e:
            print(f"[P2P] Erro ao iniciar servidor: {e}")

    def accept_connections(self):
        """Aceita conexões de outros peers"""
        while self.running:
            try:
                client_socket, address = self.server_socket.accept()
                print(f"[P2P] Nova conexão de {address}")
                
                peer_thread = threading.Thread(
                    target=self.handle_peer,
                    args=(client_socket, address),
                    daemon=True
                )
                peer_thread.start()
                
            except Exception as e:
                if self.running:
                    print(f"[P2P] Erro ao aceitar conexão: {e}")

    def handle_peer(self, client_socket, address):
        """Gerencia comunicação com um peer"""
        try:
            while self.running:
                data = client_socket.recv(4096)
                if not data:
                    break
                
                message = json.loads(data.decode())
                self.process_message(message, client_socket)
                
        except Exception as e:
            print(f"[P2P] Erro ao processar peer {address}: {e}")
        finally:
            client_socket.close()
            if address in self.peers:
                self.peers.remove(address)

    def process_message(self, message, socket):
        """Processa mensagens recebidas"""
        msg_type = message.get("type")
        
        if msg_type == "GET_BLOCKS":
            self.send_blocks(socket)
            
        elif msg_type == "NEW_BLOCK":
            block_data = message.get("block")
            block = Block.from_dict(block_data)
            self.handle_new_block(block)
            
        elif msg_type == "NEW_TRANSACTION":
            tx_data = message.get("transaction")
            tx = Transaction.from_dict(tx_data)
            self.handle_new_transaction(tx)
            
        elif msg_type == "GET_PEERS":
            self.send_peers(socket)
            
        elif msg_type == "PEERS_LIST":
            peers = message.get("peers", [])
            for peer in peers:
                if peer not in self.known_peers:
                    self.known_peers.add(peer)

    def send_blocks(self, socket):
        """Envia blockchain para peer"""
        try:
            blocks = [block.to_dict() for block in self.blockchain.chain]
            message = json.dumps({
                "type": "BLOCKS",
                "blocks": blocks
            })
            socket.sendall(message.encode())
        except Exception as e:
            print(f"[P2P] Erro ao enviar blocos: {e}")

    def send_peers(self, socket):
        """Envia lista de peers conhecidos"""
        try:
            message = json.dumps({
                "type": "PEERS_LIST",
                "peers": list(self.known_peers)
            })
            socket.sendall(message.encode())
        except Exception as e:
            print(f"[P2P] Erro ao enviar peers: {e}")

    def handle_new_block(self, block):
        """Processa novo bloco recebido"""
        try:
            if block.index == len(self.blockchain.chain):
                if block.previous_hash == self.blockchain.get_latest_block().hash:
                    if block.is_valid(self.blockchain.difficulty):
                        self.blockchain.chain.append(block)
                        print(f"[P2P] Novo bloco {block.index} adicionado à chain")
                        return True
        except Exception as e:
            print(f"[P2P] Erro ao processar bloco: {e}")
        return False

    def handle_new_transaction(self, transaction):
        """Processa nova transação recebida"""
        try:
            if transaction.is_valid():
                self.blockchain.add_transaction(transaction)
                print(f"[P2P] Nova transação adicionada: {transaction.tx_hash[:16]}...")
                return True
        except Exception as e:
            print(f"[P2P] Erro ao processar transação: {e}")
        return False

    def broadcast_block(self, block):
        """Transmite novo bloco para todos os peers"""
        message = json.dumps({
            "type": "NEW_BLOCK",
            "block": block.to_dict()
        })
        self.broadcast_message(message)

    def broadcast_transaction(self, transaction):
        """Transmite nova transação para todos os peers"""
        message = json.dumps({
            "type": "NEW_TRANSACTION",
            "transaction": transaction.to_dict()
        })
        self.broadcast_message(message)

    def broadcast_message(self, message):
        """Envia mensagem para todos os peers"""
        for peer in self.peers[:]:  # Cópia da lista
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.connect(peer)
                sock.sendall(message.encode())
                sock.close()
            except Exception as e:
                print(f"[P2P] Erro ao transmitir para {peer}: {e}")
                self.peers.remove(peer)

    def connect_to_peer(self, host, port):
        """Conecta a um peer específico"""
        try:
            peer = (host, port)
            if peer not in self.known_peers:
                self.known_peers.add(peer)
                self.peers.append(peer)
                print(f"[P2P] Conectado ao peer {host}:{port}")
                
                # Solicita peers conhecidos
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.connect(peer)
                message = json.dumps({"type": "GET_PEERS"})
                sock.sendall(message.encode())
                sock.close()
                
                return True
        except Exception as e:
            print(f"[P2P] Erro ao conectar ao peer {host}:{port}: {e}")
            return False

    def sync_blockchain(self):
        """Sincroniza blockchain com a rede"""
        if not self.peers:
            return
        
        try:
            peer = self.peers[0]
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.connect(peer)
            
            message = json.dumps({"type": "GET_BLOCKS"})
            sock.sendall(message.encode())
            
            data = sock.recv(1024000)  # 1MB buffer
            response = json.loads(data.decode())
            
            if response.get("type") == "BLOCKS":
                blocks = [Block.from_dict(b) for b in response["blocks"]]
                if len(blocks) > len(self.blockchain.chain):
                    # Valida e substitui chain
                    temp_chain = blocks
                    if self.validate_chain(temp_chain):
                        self.blockchain.chain = temp_chain
                        print("[P2P] Blockchain sincronizada!")
            
            sock.close()
            
        except Exception as e:
            print(f"[P2P] Erro ao sincronizar blockchain: {e}")

    def validate_chain(self, chain):
        """Valida uma chain completa"""
        for i in range(1, len(chain)):
            if chain[i].previous_hash != chain[i-1].hash:
                return False
            if not chain[i].is_valid(self.blockchain.difficulty):
                return False
        return True

    def stop(self):
        """Para o servidor P2P"""
        self.running = False
        if self.server_socket:
            self.server_socket.close()
        print("[P2P] Servidor parado")