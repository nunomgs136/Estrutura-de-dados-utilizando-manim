# Ensino de Estruturas de Dados por meio de Animações com Manim

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Manim](https://img.shields.io/badge/Manim-0.21.0-green)
![Projeto](https://img.shields.io/badge/Projeto-Iniciação%20Didática-orange)

## Sobre o projeto

Este repositório reúne os códigos desenvolvidos durante um projeto de Iniciação Didática do curso de Ciência da Computação do Centro Universitário FEI, voltado à utilização de animações computacionais como recurso complementar ao ensino de Estruturas de Dados.

O projeto utiliza a biblioteca Manim para produzir materiais audiovisuais que auxiliem na compreensão de conceitos abstratos, permitindo a visualização passo a passo do funcionamento de estruturas de dados e de suas respectivas operações.

As animações combinam representações gráficas, explicações conceituais, trechos de código em linguagem C e exemplos práticos.

## Objetivos

- Desenvolver recursos audiovisuais para auxiliar o ensino e a aprendizagem de Estruturas de Dados.
- Facilitar a compreensão de operações que envolvem manipulação de ponteiros e reorganização de estruturas.
- Relacionar a representação visual das estruturas de dados às suas implementações computacionais.
- Investigar a utilização de animações como recurso complementar às metodologias tradicionais de ensino.

## Conteúdos abordados

### Listas duplamente encadeadas

- Estrutura e representação dos nós.
- Encadeamento e manipulação de ponteiros.
- Percurso da lista.
- Inserção e remoção de elementos.
- Movimentação de nós.
- Resolução de exercício demonstrativo.

### Árvores AVL

- Conceitos de árvores binárias balanceadas.
- Altura e fator de balanceamento.
- Identificação de desbalanceamentos.
- Inserção de elementos.
- Rotações simples e duplas.
- Exemplos de balanceamento.

## Tecnologias utilizadas

- [Python](https://www.python.org/) — linguagem de programação utilizada no desenvolvimento.
- [Manim Community Edition](https://www.manim.community/) — biblioteca para criação e renderização das animações.
- [NumPy](https://numpy.org/) — operações numéricas e posicionamento de elementos gráficos.
- [uv](https://docs.astral.sh/uv/) — gerenciamento do ambiente e das dependências do projeto.
- LaTeX — representação de expressões matemáticas em cenas experimentais.

## Estrutura do repositório

| Arquivo | Descrição |
|---|---|
| `aula_listas.py` | Implementação da aula sobre listas duplamente encadeadas. |
| `aula_arvore.py` | Implementação da aula sobre árvores AVL. |
| `main.py` | Experimentos, protótipos e versões intermediárias das animações. |
| `manim.cfg` | Configurações de renderização. |
| `pyproject.toml` | Configuração do projeto e declaração das dependências. |
| `uv.lock` | Registro das versões das dependências. |
| `.python-version` | Versão do Python definida para o projeto. |

## Instalação

### Pré-requisitos

- Git.
- Python 3.14.
- Manim Community Edition 0.21.0 ou superior.
- Gerenciador de dependências uv.

Dependendo do sistema operacional, pode ser necessária a instalação de dependências adicionais do Manim. Consulte a [documentação oficial](https://docs.manim.community/en/stable/installation.html).

### Configuração do ambiente

Clone o repositório:

```bash
git clone https://github.com/nunomgs136/Estrutura-de-dados-utilizando-manim.git
cd Estrutura-de-dados-utilizando-manim
```

Instale as dependências:

```bash
uv sync
```

## Renderização das animações

### Listas duplamente encadeadas

```bash
uv run manim -qh aula_listas.py AulaListas
```

### Árvores AVL

```bash
uv run manim -qh aula_arvore.py AulaAVL
```

Para realizar renderizações de teste mais rápidas, substitua o parâmetro `-qh` por `-ql`.

Os vídeos gerados são armazenados no diretório `media/`.

## Contexto acadêmico

Os materiais foram desenvolvidos no âmbito de uma Iniciação Didática do Centro Universitário FEI, com foco na aplicação de tecnologias educacionais ao ensino de Computação.

Além do desenvolvimento das animações, o projeto contemplou sua aplicação no contexto da disciplina de Estruturas de Dados e a avaliação de seu uso como recurso complementar de aprendizagem.

## Autoria

**Desenvolvimento:** [Nuno Martins Guilhermino da Silva](https://github.com/nunomgs136)

**Orientador:** Prof. Dr. Rafael Gomes Alves

**Instituição:** Centro Universitário FEI

**Curso:** Ciência da Computação

**Modalidade:** Iniciação Didática

**Ano:** 2026
