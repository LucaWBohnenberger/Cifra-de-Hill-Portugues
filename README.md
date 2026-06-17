# Cifra de Hill em Português

Uma implementação exata da **Cifra de Hill** adaptada para o idioma português (suportando 41 caracteres: letras de A-Z, acentuações, cedilha, espaço e pontuações). O diferencial deste projeto é o foco na estabilidade numérica para matrizes de tamanho arbitrário através do uso de álgebra simbólica.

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

**A Solução:** Este projeto utiliza o **SymPy** (`sympy.Matrix`). Através de inteiros de precisão arbitrária e frações exatas, o programa calcula a adjunta e o determinante sem qualquer perda de precisão, garantindo uma inversa modular exata e confiável, independentemente do tamanho de $n$
```python
# Abordagem estável e exata para matrizes de grande porte
Matrix(A).inv_mod(41)
```

> [!NOTE]
> Se você tentar calcular a inversa modular de uma matriz grande usando NumPy, o resultado será completamente incorreto devido a erros de arredondamento. Em testes empiricos, a inversa modular deixava de ser confiável a partir de matrizes $7 \times 7$:

## Cálculo da Inversa Modular

A etapa mais crítica da Cifra de Hill é o cálculo da inversa modular da matriz chave. Diferentemente da álgebra linear tradicional, não buscamos uma inversa sobre os números reais, mas sim uma matriz que satisfaça:

$$
A^{-1}A \equiv I \pmod{41}
$$

onde $I$ é a matriz identidade.

### Passo 1 — Cálculo do Determinante

Inicialmente calculamos o determinante da matriz chave:

$$
d = \det(A)
$$

Para que a matriz seja invertível em módulo 41, é necessário que:

$$
\gcd(d,41)=1
$$

Como 41 é um número primo, qualquer determinante não múltiplo de 41 possui inverso modular.

No código:

```python
det = Matrix(A).det()
```

---

### Passo 2 — Inverso Modular do Determinante

Em seguida calculamos um número $d^{-1}$ tal que:

$$
d \cdot d^{-1} \equiv 1 \pmod{41}
$$

Esse valor é obtido através do Algoritmo de Euclides Estendido, implementado internamente pelo Python:

```python
det_inv = pow(det, -1, 41)
```

Por exemplo:

$$
7^{-1} \equiv 6 \pmod{41}
$$

pois

$$
7 \cdot 6 = 42 \equiv 1 \pmod{41}
$$

---

### Passo 3 — Matriz Adjunta

A matriz adjunta é a transposta da matriz de cofatores:

$$
\text{adj}(A)
$$

Ela possui a propriedade clássica:

$$
A^{-1} = \frac{\text{adj}(A)}{\det(A)}
$$

No código:

```python
adj = Matrix(A).adjugate()
```

---

### Passo 4 — Construção da Inversa Modular

Substituímos a divisão por uma multiplicação pelo inverso modular do determinante:

$$
d^{-1}
\cdot
\text{adj}(A)
\pmod{41}
$$

Implementação:

```python
inv = det_inv * adj % 41
```

O resultado é uma matriz inteiramente composta por inteiros entre 0 e 40, adequada para operações na cifra.

---

### Exemplo

Considere a matriz:

```text
A = [ 3  5 ]
    [ 2  7 ]
```

Seu determinante é:

$$
\det(A)=3\cdot7-5\cdot2=11
$$

O inverso modular de 11 em módulo 41 é:

$$
11^{-1}=15
$$

pois

$$
11\cdot15=165\equiv1\pmod{41}
$$

A adjunta da matriz é:

```text
adj(A) = [  7  -5 ]
         [ -2   3 ]
```

Aplicando a fórmula da inversa modular:

$$
A^{-1}\equiv11^{-1}\cdot adj(A)\pmod{41}
$$

Substituindo os valores:

```text
A⁻¹ ≡ 15 · [  7  -5 ] (mod 41)
           [ -2   3 ]
```

Efetuando as multiplicações:

```text
15 · [  7  -5 ] = [ 105  -75 ]
     [ -2   3 ]   [ -30   45 ]
```

Aplicando módulo 41 em cada elemento:

```text
105 mod 41 = 23
-75 mod 41 = 7
-30 mod 41 = 11
45 mod 41 = 4
```

Portanto:

```text
A⁻¹ = [ 23   7 ]
      [ 11   4 ]
```

Verificação:

```text
A · A⁻¹ =
[ 3  5 ] [ 23  7 ]
[ 2  7 ] [ 11  4 ]
```

Resultado em módulo 41:

```text
[ 1  0 ]
[ 0  1 ]
```

que é a matriz identidade. Logo:

$$
AA^{-1}\equiv I\pmod{41}
$$

confirmando que a inversa modular foi calculada corretamente.

---

## Como a Implementação Realiza a Codificação

O algoritmo opera sobre blocos de tamanho igual à ordem da matriz chave.

### 1. Conversão dos Caracteres

Cada símbolo do alfabeto português estendido é associado a um número inteiro entre 0 e 40:

| Caractere | Valor |
| --------- | ----- |
| A         | 1     |
| B         | 2     |
| ...       | ...   |
| Z         | 26    |
| Á         | 27    |
| É         | 28    |
| ...       | ...   |
| Ç         | 38    |
| Espaço    | 39    |
| Vírgula   | 40    |
| ?         | 0     |

Por exemplo:

```text
OPA
```

torna-se:

$$
\begin{bmatrix}
15\
16\
1
\end{bmatrix}
$$

---

### 2. Formação dos Blocos

O texto é dividido em blocos de tamanho $n$.

Se o comprimento do texto não for múltiplo de $n$, espaços são adicionados ao final até completar o último bloco.

Exemplo para uma matriz $3\times3$:

```text
OLA MUNDO
```

gera os blocos:

```text
OLA
 MU
NDO
```

Cada bloco é convertido em um vetor coluna.

---

### 3. Multiplicação pela Chave

Para cada bloco $x$ é calculado:

$$
y = Ax \pmod{41}
$$

No código:

```python
matriz_codificada = matriz @ texto_pronto % 41
```

onde:

* `matriz` é a chave $A$;
* `texto_pronto` contém todos os vetores do texto;
* `@` representa multiplicação matricial.

---

### 4. Conversão para Texto

Os números resultantes são convertidos novamente para caracteres utilizando o dicionário inverso:

```python
numero_letra[valor]
```

produzindo o texto cifrado.

---

### 5. Descriptografia

A descriptografia utiliza exatamente a mesma função de codificação, porém substituindo a matriz chave pela sua inversa modular:

$$
x=A^{-1}y\pmod{41}
$$

Por isso o código reaproveita a mesma implementação:

```python
resultado = codificar(inv, texto)
```

onde `inv` é a matriz inversa modular previamente calculada.

Essa simetria é uma das propriedades elegantes da Cifra de Hill: criptografar e descriptografar consistem na mesma operação matemática, alterando apenas a matriz utilizada.

---

## Licença e Propósito

Este projeto possui finalidade estritamente **educacional, acadêmica e demonstrativa**. Ele foi desenvolvido para ilustrar a aplicação prática de conceitos de álgebra linear e estabilidade numérica no contexto da criptografia clássica.

Sob nenhuma circunstância este algoritmo deve ser empregado para a proteção de dados sensíveis, senhas ou comunicações em ambientes reais de produção.
