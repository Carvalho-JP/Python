import os

def limpar_terminal():
    # 'nt' é o nome interno para Windows, 'posix' para Linux e macOS
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

# Exemplo de uso:
print("Texto que vai sumir...")
limpar_terminal()
print("O terminal agora está limpo!")