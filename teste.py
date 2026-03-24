import requests
import os

usuario = "guilhermeCAT"
repositorio = "CURSO_PYTHON"
tag = "v.1"  # sua tag
nome_arquivo = "teste.py"  # nome do seu arquivo

url = f"/guilhermeCAT/CURSO_PYTHON/releases/download/v.1/teste.py"

print(f"Baixando {nome_arquivo}...")
response = requests.get(url)

if response.status_code == 200:
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    caminho = os.path.join(desktop, nome_arquivo)
    
    with open(caminho, 'wb') as f:
        f.write(response.content)
    
    print(f"✅ Download concluído! Salvo em: {caminho}")
else:
    print(f"❌ Arquivo não encontrado!")
    print(f"URL tentada: {url}")
    print("Verifique se:")
    print("1. A tag 'v.1' existe")
    print(f"2. O arquivo '{nome_arquivo}' foi anexado à release")