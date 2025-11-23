import customtkinter as ctk
from tkinter import messagebox, scrolledtext
import threading
import time

class PyCoinGUI:
    def __init__(self, blockchain, wallet, miner, p2p_node, database):
        self.blockchain = blockchain
        self.wallet = wallet
        self.miner = miner
        self.p2p_node = p2p_node
        self.database = database
        
        # Configuração do tema
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Janela principal
        self.root = ctk.CTk()
        self.root.title("PyCoin Blockchain")
        self.root.geometry("900x700")
        
        self.current_frame = None
        self.show_login_screen()

    def clear_frame(self):
        """Limpa frame atual"""
        if self.current_frame:
            self.current_frame.destroy()

    def show_login_screen(self):
        """Tela de login/criação de wallet"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self.root)
        self.current_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title = ctk.CTkLabel(
            self.current_frame,
            text="PyCoin Blockchain",
            font=("Arial", 32, "bold")
        )
        title.pack(pady=30)
        
        subtitle = ctk.CTkLabel(
            self.current_frame,
            text="Sistema de Blockchain Descentralizado",
            font=("Arial", 14)
        )
        subtitle.pack(pady=10)
        
        # Frame para seed phrase
        seed_frame = ctk.CTkFrame(self.current_frame)
        seed_frame.pack(pady=20, padx=40, fill="x")
        
        ctk.CTkLabel(seed_frame, text="Seed Phrase (12 palavras):", font=("Arial", 12)).pack(pady=10)
        
        self.seed_entry = ctk.CTkTextbox(seed_frame, height=80, font=("Arial", 11))
        self.seed_entry.pack(pady=10, padx=20, fill="x")
        
        # Botões
        btn_frame = ctk.CTkFrame(self.current_frame)
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(
            btn_frame,
            text="Gerar Nova Seed",
            command=self.generate_seed,
            width=200,
            height=40,
            font=("Arial", 12, "bold")
        ).pack(pady=10)
        
        ctk.CTkButton(
            btn_frame,
            text="Restaurar Wallet",
            command=self.restore_wallet,
            width=200,
            height=40,
            font=("Arial", 12)
        ).pack(pady=10)
        
        # Frame para chave privada
        priv_frame = ctk.CTkFrame(self.current_frame)
        priv_frame.pack(pady=10, padx=40, fill="x")
        
        ctk.CTkLabel(priv_frame, text="Ou cole sua Private Key:", font=("Arial", 11)).pack(pady=5)
        
        self.privkey_entry = ctk.CTkEntry(priv_frame, font=("Arial", 10), show="*")
        self.privkey_entry.pack(pady=5, padx=20, fill="x")
        
        ctk.CTkButton(
            priv_frame,
            text="Conectar com Private Key",
            command=self.connect_privkey,
            width=200,
            height=35
        ).pack(pady=10)

    def generate_seed(self):
        """Gera nova seed phrase"""
        try:
            seed = self.wallet.generate_wallet()
            self.seed_entry.delete("1.0", "end")
            self.seed_entry.insert("1.0", seed)
            messagebox.showinfo("Sucesso", "Seed phrase gerada!\n\nGuarde em local seguro!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gerar seed: {e}")

    def restore_wallet(self):
        """Restaura wallet com seed"""
        try:
            seed = self.seed_entry.get("1.0", "end").strip()
            if not seed:
                messagebox.showwarning("Aviso", "Digite a seed phrase!")
                return
            
            self.wallet.restore_from_seed(seed)
            self.miner.wallet_address = self.wallet.address
            messagebox.showinfo("Sucesso", "Wallet restaurada!")
            self.show_main_screen()
        except Exception as e:
            messagebox.showerror("Erro", f"Seed inválida: {e}")

    def connect_privkey(self):
        """Conecta com chave privada"""
        try:
            privkey = self.privkey_entry.get().strip()
            if not privkey:
                messagebox.showwarning("Aviso", "Digite a private key!")
                return
            
            self.wallet.restore_from_private_key(privkey)
            self.miner.wallet_address = self.wallet.address
            messagebox.showinfo("Sucesso", "Wallet conectada!")
            self.show_main_screen()
        except Exception as e:
            messagebox.showerror("Erro", f"Private key inválida: {e}")

    def show_main_screen(self):
        """Tela principal"""
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self.root)
        self.current_frame.pack(fill="both", expand=True)
        
        # Header
        header = ctk.CTkFrame(self.current_frame, height=80)
        header.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(
            header,
            text="PyCoin Blockchain",
            font=("Arial", 24, "bold")
        ).pack(side="left", padx=20)
        
        # Saldo
        balance = self.blockchain.get_balance(self.wallet.address) / 100000000
        self.balance_label = ctk.CTkLabel(
            header,
            text=f"Saldo: {balance:.8f} PYC",
            font=("Arial", 16)
        )
        self.balance_label.pack(side="right", padx=20)
        
        # Botões principais
        btn_frame = ctk.CTkFrame(self.current_frame)
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(
            btn_frame,
            text="⛏️ Start Mining",
            command=self.start_mining,
            width=200,
            height=50,
            font=("Arial", 14, "bold"),
            fg_color="green"
        ).grid(row=0, column=0, padx=10, pady=10)
        
        ctk.CTkButton(
            btn_frame,
            text="⏹️ Stop Mining",
            command=self.stop_mining,
            width=200,
            height=50,
            font=("Arial", 14, "bold"),
            fg_color="red"
        ).grid(row=0, column=1, padx=10, pady=10)
        
        ctk.CTkButton(
            btn_frame,
            text="💰 Wallet",
            command=self.show_wallet,
            width=200,
            height=50,
            font=("Arial", 14, "bold")
        ).grid(row=1, column=0, padx=10, pady=10)
        
        ctk.CTkButton(
            btn_frame,
            text="📊 Block Explorer",
            command=self.show_explorer,
            width=200,
            height=50,
            font=("Arial", 14, "bold")
        ).grid(row=1, column=1, padx=10, pady=10)
        
        # Stats frame
        stats_frame = ctk.CTkFrame(self.current_frame)
        stats_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        self.stats_text = ctk.CTkTextbox(stats_frame, font=("Courier", 11))
        self.stats_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Atualiza stats
        self.update_stats()

    def start_mining(self):
        """Inicia mineração"""
        if not self.miner.mining:
            self.miner.start_mining()
            messagebox.showinfo("Mineração", "Mineração iniciada!")
        else:
            messagebox.showinfo("Mineração", "Já está minerando!")

    def stop_mining(self):
        """Para mineração"""
        if self.miner.mining:
            self.miner.stop_mining()
            messagebox.showinfo("Mineração", "Mineração parada!")
        else:
            messagebox.showinfo("Mineração", "Mineração já está parada!")

    def update_stats(self):
        """Atualiza estatísticas"""
        if hasattr(self, 'stats_text'):
            stats = self.miner.get_stats()
            halving = self.miner.get_halving_info()
            balance = self.blockchain.get_balance(self.wallet.address) / 100000000
            
            info = f"""
═══════════════════════════════════════════════════════════
                    ESTATÍSTICAS DO MINERADOR
═══════════════════════════════════════════════════════════

Status: {'🟢 MINERANDO' if stats['mining'] else '🔴 PARADO'}
Blocos Minerados: {stats['blocks_mined']}
Recompensas Totais: {stats['total_rewards']:.8f} PYC
Saldo da Wallet: {balance:.8f} PYC

───────────────────────────────────────────────────────────
                    INFORMAÇÕES DA REDE
───────────────────────────────────────────────────────────

Altura da Chain: {stats['chain_height']} blocos
Dificuldade Atual: {stats['difficulty']}
Recompensa por Bloco: {stats['current_reward']:.8f} PYC

───────────────────────────────────────────────────────────
                    INFORMAÇÕES DE HALVING
───────────────────────────────────────────────────────────

Era de Halving: {halving['current_halving_era']}
Recompensa Atual: {halving['current_reward']:.8f} PYC
Próxima Recompensa: {halving['next_reward']:.8f} PYC
Próximo Halving em: {halving['blocks_until_halving']} blocos
Progresso: {halving['percentage_to_halving']:.2f}%

═══════════════════════════════════════════════════════════
            """
            
            self.stats_text.delete("1.0", "end")
            self.stats_text.insert("1.0", info)
            
            # Atualiza saldo
            if hasattr(self, 'balance_label'):
                self.balance_label.configure(text=f"Saldo: {balance:.8f} PYC")
        
        # Agenda próxima atualização
        self.root.after(5000, self.update_stats)

    def show_wallet(self):
        """Mostra janela da wallet"""
        wallet_window = ctk.CTkToplevel(self.root)
        wallet_window.title("Wallet PyCoin")
        wallet_window.geometry("700x600")
        
        # Saldo
        balance = self.blockchain.get_balance(self.wallet.address) / 100000000
        ctk.CTkLabel(
            wallet_window,
            text=f"Saldo: {balance:.8f} PYC",
            font=("Arial", 20, "bold")
        ).pack(pady=20)
        
        # Endereço
        addr_frame = ctk.CTkFrame(wallet_window)
        addr_frame.pack(pady=10, padx=20, fill="x")
        
        ctk.CTkLabel(addr_frame, text="Endereço Público:", font=("Arial", 12)).pack()
        addr_entry = ctk.CTkEntry(addr_frame, width=600, font=("Arial", 9))
        addr_entry.insert(0, self.wallet.address)
        addr_entry.configure(state="readonly")
        addr_entry.pack(pady=5)
        
        # Seed e Private Key (ocultas)
        self.show_seed = False
        seed_frame = ctk.CTkFrame(wallet_window)
        seed_frame.pack(pady=10, padx=20, fill="x")
        
        self.seed_display = ctk.CTkTextbox(seed_frame, height=60, font=("Arial", 10))
        self.seed_display.pack(fill="x", padx=10)
        self.seed_display.insert("1.0", "******** OCULTA ********")
        self.seed_display.configure(state="disabled")
        
        ctk.CTkButton(
            seed_frame,
            text="Mostrar/Ocultar Seed",
            command=lambda: self.toggle_seed(self.seed_display),
            width=150
        ).pack(pady=5)
        
        # Enviar transação
        send_frame = ctk.CTkFrame(wallet_window)
        send_frame.pack(pady=20, padx=20, fill="x")
        
        ctk.CTkLabel(send_frame, text="Enviar PYC", font=("Arial", 14, "bold")).pack(pady=10)
        
        ctk.CTkLabel(send_frame, text="Endereço Destino:").pack()
        to_entry = ctk.CTkEntry(send_frame, width=500)
        to_entry.pack(pady=5)
        
        ctk.CTkLabel(send_frame, text="Quantidade (PYC):").pack()
        amount_entry = ctk.CTkEntry(send_frame, width=200)
        amount_entry.pack(pady=5)
        
        ctk.CTkButton(
            send_frame,
            text="Enviar",
            command=lambda: self.send_transaction(to_entry.get(), amount_entry.get()),
            width=150,
            height=40,
            fg_color="green"
        ).pack(pady=10)

    def toggle_seed(self, textbox):
        """Mostra/oculta seed e private key"""
        self.show_seed = not self.show_seed
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        
        if self.show_seed:
            info = f"Seed Phrase:\n{self.wallet.seed_phrase if self.wallet.seed_phrase else 'N/A'}\n\n"
            info += f"Private Key:\n{self.wallet.get_private_key_hex()}"
            textbox.insert("1.0", info)
        else:
            textbox.insert("1.0", "******** OCULTA ********")
        
        textbox.configure(state="disabled")

    def send_transaction(self, recipient, amount_str):
        """Envia transação"""
        try:
            amount = float(amount_str)
            amount_satoshis = int(amount * 100000000)
            
            from transaction import Transaction
            tx = Transaction(self.wallet.address, recipient, amount_satoshis, fee=1000)
            tx.sign_transaction(self.wallet.get_private_key_hex())
            
            self.blockchain.add_transaction(tx)
            
            if self.p2p_node:
                self.p2p_node.broadcast_transaction(tx)
            
            messagebox.showinfo("Sucesso", f"Transação enviada!\n{amount:.8f} PYC para\n{recipient[:20]}...")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao enviar: {e}")

    def show_explorer(self):
        """Mostra block explorer"""
        explorer_window = ctk.CTkToplevel(self.root)
        explorer_window.title("Block Explorer")
        explorer_window.geometry("800x600")
        
        ctk.CTkLabel(
            explorer_window,
            text="Block Explorer",
            font=("Arial", 20, "bold")
        ).pack(pady=20)
        
        # Lista de blocos
        blocks_text = ctk.CTkTextbox(explorer_window, font=("Courier", 10))
        blocks_text.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Carrega últimos blocos
        blocks_info = "═══════════════════════════════════════════════════════════\n"
        blocks_info += "                       ÚLTIMOS BLOCOS\n"
        blocks_info += "═══════════════════════════════════════════════════════════\n\n"
        
        for i, block in enumerate(reversed(self.blockchain.chain[-20:])):
            blocks_info += f"Bloco #{block.index}\n"
            blocks_info += f"Hash: {block.hash}\n"
            blocks_info += f"Prev: {block.previous_hash}\n"
            blocks_info += f"Transações: {len(block.transactions)}\n"
            blocks_info += f"Timestamp: {time.ctime(block.timestamp)}\n"
            blocks_info += "─" * 60 + "\n\n"
        
        blocks_text.insert("1.0", blocks_info)
        blocks_text.configure(state="disabled")

    def run(self):
        """Inicia GUI"""
        self.root.mainloop()