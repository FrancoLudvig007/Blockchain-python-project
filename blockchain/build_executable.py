#!/usr/bin/env python3
"""
Script para criar executável do PyCoin Blockchain
Usa PyInstaller para gerar um executável standalone

Uso:
    1. Instale PyInstaller: pip install pyinstaller
    2. Execute: python build_executable.py
"""

import os
import sys
import subprocess

def build_executable():
    """Cria executável com PyInstaller"""
    
    print("=" * 60)
    print("PyCoin Blockchain - Build Executável")
    print("=" * 60)
    
    # Verifica se PyInstaller está instalado
    try:
        import PyInstaller
        print("✓ PyInstaller encontrado")
    except ImportError:
        print("✗ PyInstaller não encontrado")
        print("\nInstalando PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "pyinstaller"])
    
    print("\nCriando executável...")
    
    # Comando PyInstaller
    command = [
        "pyinstaller",
        "--onefile",                    # Arquivo único
        "--windowed",                   # Sem console (comentar para debug)
        "--name=PyCoin",                # Nome do executável
        "--icon=NONE",                  # Adicione ícone se tiver
        "--add-data=pycoin.db:.",       # Inclui banco (se existir)
        "main.py"
    ]
    
    # Remove --windowed para manter terminal (útil para ver logs de mineração)
    command.remove("--windowed")
    
    print(f"\nExecutando: {' '.join(command)}\n")
    
    try:
        result = subprocess.run(command, check=True)
        print("\n" + "=" * 60)
        print("✓ Executável criado com sucesso!")
        print("=" * 60)
        print(f"\nLocalização: dist/PyCoin{'.exe' if os.name == 'nt' else ''}")
        print("\nVocê pode distribuir este executável para seus amigos!")
        print("Eles NÃO precisarão instalar Python ou dependências.")
        print("\n⚠️  LEMBRE-SE: Cada usuário precisará criar sua própria wallet.")
        
    except subprocess.CalledProcessError as e:
        print("\n✗ Erro ao criar executável")
        print(f"Erro: {e}")
        return False
    
    return True

def create_portable_package():
    """Cria pacote portátil com todos os arquivos"""
    import shutil
    import zipfile
    
    print("\n" + "=" * 60)
    print("Criando pacote portátil...")
    print("=" * 60)
    
    # Lista de arquivos para incluir
    files = [
        "main.py",
        "blockchain.py",
        "block.py",
        "transaction.py",
        "wallet.py",
        "miner.py",
        "p2p_node.py",
        "database.py",
        "gui.py",
        "requirements.txt",
        "README.md"
    ]
    
    # Cria diretório temporário
    package_name = "PyCoin_Portable"
    if os.path.exists(package_name):
        shutil.rmtree(package_name)
    os.makedirs(package_name)
    
    # Copia arquivos
    for file in files:
        if os.path.exists(file):
            shutil.copy(file, os.path.join(package_name, file))
            print(f"✓ Copiado: {file}")
    
    # Cria arquivo ZIP
    zip_name = f"{package_name}.zip"
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files_list in os.walk(package_name):
            for file in files_list:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, os.path.dirname(package_name))
                zipf.write(file_path, arcname)
                
    print(f"\n✓ Pacote criado: {zip_name}")
    print("\nEste ZIP contém todo o código fonte.")
    print("Seus amigos podem extrair e executar com Python.")
    
    # Remove diretório temporário
    shutil.rmtree(package_name)

def show_distribution_guide():
    """Mostra guia de distribuição"""
    guide = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              GUIA DE DISTRIBUIÇÃO PYCOIN                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

📦 OPÇÕES DE DISTRIBUIÇÃO:

1. EXECUTÁVEL (Recomendado para usuários finais)
   - Arquivo único, não precisa Python
   - Localização: dist/PyCoin.exe (Windows) ou dist/PyCoin (Linux/Mac)
   - Distribuir junto com instruções

2. CÓDIGO FONTE (Para desenvolvedores)
   - Compartilhe o ZIP PyCoin_Portable.zip
   - Usuário precisa ter Python 3.8+
   - Instalar dependências: pip install -r requirements.txt
   - Executar: python main.py

📝 INSTRUÇÕES PARA SEUS AMIGOS:

Para Executável:
1. Baixe o arquivo PyCoin.exe (ou PyCoin)
2. Execute o programa
3. Crie uma nova wallet (GUARDAR AS 12 PALAVRAS!)
4. Comece a minerar!

Para Código Fonte:
1. Instale Python 3.8+ (python.org)
2. Extraia o ZIP
3. Abra terminal na pasta
4. Execute: pip install -r requirements.txt
5. Execute: python main.py

🌐 CONECTAR À REDE:

Para formar uma rede P2P:
1. Certifique-se que a porta 8333 está aberta
2. Compartilhe seu IP público
3. Amigos devem editar main.py e adicionar:
   
   p2p_node.connect_to_peer('SEU_IP', 8333)

⚠️  AVISOS IMPORTANTES:

• Cada pessoa precisa criar SUA PRÓPRIA wallet
• NUNCA compartilhe seed phrase ou private key
• Guarde as 12 palavras em local seguro
• Este é um projeto educacional/demonstrativo
• Certifique-se de ter permissão para usar a rede

💡 DICAS:

• Faça testes locais primeiro
• Configure firewall apropriadamente
• Use VPN para privacidade adicional
• Faça backup regular do arquivo pycoin.db

═══════════════════════════════════════════════════════════
"""
    print(guide)

def main():
    """Menu principal"""
    print("\n" + "=" * 60)
    print("PyCoin Blockchain - Build Tool")
    print("=" * 60)
    print("\nOpções:")
    print("1. Criar Executável (PyInstaller)")
    print("2. Criar Pacote Portátil (ZIP com código)")
    print("3. Ver Guia de Distribuição")
    print("4. Fazer Tudo")
    print("0. Sair")
    
    choice = input("\nEscolha uma opção: ").strip()
    
    if choice == "1":
        build_executable()
    elif choice == "2":
        create_portable_package()
    elif choice == "3":
        show_distribution_guide()
    elif choice == "4":
        build_executable()
        create_portable_package()
        show_distribution_guide()
    elif choice == "0":
        print("Saindo...")
        return
    else:
        print("Opção inválida!")
        return
    
    print("\n✓ Processo concluído!")

if __name__ == "__main__":
    main()