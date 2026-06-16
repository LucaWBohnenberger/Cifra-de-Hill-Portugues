# Cifra de Hill em Português

Uma implementação exata da **Cifra de Hill** adaptada para o idioma português (suportando 41 caracteres: letras de A-Z, acentuações, cedilha, espaço e pontuações). O diferencial deste projeto é o foco na estabilidade numérica para matrizes de tamanho arbitrário através do uso de álgebra simbólica.

---

## Fundamentação Matemática

A Cifra de Hill baseia-se em álgebra linear e aritmética modular. Cada caractere do texto é mapeado para um número inteiro $x_i \in [0, 40]$. Como nosso alfabeto estendido possui 41 símbolos, todas as operações ocorrem no anel de inteiros módulo 41 ($m = 41$).

### Criptografia e Descriptografia

O texto é agrupado em vetores coluna $x$ de dimensão $n$, e a chave é uma matriz quadrada $A$ de ordem $n \times n$.

* **Criptografia:** O vetor do texto cifrado $y$ é obtido pelo produto matricial da chave pelo vetor de texto claro:

$$y = Ax \pmod{41}$$


* **Descriptografia:** A recuperação do texto exige a matriz inversa modular $A^{-1}$, tal que $A^{-1}A \equiv I \pmod{41}$:

$$x = A^{-1}y \pmod{41}$$



### Invertibilidade da Matriz Chave

Nem toda matriz pode ser uma chave válida. Para que a descriptografia seja possível (ou seja, para que $A^{-1}$ exista), o determinante de $A$ deve ser coprimo em relação ao tamanho do alfabeto:


$$\gcd(\det(A), 41) = 1$$


Caso essa condição falhe, o mapeamento deixará de ser bijetor e o texto original será irrecuperável.

---

## O Desafio Computacional: SymPy vs NumPy

A maioria das implementações padrão utiliza bibliotecas numéricas como `numpy.linalg` para inversão de matrizes. No entanto, o NumPy opera inerentemente com aritmética de ponto flutuante (`float64`).

Para matrizes chaves pequenas ($2 \times 2$ ou $3 \times 3$), o erro de precisão da máquina é contornável. Porém, à medida que a ordem da matriz cresce (ex: $15 \times 15$), erros catastróficos de arredondamento em $\det(A)$ se acumulam. Na aritmética modular estrita, uma divergência decimal de $10^{-16}$ corrompe completamente o cálculo da inversa.

**A Solução:** Este projeto utiliza o **SymPy** (`sympy.Matrix`). Através de inteiros de precisão arbitrária e frações exatas, o programa calcula a adjunta e o determinante sem qualquer perda de precisão, garantindo uma inversa modular exata e confiável, independentemente do tamanho de $n$:
arkdown

```python
# Abordagem estável e exata para matrizes de grande porte
Matrix(A).inv_mod(41)
```

> [!NOTE]
> Se você tentar calcular a inversa modular de uma matriz grande usando NumPy, o resultado será completamente incorreto devido a erros de arredondamento. Em testes empiricos, a inversa modular deixava de ser confiável a partir de matrizes $7 \times 7$:


---

## Instalação e Execução

### 1. Dependências e Ambiente Virtual

Certifique-se de ter o Python instalado em sua máquina. É altamente recomendado o uso de um ambiente virtual (`venv`) para isolar as bibliotecas do projeto.

**No Linux:**

```bash
# Criação e ativação do ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instalação dos pacotes
pip install numpy sympy pyinstaller

```

**No Windows:**

```powershell
# Criação e ativação do ambiente virtual
python -m venv venv
.\venv\Scripts\activate

# Instalação dos pacotes
pip install numpy sympy pyinstaller

```

### 2. Estrutura do Projeto

* `funcoes.py`: Contém a lógica matemática principal e a interface interativa de terminal.
* `criar_codificadores.py`: Script auxiliar que utiliza o PyInstaller para compilar binários autônomos.

### 3. Utilização via Código-Fonte

Para iniciar a interface interativa diretamente através do interpretador Python:

* **No Linux:**
```bash
python3 funcoes.py

```


* **No Windows:**
```powershell
python funcoes.py

```



### 4. Geração e Uso de Executáveis

Caso deseje rodar o programa em máquinas que não possuem o Python instalado, você pode compilar os scripts. Para gerar os executáveis (`chaveA` e `chaveB`), rode o script de compilação:

```bash
python criar_codificadores.py

```

Após a conclusão, os arquivos estarão na pasta `dist/`. Para utilizá-los:

* **No Linux:**
É necessário conceder permissão de execução antes do primeiro uso:
```bash
chmod +x dist/chaveA
./dist/chaveA

```


* **No Windows:**
Você pode executar diretamente pelo terminal ou com um duplo clique no explorador de arquivos:
```powershell
.\dist\chaveA.exe

```



---

## Limitações de Segurança

Por ser fundamentada inteiramente em transformações lineares, a Cifra de Hill possui uma vulnerabilidade matemática inerente. Ela é trivialmente quebrada por **ataques de texto claro conhecido** (KPA - *Known-Plaintext Attack*).

Se um invasor interceptar uma quantidade suficiente de pares de texto original e seus respectivos textos cifrados, ele pode montar um sistema de equações lineares e descobrir a matriz-chave $A$ através de inversão de matrizes padrão, quebrando a cifra em tempo polinomial.

---

## Licença e Propósito

Este projeto possui finalidade estritamente **educacional, acadêmica e demonstrativa**. Ele foi desenvolvido para ilustrar a aplicação prática de conceitos de álgebra linear e estabilidade numérica no contexto da criptografia clássica.

Sob nenhuma circunstância este algoritmo deve ser empregado para a proteção de dados sensíveis, senhas ou comunicações em ambientes reais de produção.