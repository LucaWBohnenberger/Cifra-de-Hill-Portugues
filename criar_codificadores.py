import funcoes
import subprocess
import shutil
import os

n = input("Qual o tamanho da matriz que voce quer?\n")

A, inv = funcoes.gerar_chaves(int(n))

with open("chaveA.py", "w") as f:
    f.write(f"""
import numpy as np
import funcoes

CHAVE = np.array({A.tolist()})

texto = input("Insira o texto que deseja criptografar/descriptografar: \n")
texto_criptografado = funcoes.codificar(CHAVE, texto)
print(texto_criptografado)
""")

with open("chaveB.py", "w") as f:
    f.write(f"""
import numpy as np
import funcoes

CHAVE = np.array({inv.tolist()})

texto = input("Insira o texto que deseja criptografar/descriptografar: \n")
texto_criptografado = funcoes.codificar(CHAVE, texto)
print(texto_criptografado)
""")

p1 = subprocess.Popen(["pyinstaller", "--onefile", "chaveA.py"])
p2 = subprocess.Popen(["pyinstaller", "--onefile", "chaveB.py"])

p1.wait()
p2.wait()

# Limpeza
shutil.rmtree("build", ignore_errors=True)

for arquivo in [
    "chaveA.spec",
    "chaveB.spec",
    "chaveA.py",
    "chaveB.py",
]:
    if os.path.exists(arquivo):
        os.remove(arquivo)

print("Build concluído. Executáveis em ./dist")

