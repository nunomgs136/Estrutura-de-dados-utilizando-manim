from manim import *

CODIGO = {
    "fb": """int h(const No *n) {
    return n ? n->altura : 0;
}
int fb(const No *n) {
    return h(n->dir) - h(n->esq);
}""",
    "atualizar": """void atualizar(No *n) {
    int e = h(n->esq), d = h(n->dir);
    n->altura = 1 + (e > d ? e : d);
}""",
    "esq": """No *girar_esq(No *r) {
    No *p = r->dir;
    No *beta = p->esq;
    r->dir = beta;
    p->esq = r;
    atualizar(r);
    atualizar(p);
    return p;
}""",
    "dir": """No *girar_dir(No *r) {
    No *p = r->esq;
    No *beta = p->dir;
    r->esq = beta;
    p->dir = r;
    atualizar(r);
    atualizar(p);
    return p;
}""",
    "balancear": """No *balancear(No *n) {
    int f = fb(n);
    if (f >= 2) {
        if (fb(n->dir) < 0)
            n->dir = girar_dir(n->dir);
        return girar_esq(n);
    }
    if (f <= -2) {
        if (fb(n->esq) > 0)
            n->esq = girar_esq(n->esq);
        return girar_dir(n);
    }
    return n;
}""",
    "inserir": """No *inserir(No *n, int chave) {
    if (!n) return novo(chave);
    if (chave < n->chave)
        n->esq = inserir(n->esq, chave);
    else if (chave > n->chave)
        n->dir = inserir(n->dir, chave);
    else return n;
    atualizar(n);
    return balancear(n);
}""",
}
EXERCICIO = (21, 26, 30, 9, 4, 14, 28, 18, 15, 10, 2, 3, 7)
EXEMPLOS = (
    ("1 · DD (RR) — simples à esquerda", (10, 20, 30)),
    ("2 · DE (RL) — direita, depois esquerda", (10, 30, 20)),
    ("3 · EE (LL) — simples à direita", (30, 20, 10)),
    ("4 · ED (LR) — esquerda, depois direita", (30, 10, 20)),
)


class ModeloAVL:
    """Filhos por chave; cada evento carrega uma cópia da árvore."""
    def __init__(self):
        self.raiz = None
        self.filhos = {}

    def h(self, n):
        if n is None:
            return 0
        e, d = self.filhos[n]
        return 1 + max(self.h(e), self.h(d))

    def fb(self, n):
        e, d = self.filhos[n]
        return self.h(d) - self.h(e)

    def ligar(self, pai, lado, n):
        if pai is None:
            self.raiz = n
        else:
            self.filhos[pai][lado] = n

    def foto(self):
        return self.raiz, {n: tuple(f) for n, f in self.filhos.items()}

    def girar(self, r, pai, lado, direcao):
        i = 1 if direcao == "esq" else 0
        p = self.filhos[r][i]
        beta = self.filhos[p][1-i]
        antes = self.foto()
        self.filhos[r][i] = beta
        self.filhos[p][1-i] = r
        self.ligar(pai, lado, p)
        return ("giro", direcao, r, p, beta, pai, lado, antes, self.foto())

    def inserir(self, chave):
        caminho = []
        n, pai, lado = self.raiz, None, None
        while n is not None:
            if chave == n:
                return
            caminho.append((n, pai, lado))
            pai, lado = n, int(chave > n)
            n = self.filhos[pai][lado]
        self.filhos[chave] = [None, None]
        self.ligar(pai, lado, chave)
        yield ("insercao", chave, pai, lado, self.foto())
        for n, pai, lado in reversed(caminho):
            e, d = self.filhos[n]
            he, hd = self.h(e), self.h(d)
            f = hd - he
            if abs(f) < 2:
                continue
            pesado = d if f > 0 else e
            g = self.fb(pesado)
            caso = ("DE" if g < 0 else "DD") if f > 0 else ("ED" if g > 0 else "EE")
            yield ("caso", n, he, hd, pesado, g, caso)
            if caso == "DE":
                yield self.girar(d, n, 1, "dir")
            elif caso == "ED":
                yield self.girar(e, n, 0, "esq")
            yield self.girar(n, pai, lado, "esq" if f > 0 else "dir")
            
class AulaAVL(Scene):
    RITMO = 1.25

    def animar(self, *anims, tempo=0.55):
        if anims:
            self.play(*anims, run_time=tempo * self.RITMO)

    def pausa(self, tempo=1):
        self.wait(tempo * self.RITMO)

    def texto(self, s, tamanho=27, largura=12, cor=WHITE, negrito=False, mono=False):
        m = Text(s, font_size=tamanho, color=cor,
                 weight=BOLD if negrito else NORMAL,
                 font="Consolas" if mono else "Arial",
                 disable_ligatures=mono)
        if m.width > largura:
            m.scale_to_fit_width(largura)
        return m

    def limpar(self):
        self.animar(*[FadeOut(m) for m in list(self.mobjects)])

    def cartao(self, titulo, frases, tempo=3):
        t = self.texto(titulo, 46, negrito=True).to_edge(UP, buff=0.55)
        grupo = VGroup(*[self.texto(f, 29, 12) for f in frases])
        grupo.arrange(DOWN, buff=0.45).move_to(DOWN * 0.15)
        self.animar(Write(t))
        for frase in grupo:
            self.animar(FadeIn(frase))
        self.pausa(tempo)
        self.limpar()

    def abrir(self, titulo):
        self.nos, self.arestas, self.fatores = {}, {}, {}
        self.pagina_atual = None
        self.codigo = self.marca = None
        t = self.texto(titulo, 37, negrito=True).to_edge(UP, buff=0.35)
        c = self.texto("Código C", 26, cor=GOLD).move_to([3.55, 2.55, 0])
        a = self.texto("Árvore · rótulos mostram FB", 22).move_to([-3.25, 2.55, 0])
        divisor = Line([0, 2.7, 0], [0, -2.65, 0], color=GRAY, stroke_width=1)
        self.legenda = self.texto("Acompanhe os fatores de balanceamento.", 24).move_to([0, -3.25, 0])
        self.add(self.legenda)
        self.animar(FadeIn(t), FadeIn(c), FadeIn(a), Create(divisor))

    def dizer(self, s, cor=WHITE):
        return Transform(self.legenda,
                         self.texto(s, 24, 13, cor).move_to([0, -3.25, 0]))

    def painel(self, pagina):
        if self.pagina_atual == pagina:
            return
        velhos = [FadeOut(m) for m in (self.codigo, self.marca) if m is not None]
        linhas = CODIGO[pagina].splitlines()
        linhas_m = []
        for i, linha in enumerate(linhas):
            sem_recuo = linha.lstrip()
            recuo = len(linha) - len(sem_recuo)
            t = self.texto(sem_recuo, 18, 5.9 - recuo * 0.08, mono=True)
            t.move_to([0.32 + recuo * 0.08, 2.03 - i * 0.31, 0], aligned_edge=LEFT)
            linhas_m.append(t)
        self.codigo = VGroup(*linhas_m)
        self.marca = None
        self.pagina_atual = pagina
        self.animar(*velhos, FadeIn(self.codigo))

    def marcar(self, linha):
        alvo = self.codigo[linha]
        caixa = Rectangle(width=6.45, height=0.29, color=GOLD, stroke_width=1)
        caixa.move_to([3.42, alvo.get_y(), 0])
        if self.marca is None:
            self.marca = caixa
            return Create(caixa)
        return Transform(self.marca, caixa)

    def passo(self, pagina, linha, texto, pausa=0.7):
        self.painel(pagina)
        self.animar(self.marcar(linha), self.dizer(texto))
        self.pausa(pausa)
    def calcular_posicoes(self, foto):
        raiz, filhos = foto
        chaves = sorted(filhos)
        espacamento = min(1.43, 5.62 / max(1, len(chaves) - 1))
        ordem = {n: i for i, n in enumerate(chaves)}
        posicoes = {}

        def visitar(n, nivel):
            if n is None:
                return
            x = -3.38 + (ordem[n] - (len(chaves) - 1) / 2) * espacamento
            posicoes[n] = [x, 1.84 - nivel * 0.89, 0]
            esquerdo, direito = filhos[n]
            visitar(esquerdo, nivel + 1)
            visitar(direito, nivel + 1)

        visitar(raiz, 0)
        return posicoes
    def criar_indicadores(self, depois, r, p, beta):
        destinos = self.calcular_posicoes(depois)
        setas = VGroup()

        for no, cor in ((r, RED), (p, GREEN), (beta, BLUE)):
            if no is None:
                continue

            inicio = self.nos[no].get_center()
            fim = destinos[no]

            # Não desenha uma seta quando o nó mantém a posição.
            if sum((a - b) ** 2 for a, b in zip(inicio, fim)) < 0.01:
                continue

            seta = Arrow(
                inicio,
                fim,
                buff=0.25,
                path_arc=PI / 4,
                color=cor,
                stroke_width=3,
                tip_length=0.13,
            ).set_z_index(4)

            setas.add(seta)

        return setas
    def desenhar(self, foto, foco=None):
        raiz, filhos = foto
        chaves = sorted(filhos)
        espacamento = min(1.43, 5.62 / max(1, len(chaves) - 1))
        raio = min(0.34, espacamento * 0.40)
        centro = -3.38
        ordem = {n: i for i, n in enumerate(chaves)}
        pos, fatores, altura = {}, {}, {}
        def visitar(n, nivel):
            if n is None:
                return 0
            x = centro + (ordem[n] - (len(chaves)-1)/2) * espacamento
            pos[n] = [x, 1.84 - nivel * 0.89, 0]
            e, d = filhos[n]
            he, hd = visitar(e, nivel+1), visitar(d, nivel+1)
            fatores[n] = hd - he
            altura[n] = 1 + max(he, hd)
            return altura[n]
        visitar(raiz, 0)

        def circulo(n):
            cor = RED if abs(fatores[n]) > 1 else (GOLD if n == foco else WHITE)
            c = Circle(radius=raio, color=cor, fill_color=BLACK,
                       fill_opacity=1, stroke_width=2)
            label = self.texto(str(n), 23, raio * 1.60, negrito=True)
            return VGroup(c, label).move_to(pos[n]).set_z_index(2)

        pares = {(n, f) for n, fs in filhos.items() for f in fs if f is not None}

        def aresta(a, b):
            return Line(self.nos[a][0].get_center(), self.nos[b][0].get_center(),
                        buff=raio, color=GOLD, stroke_width=2).set_z_index(-1)

        anims = []
        for n in chaves:
            novo = circulo(n)
            if n in self.nos:
                anims.append(Transform(self.nos[n], novo))
            else:
                self.nos[n] = novo
                anims.append(FadeIn(novo))
            cor = RED if abs(fatores[n]) > 1 else GRAY_A
            fb = self.texto(f"{fatores[n]:+d}" if fatores[n] else "0", 15, cor=cor)
            fb.move_to([pos[n][0], pos[n][1] - raio - 0.15, 0]).set_z_index(3)
            if n in self.fatores:
                anims.append(Transform(self.fatores[n], fb))
            else:
                self.fatores[n] = fb
                anims.append(FadeIn(fb))
        for par in list(self.arestas):
            if par not in pares:
                anims.append(FadeOut(self.arestas.pop(par)))
        for a, b in sorted(pares & self.arestas.keys()):
            anims.append(UpdateFromFunc(
                self.arestas[a, b], lambda m, x=a, y=b: m.become(aresta(x,y))
            ))
        self.animar(*anims, tempo=0.85)
        novos = []
        for a,b in sorted(pares - self.arestas.keys()):
            self.arestas[a,b] = aresta(a,b)
            novos.append(Create(self.arestas[a,b]))
        self.animar(*novos, tempo=0.40)

    def giro(self, evento):
        _, d, r, p, beta, pai, lado, antes, depois = evento
        sentido = "esquerda" if d == "esq" else "direita"
        self.passo(d, 1, f"Rotação à {sentido} em {r}: o filho {p} será promovido.")
        self.passo(d, 2, f"Guardar beta = {beta if beta is not None else 'NULL'}, a subárvore intermediária.")
        self.passo(d, 3, f"O filho interno de {r} passa a ser beta; assim beta não se perde.")
        self.passo(d, 4, f"{r} passa a ser filho de {p}. A rotação altera as referências.")
        self.passo(d, 5, f"Recalcular a altura de {r}, que desceu.")
        self.passo(d, 6, f"Recalcular a altura de {p} usando a altura já atualizada de {r}.")
        destino = "a raiz da árvore" if pai is None else f"o filho {'esquerdo' if lado == 0 else 'direito'} de {pai}"
        self.passo(d, 7, f"Retornar {p}: o chamador atualiza {destino}.")
        #Fazendo a indicação de setas quando tem uma rotação, para mostrar o movimento dos nós.
        indicadores = self.criar_indicadores(depois, r, p, beta)
        if len(indicadores):
            self.animar(Create(indicadores))
            self.pausa(1.5)
            self.animar(FadeOut(indicadores))
        self.desenhar(depois, foco=p)
        self.pausa(1.25)

    def sequencia(self, titulo, valores, completo=False):
        self.abrir(titulo)
        modelo = ModeloAVL()
        for i, chave in enumerate(valores, 1):
            girou = False
            for evento in modelo.inserir(chave):
                tipo = evento[0]
                if tipo == "insercao":
                    _, n, pai, lado, foto = evento
                    local = "na raiz" if pai is None else f"à {'esquerda' if lado == 0 else 'direita'} de {pai}"
                    self.passo("inserir", 1, f"{i}/{len(valores)} · Inserir {n} {local}, como folha.")
                    self.desenhar(foto, foco=n)
                    if pai is not None:
                        self.passo("inserir", 7, "Na volta da recursão, atualizar as alturas dos ancestrais.")
                        self.passo("inserir", 8, "Verificar o FB dos ancestrais, de baixo para cima.")
                elif tipo == "caso":
                    _, r, he, hd, p, g, caso = evento
                    self.passo("fb", 4, f"FB({r}) = {hd} − {he} = {hd-he:+d}; FB({p}) = {g:+d}. Caso {caso}.", 1.8)
                    linha = {"DD":5, "DE":4, "EE":10, "ED":9}[caso]
                    self.passo("balancear", linha, f"Caso {caso}: a altura e o FB do filho determinam a rotação.", 1.4)
                else:
                    girou = True
                    self.giro(evento)
            if not girou:
                self.animar(self.dizer("Todos os fatores estão entre −1 e +1. Nenhuma rotação."))
                self.pausa(0.65)
        ordem = " < ".join(map(str, sorted(modelo.filhos)))
        self.animar(self.dizer(f"AVL restaurada · raiz {modelo.raiz} · em ordem: {ordem}", GREEN))
        self.pausa(5 if completo else 2.5)
        self.limpar()

    def construct(self):
        self.camera.background_color = BLACK
        self.cartao("Árvores AVL", [
            "Árvores binárias de busca autobalanceadas",
            "Altura e fator de balanceamento · quatro casos de rotação",
            "Implementação em C · exercício resolvido",
        ])
        self.cartao("O que é uma AVL?", [
            "Em cada nó: chaves menores à esquerda, maiores à direita.",
            "A diferença entre as alturas dos dois ramos é no máximo 1.",
            "Após inserir ou remover, verificamos os ancestrais afetados.",
            "Manter a altura em O(log n) mantém a busca em O(log n).",
        ], 5)
        self.cartao("Como calcular o fator de balanceamento?", [
            "Altura da subárvore vazia = 0; altura de uma folha = 1.",
            "altura(n) = 1 + máximo(altura(esq), altura(dir))",
            "FB(n) = altura(dir) − altura(esq)",
            "FB > 0: direita mais alta. FB < 0: esquerda mais alta.",
            "A árvore é AVL se −1 ≤ FB(n) ≤ 1 para todo nó.",
        ], 6)
        self.abrir("Lendo as alturas de baixo para cima")
        m = ModeloAVL()
        for n in (20, 10, 30, 35):
            list(m.inserir(n))
        self.desenhar(m.foto(), foco=20)
        self.passo("atualizar", 2, "Folhas 10 e 35 têm altura 1; o nó 30 tem altura 2.", 2)
        self.passo("fb", 4, "Na raiz 20: altura à direita = 2, à esquerda = 1. FB = 2 − 1 = +1.", 3)
        self.limpar()
        self.cartao("Quatro casos de correção", [
            "DD (RR): FB ≥ +2, filho direito com FB ≥ 0 → esquerda.",
            "DE (RL): FB ≥ +2, filho direito com FB < 0 → direita, esquerda.",
            "EE (LL): FB ≤ −2, filho esquerdo com FB ≤ 0 → direita.",
            "ED (LR): FB ≤ −2, filho esquerdo com FB > 0 → esquerda, direita.",
            "As rotações preservam o percurso em ordem.",
        ], 6)
        for titulo, valores in EXEMPLOS:
            self.sequencia(titulo, valores)
        self.cartao("Exercício · inserção em AVL", [
            "Comece com uma árvore vazia e insira, nesta ordem:",
            "21, 26, 30, 9, 4, 14, 28, 18, 15, 10, 2, 3, 7",
            "Após cada inserção, calcule os fatores dos ancestrais.",
            "Quais rotações ocorrem? Qual é a raiz ao final?",
        ], 9)
        self.sequencia("Exercício · resolução passo a passo", EXERCICIO, completo=True)
        self.cartao("O que uma rotação faz?", [
            "Promove um filho e transfere a subárvore intermediária.",
            "Atualiza as alturas: primeiro quem desce, depois quem sobe.",
            "Retorna a nova raiz para ser ligada pelo chamador.",
            "A ordem das chaves é preservada.",
            "Referência: Estrutura de Dados CCA410 · Aula 06 · FEI.",
        ], 5)