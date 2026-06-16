import numpy as np
import sys
from sympy import Matrix


letras_maiusculas_pt = {
    # Alfabeto padrão
    "A": 1,
    "B": 2,
    "C": 3,
    "D": 4,
    "E": 5,
    "F": 6,
    "G": 7,
    "H": 8,
    "I": 9,
    "J": 10,
    "K": 11,
    "L": 12,
    "M": 13,
    "N": 14,
    "O": 15,
    "P": 16,
    "Q": 17,
    "R": 18,
    "S": 19,
    "T": 20,
    "U": 21,
    "V": 22,
    "W": 23,
    "X": 24,
    "Y": 25,
    "Z": 26,
    # Vogais com acento agudo
    "Á": 27,
    "É": 28,
    "Í": 29,
    "Ó": 30,
    "Ú": 31,
    # Vogais com acento circunflexo
    "Â": 32,
    "Ê": 33,
    "Ô": 34,
    # Vogais com til
    "Ã": 35,
    "Õ": 36,
    # Vogal com crase (acento grave)
    "À": 37,
    # Consoante com cedilha
    "Ç": 38,
    " ": 39,
    ",": 40,
    "?": 0,
}
m = len(letras_maiusculas_pt)
numero_letra = {}
for chave, valor in letras_maiusculas_pt.items():
    numero_letra[valor] = chave


def generate_matriz(n):
    return np.random.randint(1, 101, size=(n, n))


def gerar_chaves(n):
    while True:
        A = generate_matriz(n)

        try:
            det = Matrix(A).det()
            det_inv = pow(det, -1, m)
            adj = Matrix(A).adjugate()
            inv = det_inv * adj % m
            return A, np.array(inv.tolist(), dtype=int)

        except ValueError:
            pass


A, inv = gerar_chaves(2)

texto = "OPA RAPAZIADA"
criptografado = ""


def preparar_texto(tamanho_matriz, texto, dicionario_texto_numero=letras_maiusculas_pt):
    try:
        texto = texto.upper()
        while True:
            if len(texto) % tamanho_matriz != 0:
                texto += " "
            else:
                break
        matriz = np.zeros(
            (int(len(texto) / tamanho_matriz), tamanho_matriz)
        )  # Criando uma matriz de 0 em numpy só para prencher com os calores depois
        for linha, i in enumerate(range(0, len(texto), tamanho_matriz)):
            matriz[linha] = [
                dicionario_texto_numero[texto[j]] for j in range(i, i + tamanho_matriz)
            ]
        return matriz.T
    except:
        raise ValueError(
            "Essa codificação apenas aceitas letras da lingua portuguesa com acentos, espaço, virgula e ponto de pergunta.\n Verifique sua entrada"
        )


def converter_texto(matriz_numero, dicionario_numero_texto=numero_letra):
    frase = ""
    for coluna in range(matriz_numero.shape[1]):
        for linha in range(len(matriz_numero)):
            frase += dicionario_numero_texto[matriz_numero[linha][coluna]]
    return frase


def codificar(
    matriz,
    texto,
    dicionario_texto_numero=letras_maiusculas_pt,
    dicionario_numero_texto=numero_letra,
):
    texto_pronto = preparar_texto(len(matriz), texto, dicionario_texto_numero)
    matriz_codificada = matriz @ texto_pronto % len(dicionario_texto_numero)
    return converter_texto(matriz_codificada, dicionario_numero_texto)


def imprimir_matrizes_lado_a_lado(A, inv):
    print("\n" + "=" * 80)
    print("MATRIZ CHAVE".center(38) + "||" + "MATRIZ INVERSA MODULAR".center(38))
    print("=" * 80)

    A_str = [str(linha.tolist()) for linha in A]
    inv_str = [str(linha.tolist()) for linha in inv]

    largura = max(len(s) for s in A_str) + 4

    for a, b in zip(A_str, inv_str):
        print(a.ljust(largura) + "|| " + b)

    print("=" * 80)


def menu():
    print(
        """
╔════════════════════════════════════════════════════╗
║               CIFRA DE HILL EM PORTUGUÊS          ║
╚════════════════════════════════════════════════════╝
"""
    )

    while True:
        try:
            n = int(input("Tamanho da matriz: "))
            if n > 0:
                break
            print("Digite um número maior que zero.")
        except ValueError:
            print("Digite um número inteiro válido.")

    print("\nGerando chaves...")
    A, inv = gerar_chaves(n)

    imprimir_matrizes_lado_a_lado(A, inv)

    while True:
        print(
            """
╔════════════════════════╗
║        MENU            ║
╠════════════════════════╣
║ 1 - Codificar texto    ║
║ 2 - Decodificar texto  ║
║ 3 - Mostrar chaves     ║
║ 4 - Gerar novas chaves ║
║ 0 - Sair               ║
╚════════════════════════╝
"""
        )

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            texto = input("\nTexto para codificar:\n> ")
            resultado = codificar(A, texto)
            print("\nTexto codificado:")
            print(resultado)

        elif opcao == "2":
            texto = input("\nTexto para decodificar:\n> ")
            resultado = codificar(inv, texto)
            print("\nTexto decodificado:")
            print(resultado)

        elif opcao == "3":
            imprimir_matrizes_lado_a_lado(A, inv)

        elif opcao == "4":
            try:
                n = int(input("Novo tamanho da matriz: "))
                A, inv = gerar_chaves(n)
                imprimir_matrizes_lado_a_lado(A, inv)
            except ValueError:
                print("Valor inválido.")

        elif opcao == "0":
            print("\nEncerrando...")
            break

        else:
            print("\nOpção inválida.")


if __name__ == "__main__":
    menu()
