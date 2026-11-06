from tkinter import LEFT, Text

from manim import *
class CreateCircle(Scene):
	def construct(self):
		circle = Circle()
		circle.set_fill(PINK, opacity = 0.5)
		self.play(Create(circle))

class SquareToCircle(Scene):
	def construct(self):
		circle = Circle()
		circle.set_fill(PINK, opacity = 0.5)

		square = Square()
		square.rotate(PI/4)
		self.play(Create(square))
		self.play(Transform(square,circle))
		self.play(FadeOut(square))
class SquareAndCircle(Scene):
	def construct(self):
		circle = Circle()
		circle.set_fill(PINK, opacity = 0.5)

		square = Square()
		square.set_fill(BLUE, opacity = 0.5)
		
		square.next_to(circle, LEFT)
		self.play(Create(circle), Create(square))
class AnimatedSquareToCircle(Scene):
    def construct(self):
        circle = Circle()  # create a circle
        square = Square()  # create a square

        self.play(Create(square))  # show the square on screen
        self.play(square.animate.rotate(PI / 4))  # rotate the square
        self.play(Transform(square, circle))  # transform the square into a circle
        self.play(
            square.animate.set_fill(PINK, opacity=0.5)
        )  # color the circle on screen

class DifferentRotations(Scene):
	def construct(self):
		left_square = Square(color=BLUE, fill_opacity=0.7).shift(0.2*LEFT)
		right_square = Square(color=GREEN, fill_opacity=0.7).shift(0.2*RIGHT)
		left_square.next_to(right_square, LEFT, buff = 0.5)
		self.play(
			left_square.animate.rotate(PI), Rotate(right_square, angle = PI), run_time = 2)
		self.wait()
class TwoTransforms(Scene):
	def transform(self):
		a = Circle()
		b = Square()
		c = Triangle()
		self.play(Transform(a,b))
		self.play(Transform(a,c))
		self.play(FadeOut(a))
	def replacement_transform(self):	
		a = Circle()
		b = Square()
		c = Triangle()
		self.play(ReplacementTransform(a,b))
		self.play(ReplacementTransform(b,c))
		self.play(FadeOut(c))
	def construct(self):
		self.transform()
		self.wait(0.5)
		self.replacement_transform()

class TesteSecoes(Scene):
		def construct(self):
			# Conteúdo de CreateCircle
			circle = Circle()
			circle.set_fill(PINK, opacity=0.5)

			self.play(Create(circle))
			self.wait(1)
			circle.shift(LEFT)
			circle.animate.shift(DOWN)
			self.next_section()
			

			# Conteúdo de TwoTransforms
			self.wait(2)
			a = Circle()
			b = Square()
			c = Triangle()
			self.play(Transform(a, b))
			self.play(Transform(a, c))
			self.play(FadeOut(a))
class HelloWorld(Scene):
    def construct(self):
        text = Text("A árvore AVL é uma árvore na qual todos os seus vértices estão balanceados", color=BLUE , font_size=12, font="Cursive")
        self.add(text)
        self.play(FadeIn(text))
class TextoExercicio(Scene):
    def construct(self):
        titulo = Text("Exemplo", weight = BOLD, font_size = 50)
        titulo.to_edge(UP)
        self.play(Write(titulo))
        texto = Text("Considere a inserção do elemento 20 e a posterior realização das operações de balanceamento (caso sejam necessárias). \n Após essas etapas, ao realizar o percurso na árvore em in-ordem, qual será a sequência de visita dos nós\?", font_size = 20)
        texto.next_to(titulo, DOWN)
        self.play(Write(texto))
        self.wait(10)
        self.play(FadeOut(titulo,texto))

class TentarArvore(Scene):
    def construct(self):
        raio_no = 0.4
        cor_no = WHITE
        cor_aresta = GOLD

        # Estrutura lógica: valor -> [filho esquerdo, filho direito].
        # None representa um filho inexistente.
        filhos = {
            30: [15, 45],
            15: [7, 22],
            45: [None, None],
            7:  [None, None],
            22: [20, None],
            20: [None, None],
        }

        raiz = 30

        # ---------- Operações na estrutura ----------

        def altura(valor):
            if valor is None:
                return 0

            esquerdo, direito = filhos[valor]
            return 1 + max(altura(esquerdo), altura(direito))

        def fator_balanceamento(valor):
            esquerdo, direito = filhos[valor]
            return altura(esquerdo) - altura(direito)

        def rotacionar_esquerda(x):
            y = filhos[x][1]

            if y is None:
                raise ValueError("A rotação exige um filho direito.")

            beta = filhos[y][0]

            # Transfere a subárvore intermediária.
            filhos[x][1] = beta

            # x passa a ser filho esquerdo de y.
            filhos[y][0] = x

            # Nova raiz da subárvore.
            return y

        def rotacionar_direita(y):
            x = filhos[y][0]

            if x is None:
                raise ValueError("A rotação exige um filho esquerdo.")

            beta = filhos[x][1]

            # Transfere a subárvore intermediária.
            filhos[y][0] = beta

            # y passa a ser filho direito de x.
            filhos[x][1] = y

            # Nova raiz da subárvore.
            return x

        # ---------- Objetos visuais ----------

        def criar_no(valor, posicao):
            circulo = Circle(
                radius=raio_no,
                color=cor_no,
                fill_color=BLACK,
                fill_opacity=1,
            )

            texto = Text(
                str(valor),
                weight=BOLD,
                font_size=28,
            )

            return VGroup(circulo, texto).move_to(posicao)

        def criar_aresta(pai, filho):
            return Line(
                nos[pai][0].get_center(),
                nos[filho][0].get_center(),
                buff=raio_no,
                stroke_width=4,
                color=cor_aresta,
            ).set_z_index(-1)

        def calcular_posicoes(raiz_atual):
            posicoes = {}

            def visitar(valor, x, y, distancia):
                if valor is None:
                    return

                posicoes[valor] = RIGHT * x + UP * y
                esquerdo, direito = filhos[valor]

                visitar(
                    esquerdo,
                    x - distancia,
                    y - 1.15,
                    distancia / 2,
                )
                visitar(
                    direito,
                    x + distancia,
                    y - 1.15,
                    distancia / 2,
                )

            visitar(raiz_atual, 0, 1.7, 2.8)
            return posicoes

        def obter_pais(raiz_atual):
            # Cada nó, exceto a raiz, tem uma aresta de entrada.
            pais = {}

            def visitar(valor):
                if valor is None:
                    return

                for filho in filhos[valor]:
                    if filho is not None:
                        pais[filho] = valor
                        visitar(filho)

            visitar(raiz_atual)
            return pais

        def criar_texto(texto, direcao):
            objeto = Text(texto, font_size=23)

            if objeto.width > config.frame_width - 1:
                objeto.scale_to_fit_width(config.frame_width - 1)

            return objeto.to_edge(direcao, buff=0.35)

        posicoes = calcular_posicoes(raiz)

        nos = {
            valor: criar_no(valor, posicoes[valor])
            for valor in filhos
        }

        pais = obter_pais(raiz)

        # As arestas são identificadas pelo filho de destino.
        arestas = {
            filho: criar_aresta(pai, filho)
            for filho, pai in pais.items()
        }

        titulo = criar_texto(
            "Caso LR: FB(30) = 2 e FB(15) = -1",
            UP,
        )
        legenda = criar_texto(
            "FB = altura(esquerda) - altura(direita)",
            DOWN,
        )

        self.play(FadeIn(titulo), FadeIn(legenda))

        self.play(
            LaggedStart(
                *[FadeIn(no) for no in nos.values()],
                lag_ratio=0.15,
            )
        )
        self.play(*[Create(aresta) for aresta in arestas.values()])
        self.wait(2)

        # ---------- Atualização da animação ----------

        def atualizar_desenho(raiz_atual):
            novos_pais = obter_pais(raiz_atual)
            animacoes = []

            # Uma nova raiz perde sua aresta de entrada.
            for filho in list(arestas):
                if filho not in novos_pais:
                    animacoes.append(FadeOut(arestas.pop(filho)))

            # Redireciona as arestas cujo pai mudou.
            # As demais continuam visíveis.
            for filho, pai in novos_pais.items():
                if filho in arestas:
                    if pais.get(filho) != pai:
                        animacoes.append(
                            Transform(
                                arestas[filho],
                                criar_aresta(pai, filho),
                            )
                        )
                else:
                    arestas[filho] = criar_aresta(pai, filho)
                    animacoes.append(Create(arestas[filho]))

            if animacoes:
                self.play(*animacoes)

            pais.clear()
            pais.update(novos_pais)
            self.wait(0.5)

            # Reorganiza o desenho com as novas referências.
            destinos = calcular_posicoes(raiz_atual)

            movimentos = [
                nos[valor].animate.move_to(posicao)
                for valor, posicao in destinos.items()
            ]

            # Mantém cada aresta ligada aos nós durante o movimento.
            for filho, pai in novos_pais.items():
                movimentos.append(
                    UpdateFromFunc(
                        arestas[filho],
                        lambda linha, p=pai, f=filho: linha.become(
                            criar_aresta(p, f)
                        ),
                    )
                )

            self.play(*movimentos, run_time=2)

        # ---------- 1. Rotação à esquerda em 15 ----------

        self.play(
            Transform(
                titulo,
                criar_texto("1. Rotacao a esquerda em 15", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    "15.dir = 20; 22.esq = 15; 30.esq = 22",
                    DOWN,
                ),
            ),
            nos[15][0].animate.set_color(YELLOW),
            nos[22][0].animate.set_color(ORANGE),
        )
        self.wait(1)

        # O retorno da rotação substitui o filho esquerdo de 30.
        filhos[30][0] = rotacionar_esquerda(15)

        atualizar_desenho(raiz)
        self.wait(2)

        # ---------- 2. Rotação à direita em 30 ----------

        self.play(
            Transform(
                titulo,
                criar_texto("2. Rotacao a direita em 30", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    "30.esq = None; 22.dir = 30; raiz = 22",
                    DOWN,
                ),
            ),
            nos[15][0].animate.set_color(WHITE),
            nos[30][0].animate.set_color(YELLOW),
        )
        self.wait(1)

        # Como 30 era a raiz da árvore, atualizamos raiz.
        raiz = rotacionar_direita(raiz)

        atualizar_desenho(raiz)

        self.play(
            nos[30][0].animate.set_color(WHITE),
            nos[22][0].animate.set_color(GREEN),
            Transform(
                titulo,
                criar_texto("Arvore balanceada: raiz = 22", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    f"FB(22) = {fator_balanceamento(22)}; "
                    f"FB(15) = {fator_balanceamento(15)}; "
                    f"FB(30) = {fator_balanceamento(30)}",
                    DOWN,
                ),
            ),
        )
        self.wait(3)

class TextoFormulaFB(Scene):
	def construct(self):
		titulo = Text("Fator de balanceamento", weight = BOLD, font_size = 50)
		titulo.to_edge(UP)
		formula = Tex(r"${F}_b = {h}_d - {h}_e$", font_size = 80)
		self.play(Write(titulo)) #Animação para escrever texto na tela 
		self.wait(1) #Espera um segundo
		self.play(Write(formula)) # Escreve fórmula
		texto = Tex(r"${F}_b$ é o fator de balanceamento \\", r"${h}_d$ é a altura do ramo direito \\", r"${h}_e$ é a altura do ramo esquerdo", font_size = 30)
		texto.shift(DOWN * 3)
		texto.shift(LEFT * 2)
		self.play(Write(texto))
		self.wait(10)
		self.play(FadeOut(titulo))
		self.play(FadeOut(formula))
		self.play(FadeOut(texto))
		self.wait(3)

class TextoTitulo(Scene):
	def construct(self):
		titulo = Text("Árvores AVL", weight = ULTRAHEAVY, font_size = 100)
		cursor = Rectangle(
            color = GREY_A,
            fill_color = GREY_A,
            fill_opacity = 1.0,
            height = 1.1,
            width = 0.5,
        ).move_to(titulo[0])
		self.play(TypeWithCursor(titulo, cursor))
		self.play(Blink(cursor, blinks=5))
		self.wait(5)
		self.play(Blink(cursor, blinks=2))
		self.play(FadeOut(titulo))
		self.remove(cursor)
class TextoExplicacao(Scene):
	def construct(self):
		titulo = Text("O que é uma árvore AVL?", font_size = 50, weight = BOLD)
		titulo.to_edge(UP)
		self.play(Write(titulo))
		texto = Text("Uma árvore AVL é uma árvore autobalanceável, ou seja, segue o seguinte princípio:", font_size = 20)
		self.play(Write(texto))
		texto2 = MarkupText(f'* Um novo nó é inserido na árvore \n * É checado o balanceamento de cada nó \n * <span fgcolor = "{RED}">Se todos os nós tiveram um fator de balanceamento entre -1 e 1 </span>, a árvore está balanceada.', font_size = 20)
		texto2.next_to(texto, DOWN)
		self.play(Write(texto2))
		texto3 = Text("Mas como calcular o fator de balanceamento? ", weight=BOLD, font_size = 20)
		texto3.to_edge(DOWN)
		self.play(Write(texto3))
		self.play(FadeOut(titulo,texto,texto2,texto3))


class CirurgiaSiamesa(Scene):
	def construct(self):
		self.texto_titulo()
		self.texto_explicacao()
		self.texto_formula()
	
	def texto_titulo(self):
		titulo = Text("Árvores AVL", weight = ULTRAHEAVY, font_size = 100)
		cursor = Rectangle(
            color = GREY_A,
            fill_color = GREY_A,
            fill_opacity = 1.0,
            height = 1.1,
            width = 0.5,
        ).move_to(titulo[0])
		self.play(TypeWithCursor(titulo, cursor))
		self.play(Blink(cursor, blinks=5))
		self.play(FadeOut(titulo))
		self.remove(cursor)
	def texto_formula(self):
		titulo = Text("Fator de balanceamento", weight = BOLD, font_size = 50)
		titulo.to_edge(UP)
		formula = Tex(r"${F}_b = {h}_d - {h}_e$", font_size = 80)
		self.play(Write(titulo)) #Animação para escrever texto na tela 
		self.wait(1) #Espera um segundo
		self.play(Write(formula)) # Escreve fórmula
		texto = Tex(r"${F}_b$ é o fator de balanceamento \\", r"${h}_d$ é a altura do ramo direito \\", r"${h}_e$ é a altura do ramo esquerdo", font_size = 30)
		texto.shift(DOWN * 3)
		texto.shift(LEFT * 2)
		self.play(Write(texto))
		self.wait(10)
		self.play(FadeOut(titulo,formula,texto))
		self.wait(3)
	def texto_explicacao(self):
		titulo = Text("O que é uma árvore AVL?", font_size = 50, weight = BOLD)
		titulo.to_edge(UP)
		self.play(Write(titulo))
		texto = Text("Uma árvore AVL é uma árvore autobalanceável, ou seja, segue o seguinte princípio:", font_size = 20)
		self.play(Write(texto))
		texto2 = MarkupText(f'* Um novo nó é inserido na árvore \n * É checado o balanceamento de cada nó \n * <span fgcolor = "{RED}">Se todos os nós tiveram um fator de balanceamento entre -1 e 1 </span>, a árvore está balanceada.', font_size = 20)
		texto2.next_to(texto, DOWN)
		self.play(Write(texto2))
		texto3 = Text("Mas como calcular o fator de balanceamento? ", weight=BOLD, font_size = 20)
		texto3.to_edge(DOWN)
		self.play(Write(texto3))
		self.play(FadeOut(titulo,texto,texto2,texto3), scale=0.5)

from manim import *


class ListaDuplamenteLigada(Scene):
    def construct(self):
        n = 4
        indice_remocao = 1

        largura_no = 2.4
        altura_no = 1.0
        espaco_horizontal = 3.4
        margem = 0.6

        cor_next = GOLD
        cor_prev = BLUE

        # Ajusta o tamanho de acordo com a quantidade de nós.
        largura_total = (
            n * largura_no
            + (n - 1) * (espaco_horizontal - largura_no)
        )

        escala = min(
            1.0,
            (config.frame_width - 2 * margem) / largura_total,
        )

        espaco_horizontal *= escala

        def criar_no(valor, posicao):
            retangulo = Rectangle(
                width=largura_no,
                height=altura_no,
                color=WHITE,
            )

            # Campos: prev | valor | next
            divisao_esquerda = Line(
                [-0.6, -altura_no / 2, 0],
                [-0.6, altura_no / 2, 0],
            )
            divisao_direita = Line(
                [0.6, -altura_no / 2, 0],
                [0.6, altura_no / 2, 0],
            )

            texto = Text(str(valor), font_size=28, weight=BOLD)

            texto_prev = Text(
                "prev", font_size=12, color=cor_prev
            ).move_to(LEFT * 0.9)

            texto_next = Text(
                "next", font_size=12, color=cor_next
            ).move_to(RIGHT * 0.9)

            return VGroup(
                retangulo,
                divisao_esquerda,
                divisao_direita,
                texto,
                texto_prev,
                texto_next,
            ).scale(escala).move_to(posicao)

        def criar_seta(origem, destino, sentido, curva=False):
            afastamento = 0.16 * escala
            folga = 0.04 * escala

            if sentido == "next":
                inicio = (
                    origem[0].get_right()
                    + UP * afastamento
                    + RIGHT * folga
                )
                fim = (
                    destino[0].get_left()
                    + UP * afastamento
                    + LEFT * folga
                )
                cor = cor_next
            else:
                inicio = (
                    origem[0].get_left()
                    + DOWN * afastamento
                    + LEFT * folga
                )
                fim = (
                    destino[0].get_right()
                    + DOWN * afastamento
                    + RIGHT * folga
                )
                cor = cor_prev

            if curva:
                # next passa acima; prev passa abaixo.
                return CurvedArrow(
                    inicio,
                    fim,
                    angle=-PI / 3,
                    color=cor,
                    stroke_width=3,
                    tip_length=0.15 * escala,
                )

            return Arrow(
                inicio,
                fim,
                buff=0,
                color=cor,
                stroke_width=3,
                tip_length=0.15 * escala,
            )

        def criar_ligacao(esquerdo, direito):
            return VGroup(
                criar_seta(esquerdo, direito, "next"),
                criar_seta(direito, esquerdo, "prev"),
            )

        def criar_legenda(texto):
            legenda = Text(texto, font_size=25)

            if legenda.width > config.frame_width - 1:
                legenda.scale_to_fit_width(config.frame_width - 1)

            return legenda.to_edge(UP, buff=0.4)

        def remover_intermediario(nos, setas, indice):
            if not 0 < indice < len(nos) - 1:
                raise ValueError(
                    "Esta função remove apenas nós intermediários."
                )

            anterior = nos[indice - 1]
            removido = nos[indice]
            proximo = nos[indice + 1]

            # Cada ligação contém [next, prev].
            ligacao_esquerda = setas[indice - 1]
            ligacao_direita = setas[indice]

            # Ponteiros dos vizinhos que serão redirecionados.
            next_anterior = ligacao_esquerda[0]
            prev_proximo = ligacao_direita[1]

            # Ponteiros pertencentes ao nó removido.
            prev_removido = ligacao_esquerda[1]
            next_removido = ligacao_direita[0]

            legenda = criar_legenda(
                "Identificar anterior, removido e proximo"
            )

            self.play(
                FadeIn(legenda),
                removido.animate.set_color(RED),
            )
            self.wait(1)

            # 1. anterior.next = proximo
            self.play(
                Transform(
                    legenda,
                    criar_legenda("anterior.next = proximo"),
                ),
                Transform(
                    next_anterior,
                    criar_seta(
                        anterior, proximo, "next", curva=True
                    ),
                ),
            )
            self.wait(1)

            # 2. proximo.prev = anterior
            self.play(
                Transform(
                    legenda,
                    criar_legenda("proximo.prev = anterior"),
                ),
                Transform(
                    prev_proximo,
                    criar_seta(
                        proximo, anterior, "prev", curva=True
                    ),
                ),
            )
            self.wait(1)

            # 3. Os vizinhos já contornam o nó.
            # Agora ele e seus próprios ponteiros podem desaparecer.
            self.play(
                Transform(
                    legenda,
                    criar_legenda("Remover o no desconectado"),
                ),
            )

            self.play(
                FadeOut(removido),
                FadeOut(prev_removido),
                FadeOut(next_removido),
            )

            nos.pop(indice)

            # Reaproveita as duas setas redirecionadas.
            nova_ligacao = VGroup(next_anterior, prev_proximo)

            # Substitui as duas ligações antigas por uma.
            setas[indice - 1:indice + 1] = [nova_ligacao]

            self.wait(1)

            # 4. Organização visual, após concluir a remoção.
            self.play(
                Transform(
                    legenda,
                    criar_legenda("Reorganizar o desenho"),
                ),
            )

            largura_centros = (
                len(nos) - 1
            ) * espaco_horizontal

            destinos = [
                RIGHT * (
                    i * espaco_horizontal - largura_centros / 2
                )
                for i in range(len(nos))
            ]

            # Cópias nas posições finais servem de referência
            # para os destinos das setas.
            nos_destino = [
                no.copy().move_to(posicao)
                for no, posicao in zip(nos, destinos)
            ]

            animacoes = [
                no.animate.move_to(posicao)
                for no, posicao in zip(nos, destinos)
            ]

            # As ligações continuam visíveis durante o movimento.
            for i, ligacao in enumerate(setas):
                animacoes.append(
                    Transform(
                        ligacao,
                        criar_ligacao(
                            nos_destino[i],
                            nos_destino[i + 1],
                        ),
                    )
                )

            self.play(*animacoes, run_time=1.5)
            self.play(FadeOut(legenda))
            self.wait(2)

        # Criação da lista.
        largura_centros = (n - 1) * espaco_horizontal

        posicoes = [
            RIGHT * (
                i * espaco_horizontal - largura_centros / 2
            )
            for i in range(n)
        ]

        nos = [
            criar_no(i, posicoes[i])
            for i in range(n)
        ]

        setas = [
            criar_ligacao(nos[i], nos[i + 1])
            for i in range(n - 1)
        ]

        self.play(FadeIn(nos[0]))

        for i in range(n - 1):
            self.play(
                FadeIn(nos[i + 1]),
                Create(setas[i]),
            )

        self.wait(1)
        remover_intermediario(nos, setas, indice_remocao)

class VerticalLineInSquare(Scene):
    def construct(self):
        # Create a square with a side length of 4 units
        sq = Rectangle()
        
        # Create a vertical line matching the height of the square
        # top edge is UP * 2, bottom edge is DOWN * 2

        texto = Text("5", weight=BOLD, font_size=40)
        texto.move_to(sq.get_center())


        # Group them together so they act as one object
        grouped_shape = VGroup(sq, line1,line2,texto)
        
        # Animate drawing the group on the screen
        self.play(Create(grouped_shape))
        self.wait(1)
class TextoTituloListas(Scene):
	def construct(self):
		titulo = Text("Listas Duplamente Ligadas", weight = ULTRAHEAVY, font_size = 50)
		cursor = Rectangle(
            color = GREY_A,
            fill_color = GREY_A,
            fill_opacity = 1.0,
            height = 1.1,
            width = 0.5,
        ).move_to(titulo[0])
		self.play(TypeWithCursor(titulo, cursor))
		self.play(Blink(cursor, blinks=5))
		self.wait(5)
		self.play(Blink(cursor, blinks=2))
		self.play(FadeOut(titulo))
		self.remove(cursor)
class TextoExplicacaoListas(Scene):
    def construct(self):
        titulo = Text("O que é uma lista duplamente ligada?", font_size = 50, weight = BOLD)
        titulo.to_edge(UP)
        self.play(Write(titulo))
        texto = Text("Uma lista duplamente ligada é uma estrutura de dados linear na qual cada elemento (ou nó) \n contém referências para o próximo e o anterior elemento da lista.",font_size = 20)
        self.play(Write(texto))
        texto2 = MarkupText(f'* Cada nó possui um ponteiro para o próximo nó \n * Cada nó possui um ponteiro para o nó anterior \n * Permite percorrer a lista em ambas as direções', font_size = 20)
        texto2.next_to(texto, DOWN)
        self.play(Write(texto2))
        self.wait(10)
        self.play(FadeOut(titulo,texto,texto2))
class RepresentacaoListas(Scene):
    def construct(self):
        def criar_no(rotulo, posicao):
            """Cria um quadrado com o valor centralizado dentro."""
            retangulo = Rectangle(grid_ystep = 2.8, grid_xstep = 2.0)
            ''' line1 = Line(
            start=retangulo.get_center() + LEFT * 0.85 + DOWN,
            end=retangulo.get_center() + LEFT * 0.85 + UP
        	)
            line2 = Line(
            start=retangulo.get_center() + RIGHT * 0.85 + DOWN,
            end=retangulo.get_center() + RIGHT * 0.85 + UP
        	) '''
            texto = Text(rotulo, weight=BOLD, font_size=28)
            retangulo.move_to(posicao)
            texto.move_to(posicao)
            texto.move_to(RIGHT + posicao)
            texto2 = Text("/", weight=BOLD, font_size=28)
            texto2.move_to(LEFT + posicao)
            return VGroup(retangulo, texto, texto2)
        titulo = Text("Representação de uma lista duplamente ligada", font_size = 40, weight = BOLD)
        titulo.to_edge(UP)
        self.play(Write(titulo))
        no = criar_no("5", LEFT)
        self.play(FadeIn(no))
		#indicadores de cada quadrado
        seta1 = Arrow(
                start=no[0].get_top() + UP + LEFT,
                end=no[0].get_top() + DOWN * 0.5 + LEFT,
                stroke_width=2,
                color=GOLD,
                buff=0.05,
            )
        seta2 = Arrow(
                start=no[0].get_top() + RIGHT + UP,
                end=no[0].get_top() + DOWN * 0.5 + RIGHT,
                stroke_width=2,
                color=GOLD,
                buff=0.05,
            )
        texto1 = Text("Primeiro", weight=BOLD, font_size=20)
        texto1.move_to(seta1.get_top() + LEFT * 0.5 + UP * 0.2)
        texto2 = Text("Quantidade", weight=BOLD, font_size=20)  
        texto2.move_to(seta2.get_top() + RIGHT * 0.5 + UP * 0.2)
        geral = VGroup(no,seta1,seta2,texto1,texto2)
        self.play(Create(geral))
        #texto = Text("A representação de uma lista duplamente ligada pode ser visualizada como uma sequência de nós conectados por ponteiros.",font_size = 20)
        #self.play(Write(texto))
        self.wait(10)
        self.play(FadeOut(titulo,no))

class ExemploSICFEI(Scene):
     def construct(self):
        n = 4
        indice_remocao = 1

        largura_no = 2.4
        altura_no = 1.0
        espaco_horizontal = 3.4
        margem = 0.6

        cor_next = GOLD
        cor_prev = BLUE

        # Ajusta o tamanho de acordo com a quantidade de nós.
        largura_total = (
            n * largura_no
            + (n - 1) * (espaco_horizontal - largura_no)
        )

        escala = min(
            1.0,
            (config.frame_width - 2 * margem) / largura_total,
        )

        espaco_horizontal *= escala

        def criar_no(valor, posicao):
            retangulo = Rectangle(
                width=largura_no,
                height=altura_no,
                color=WHITE,
            )

            # Campos: prev | valor | next
            divisao_esquerda = Line(
                [-0.6, -altura_no / 2, 0],
                [-0.6, altura_no / 2, 0],
            )
            divisao_direita = Line(
                [0.6, -altura_no / 2, 0],
                [0.6, altura_no / 2, 0],
            )

            texto = Text(str(valor), font_size=28, weight=BOLD)

            texto_prev = Text(
                "prev", font_size=12, color=cor_prev
            ).move_to(LEFT * 0.9)

            texto_next = Text(
                "next", font_size=12, color=cor_next
            ).move_to(RIGHT * 0.9)

            return VGroup(
                retangulo,
                divisao_esquerda,
                divisao_direita,
                texto,
                texto_prev,
                texto_next,
            ).scale(escala).move_to(posicao)

        def criar_seta(origem, destino, sentido, curva=False):
            afastamento = 0.16 * escala
            folga = 0.04 * escala

            if sentido == "next":
                inicio = (
                    origem[0].get_right()
                    + UP * afastamento
                    + RIGHT * folga
                )
                fim = (
                    destino[0].get_left()
                    + UP * afastamento
                    + LEFT * folga
                )
                cor = cor_next
            else:
                inicio = (
                    origem[0].get_left()
                    + DOWN * afastamento
                    + LEFT * folga
                )
                fim = (
                    destino[0].get_right()
                    + DOWN * afastamento
                    + RIGHT * folga
                )
                cor = cor_prev

            if curva:
                # next passa acima; prev passa abaixo.
                return CurvedArrow(
                    inicio,
                    fim,
                    angle=-PI / 3,
                    color=cor,
                    stroke_width=3,
                    tip_length=0.15 * escala,
                )

            return Arrow(
                inicio,
                fim,
                buff=0,
                color=cor,
                stroke_width=3,
                tip_length=0.15 * escala,
            )

        def criar_ligacao(esquerdo, direito):
            return VGroup(
                criar_seta(esquerdo, direito, "next"),
                criar_seta(direito, esquerdo, "prev"),
            )

        def criar_legenda(texto):
            legenda = Text(texto, font_size=25)

            if legenda.width > config.frame_width - 1:
                legenda.scale_to_fit_width(config.frame_width - 1)

            return legenda.to_edge(UP, buff=0.4)

        def remover_intermediario(nos, setas, indice):
            if not 0 < indice < len(nos) - 1:
                raise ValueError(
                    "Esta função remove apenas nós intermediários."
                )

            anterior = nos[indice - 1]
            removido = nos[indice]
            proximo = nos[indice + 1]

            # Cada ligação contém [next, prev].
            ligacao_esquerda = setas[indice - 1]
            ligacao_direita = setas[indice]

            # Ponteiros dos vizinhos que serão redirecionados.
            next_anterior = ligacao_esquerda[0]
            prev_proximo = ligacao_direita[1]

            # Ponteiros pertencentes ao nó removido.
            prev_removido = ligacao_esquerda[1]
            next_removido = ligacao_direita[0]

            legenda = criar_legenda(
                "Identificar anterior, removido e proximo"
            )

            self.play(
                FadeIn(legenda),
                removido.animate.set_color(RED),
            )
            self.wait(1)

            # 1. anterior.next = proximo
            self.play(
                Transform(
                    legenda,
                    criar_legenda("anterior.next = proximo"),
                ),
                Transform(
                    next_anterior,
                    criar_seta(
                        anterior, proximo, "next", curva=True
                    ),
                ),
            )
            self.wait(1)

            # 2. proximo.prev = anterior
            self.play(
                Transform(
                    legenda,
                    criar_legenda("proximo.prev = anterior"),
                ),
                Transform(
                    prev_proximo,
                    criar_seta(
                        proximo, anterior, "prev", curva=True
                    ),
                ),
            )
            self.wait(1)

            # 3. Os vizinhos já contornam o nó.
            # Agora ele e seus próprios ponteiros podem desaparecer.
            self.play(
                Transform(
                    legenda,
                    criar_legenda("Remover o no desconectado"),
                ),
            )

            self.play(
                FadeOut(removido),
                FadeOut(prev_removido),
                FadeOut(next_removido),
            )

            nos.pop(indice)

            # Reaproveita as duas setas redirecionadas.
            nova_ligacao = VGroup(next_anterior, prev_proximo)

            # Substitui as duas ligações antigas por uma.
            setas[indice - 1:indice + 1] = [nova_ligacao]

            self.wait(1)

            # 4. Organização visual, após concluir a remoção.
            self.play(
                Transform(
                    legenda,
                    criar_legenda("Reorganizar o desenho"),
                ),
            )

            largura_centros = (
                len(nos) - 1
            ) * espaco_horizontal

            destinos = [
                RIGHT * (
                    i * espaco_horizontal - largura_centros / 2
                )
                for i in range(len(nos))
            ]

            # Cópias nas posições finais servem de referência
            # para os destinos das setas.
            nos_destino = [
                no.copy().move_to(posicao)
                for no, posicao in zip(nos, destinos)
            ]

            animacoes = [
                no.animate.move_to(posicao)
                for no, posicao in zip(nos, destinos)
            ]

            # As ligações continuam visíveis durante o movimento.
            for i, ligacao in enumerate(setas):
                animacoes.append(
                    Transform(
                        ligacao,
                        criar_ligacao(
                            nos_destino[i],
                            nos_destino[i + 1],
                        ),
                    )
                )

            self.play(*animacoes, run_time=1.5)
            self.play(FadeOut(legenda))
            self.wait(2)

        # Criação da lista.
        largura_centros = (n - 1) * espaco_horizontal

        posicoes = [
            RIGHT * (
                i * espaco_horizontal - largura_centros / 2
            )
            for i in range(n)
        ]

        nos = [
            criar_no(i, posicoes[i])
            for i in range(n)
        ]

        setas = [
            criar_ligacao(nos[i], nos[i + 1])
            for i in range(n - 1)
        ]

        self.play(FadeIn(nos[0]))

        for i in range(n - 1):
            self.play(
                FadeIn(nos[i + 1]),
                Create(setas[i]),
            )

        self.wait(1)
        remover_intermediario(nos, setas, indice_remocao)
        raio_no = 0.4
        cor_no = WHITE
        cor_aresta = GOLD

        # Estrutura lógica: valor -> [filho esquerdo, filho direito].
        # None representa um filho inexistente.
        filhos = {
            30: [15, 45],
            15: [7, 22],
            45: [None, None],
            7:  [None, None],
            22: [20, None],
            20: [None, None],
        }

        raiz = 30

        # ---------- Operações na estrutura ----------

        def altura(valor):
            if valor is None:
                return 0

            esquerdo, direito = filhos[valor]
            return 1 + max(altura(esquerdo), altura(direito))

        def fator_balanceamento(valor):
            esquerdo, direito = filhos[valor]
            return altura(esquerdo) - altura(direito)

        def rotacionar_esquerda(x):
            y = filhos[x][1]

            if y is None:
                raise ValueError("A rotação exige um filho direito.")

            beta = filhos[y][0]

            # Transfere a subárvore intermediária.
            filhos[x][1] = beta

            # x passa a ser filho esquerdo de y.
            filhos[y][0] = x

            # Nova raiz da subárvore.
            return y

        def rotacionar_direita(y):
            x = filhos[y][0]

            if x is None:
                raise ValueError("A rotação exige um filho esquerdo.")

            beta = filhos[x][1]

            # Transfere a subárvore intermediária.
            filhos[y][0] = beta

            # y passa a ser filho direito de x.
            filhos[x][1] = y

            # Nova raiz da subárvore.
            return x

        # ---------- Objetos visuais ----------

        def criar_no(valor, posicao):
            circulo = Circle(
                radius=raio_no,
                color=cor_no,
                fill_color=BLACK,
                fill_opacity=1,
            )

            texto = Text(
                str(valor),
                weight=BOLD,
                font_size=28,
            )

            return VGroup(circulo, texto).move_to(posicao)

        def criar_aresta(pai, filho):
            return Line(
                nos[pai][0].get_center(),
                nos[filho][0].get_center(),
                buff=raio_no,
                stroke_width=4,
                color=cor_aresta,
            ).set_z_index(-1)

        def calcular_posicoes(raiz_atual):
            posicoes = {}

            def visitar(valor, x, y, distancia):
                if valor is None:
                    return

                posicoes[valor] = RIGHT * x + UP * y
                esquerdo, direito = filhos[valor]

                visitar(
                    esquerdo,
                    x - distancia,
                    y - 1.15,
                    distancia / 2,
                )
                visitar(
                    direito,
                    x + distancia,
                    y - 1.15,
                    distancia / 2,
                )

            visitar(raiz_atual, 0, 1.7, 2.8)
            return posicoes

        def obter_pais(raiz_atual):
            # Cada nó, exceto a raiz, tem uma aresta de entrada.
            pais = {}

            def visitar(valor):
                if valor is None:
                    return

                for filho in filhos[valor]:
                    if filho is not None:
                        pais[filho] = valor
                        visitar(filho)

            visitar(raiz_atual)
            return pais

        def criar_texto(texto, direcao):
            objeto = Text(texto, font_size=23)

            if objeto.width > config.frame_width - 1:
                objeto.scale_to_fit_width(config.frame_width - 1)

            return objeto.to_edge(direcao, buff=0.35)

        posicoes = calcular_posicoes(raiz)

        nos = {
            valor: criar_no(valor, posicoes[valor])
            for valor in filhos
        }

        pais = obter_pais(raiz)

        # As arestas são identificadas pelo filho de destino.
        arestas = {
            filho: criar_aresta(pai, filho)
            for filho, pai in pais.items()
        }

        titulo = criar_texto(
            "Caso LR: FB(30) = 2 e FB(15) = -1",
            UP,
        )
        legenda = criar_texto(
            "FB = altura(esquerda) - altura(direita)",
            DOWN,
        )

        self.play(FadeIn(titulo), FadeIn(legenda))

        self.play(
            LaggedStart(
                *[FadeIn(no) for no in nos.values()],
                lag_ratio=0.15,
            )
        )
        self.play(*[Create(aresta) for aresta in arestas.values()])
        self.wait(2)

        # ---------- Atualização da animação ----------

        def atualizar_desenho(raiz_atual):
            novos_pais = obter_pais(raiz_atual)
            animacoes = []

            # Uma nova raiz perde sua aresta de entrada.
            for filho in list(arestas):
                if filho not in novos_pais:
                    animacoes.append(FadeOut(arestas.pop(filho)))

            # Redireciona as arestas cujo pai mudou.
            # As demais continuam visíveis.
            for filho, pai in novos_pais.items():
                if filho in arestas:
                    if pais.get(filho) != pai:
                        animacoes.append(
                            Transform(
                                arestas[filho],
                                criar_aresta(pai, filho),
                            )
                        )
                else:
                    arestas[filho] = criar_aresta(pai, filho)
                    animacoes.append(Create(arestas[filho]))

            if animacoes:
                self.play(*animacoes)

            pais.clear()
            pais.update(novos_pais)
            self.wait(0.5)

            # Reorganiza o desenho com as novas referências.
            destinos = calcular_posicoes(raiz_atual)

            movimentos = [
                nos[valor].animate.move_to(posicao)
                for valor, posicao in destinos.items()
            ]

            # Mantém cada aresta ligada aos nós durante o movimento.
            for filho, pai in novos_pais.items():
                movimentos.append(
                    UpdateFromFunc(
                        arestas[filho],
                        lambda linha, p=pai, f=filho: linha.become(
                            criar_aresta(p, f)
                        ),
                    )
                )

            self.play(*movimentos, run_time=2)

        # ---------- 1. Rotação à esquerda em 15 ----------

        self.play(
            Transform(
                titulo,
                criar_texto("1. Rotacao a esquerda em 15", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    "15.dir = 20; 22.esq = 15; 30.esq = 22",
                    DOWN,
                ),
            ),
            nos[15][0].animate.set_color(YELLOW),
            nos[22][0].animate.set_color(ORANGE),
        )
        self.wait(1)

        # O retorno da rotação substitui o filho esquerdo de 30.
        filhos[30][0] = rotacionar_esquerda(15)

        atualizar_desenho(raiz)
        self.wait(2)

        # ---------- 2. Rotação à direita em 30 ----------

        self.play(
            Transform(
                titulo,
                criar_texto("2. Rotacao a direita em 30", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    "30.esq = None; 22.dir = 30; raiz = 22",
                    DOWN,
                ),
            ),
            nos[15][0].animate.set_color(WHITE),
            nos[30][0].animate.set_color(YELLOW),
        )
        self.wait(1)

        # Como 30 era a raiz da árvore, atualizamos raiz.
        raiz = rotacionar_direita(raiz)

        atualizar_desenho(raiz)

        self.play(
            nos[30][0].animate.set_color(WHITE),
            nos[22][0].animate.set_color(GREEN),
            Transform(
                titulo,
                criar_texto("Arvore balanceada: raiz = 22", UP),
            ),
            Transform(
                legenda,
                criar_texto(
                    f"FB(22) = {fator_balanceamento(22)}; "
                    f"FB(15) = {fator_balanceamento(15)}; "
                    f"FB(30) = {fator_balanceamento(30)}",
                    DOWN,
                ),
            ),
        )
        self.wait(3)





class ExemploSICFEI2(Scene):
    def construct(self):
        # Uma única Scene gera um único vídeo.
        self.demonstrar_lista(n=4, indice=1)
        self.play(*[FadeOut(objeto) for objeto in list(self.mobjects)])
        self.wait(0.5)
        self.demonstrar_avl()

    def texto_na_borda(self, texto, direcao, tamanho=25):
        objeto = Text(texto, font_size=tamanho)
        if objeto.width > config.frame_width - 1:
            objeto.scale_to_fit_width(config.frame_width - 1)
        return objeto.to_edge(direcao, buff=0.35)

    def demonstrar_lista(self, n=4, indice=1):
        # A demonstração trata a remoção de um nó intermediário.
        if not 0 < indice < n - 1:
            raise ValueError("Escolha um nó intermediário para remover.")

        largura_no = 2.4
        altura_no = 1.0
        distancia_base = 3.4
        largura_total = largura_no + (n - 1) * distancia_base
        escala = min(1.0, (config.frame_width - 1.2) / largura_total)
        distancia = distancia_base * escala

        titulo = self.texto_na_borda("Lista duplamente ligada", UP)
        legenda = self.texto_na_borda(
            "Dourado: next | Azul: prev", DOWN
        )

        def criar_no(valor, posicao):
            caixa = Rectangle(width=largura_no, height=altura_no)
            divisoes = VGroup(*[
                Line([x, -0.5, 0], [x, 0.5, 0])
                for x in (-0.6, 0.6)
            ])
            valor_texto = Text(str(valor), font_size=28, weight=BOLD)
            prev = Text("prev", font_size=12, color=BLUE).shift(LEFT * 0.9)
            next_ = Text("next", font_size=12, color=GOLD).shift(RIGHT * 0.9)
            return VGroup(caixa, divisoes, valor_texto, prev, next_).scale(
                escala
            ).move_to(posicao)

        def criar_seta(origem, destino, sentido, curva=False):
            afastamento = 0.16 * escala
            folga = 0.04 * escala
            if sentido == "next":
                inicio = origem[0].get_right() + UP * afastamento + RIGHT * folga
                fim = destino[0].get_left() + UP * afastamento + LEFT * folga
                cor = GOLD
            else:
                inicio = origem[0].get_left() + DOWN * afastamento + LEFT * folga
                fim = destino[0].get_right() + DOWN * afastamento + RIGHT * folga
                cor = BLUE
            estilo = dict(color=cor, stroke_width=3, tip_length=0.15 * escala)
            if curva:
                return CurvedArrow(inicio, fim, angle=-PI / 3, **estilo)
            return Arrow(inicio, fim, buff=0, **estilo)

        def criar_ligacao(esquerdo, direito):
            return VGroup(
                criar_seta(esquerdo, direito, "next"),
                criar_seta(direito, esquerdo, "prev"),
            )

        def posicoes(quantidade):
            return [
                RIGHT * ((i - (quantidade - 1) / 2) * distancia)
                for i in range(quantidade)
            ]

        nos = [criar_no(i, p) for i, p in enumerate(posicoes(n))]
        setas = [criar_ligacao(nos[i], nos[i + 1]) for i in range(n - 1)]

        # Relações lógicas independentes das posições no desenho.
        ponteiros = {
            i: {"prev": i - 1 if i > 0 else None,
                "next": i + 1 if i < n - 1 else None}
            for i in range(n)
        }

        self.play(FadeIn(titulo), FadeIn(legenda), FadeIn(nos[0]))
        for i in range(n - 1):
            self.play(Create(setas[i]), FadeIn(nos[i + 1]))
        self.wait(1)

        anterior_valor = ponteiros[indice]["prev"]
        proximo_valor = ponteiros[indice]["next"]
        anterior, removido, proximo = nos[indice - 1:indice + 2]
        next_anterior, prev_removido = setas[indice - 1]
        next_removido, prev_proximo = setas[indice]

        self.play(
            removido.animate.set_color(RED),
            Transform(legenda, self.texto_na_borda(
                "Identificar anterior, removido e proximo", DOWN
            )),
        )
        self.wait(1)

        # Primeiro redireciona o ponteiro next do vizinho anterior.
        ponteiros[anterior_valor]["next"] = proximo_valor
        self.play(
            Transform(legenda, self.texto_na_borda(
                "anterior.next = proximo", DOWN
            )),
            Transform(next_anterior, criar_seta(
                anterior, proximo, "next", curva=True
            )),
        )
        self.wait(1)

        # Depois redireciona o ponteiro prev do próximo vizinho.
        ponteiros[proximo_valor]["prev"] = anterior_valor
        self.play(
            Transform(legenda, self.texto_na_borda(
                "proximo.prev = anterior", DOWN
            )),
            Transform(prev_proximo, criar_seta(
                proximo, anterior, "prev", curva=True
            )),
        )
        self.wait(1)

        self.play(Transform(legenda, self.texto_na_borda(
            "Remover o no desconectado", DOWN
        )))
        self.play(
            FadeOut(removido), FadeOut(prev_removido), FadeOut(next_removido)
        )
        del ponteiros[indice]
        nos.pop(indice)
        setas[indice - 1:indice + 1] = [VGroup(next_anterior, prev_proximo)]
        self.wait(1)

        self.play(Transform(legenda, self.texto_na_borda(
            "Reorganizar o desenho", DOWN
        )))
        destinos = posicoes(len(nos))
        referencias = [no.copy().move_to(p) for no, p in zip(nos, destinos)]
        animacoes = [no.animate.move_to(p) for no, p in zip(nos, destinos)]
        animacoes.extend(
            Transform(ligacao, criar_ligacao(referencias[i], referencias[i + 1]))
            for i, ligacao in enumerate(setas)
        )
        self.play(*animacoes, run_time=1.5)
        self.play(Transform(legenda, self.texto_na_borda(
            "Os vizinhos agora apontam um para o outro", DOWN
        )))
        self.wait(2)

    def demonstrar_avl(self):
        raio_no = 0.4

        # valor -> [filho esquerdo, filho direito]
        filhos = {
            30: [15, 45],
            15: [7, 22],
            45: [None, None],
            7: [None, None],
            22: [20, None],
            20: [None, None],
        }
        raiz = 30

        def altura(valor):
            if valor is None:
                return 0
            esquerdo, direito = filhos[valor]
            return 1 + max(altura(esquerdo), altura(direito))

        def fator_balanceamento(valor):
            esquerdo, direito = filhos[valor]
            return altura(esquerdo) - altura(direito)

        def rotacionar_esquerda(x):
            y = filhos[x][1]
            if y is None:
                raise ValueError("A rotação exige um filho direito.")
            beta = filhos[y][0]
            filhos[x][1] = beta
            filhos[y][0] = x
            return y

        def rotacionar_direita(y):
            x = filhos[y][0]
            if x is None:
                raise ValueError("A rotação exige um filho esquerdo.")
            beta = filhos[x][1]
            filhos[y][0] = beta
            filhos[x][1] = y
            return x

        def calcular_posicoes(raiz_atual):
            resultado = {}

            def visitar(valor, x, y, distancia):
                if valor is None:
                    return
                resultado[valor] = RIGHT * x + UP * y
                esquerdo, direito = filhos[valor]
                visitar(esquerdo, x - distancia, y - 1.15, distancia / 2)
                visitar(direito, x + distancia, y - 1.15, distancia / 2)

            visitar(raiz_atual, 0, 1.7, 2.8)
            return resultado

        def obter_pais(raiz_atual):
            resultado = {}

            def visitar(valor):
                for filho in filhos[valor]:
                    if filho is not None:
                        resultado[filho] = valor
                        visitar(filho)

            visitar(raiz_atual)
            return resultado

        def criar_no(valor, posicao):
            circulo = Circle(
                radius=raio_no, color=WHITE,
                fill_color=BLACK, fill_opacity=1,
            )
            texto = Text(str(valor), weight=BOLD, font_size=28)
            return VGroup(circulo, texto).move_to(posicao)

        def criar_aresta(pai, filho):
            return Line(
                nos[pai][0].get_center(), nos[filho][0].get_center(),
                buff=raio_no, stroke_width=4, color=GOLD,
            ).set_z_index(-1)

        posicoes = calcular_posicoes(raiz)
        nos = {valor: criar_no(valor, posicoes[valor]) for valor in filhos}
        pais = obter_pais(raiz)
        arestas = {
            filho: criar_aresta(pai, filho) for filho, pai in pais.items()
        }
        titulo = self.texto_na_borda("Arvore AVL: caso LR", UP)
        legenda = self.texto_na_borda(
            "FB = altura(esquerda) - altura(direita)", DOWN
        )
        self.play(FadeIn(titulo), FadeIn(legenda))
        self.play(LaggedStart(
            *[FadeIn(no) for no in nos.values()], lag_ratio=0.15
        ))
        self.play(*[Create(aresta) for aresta in arestas.values()])
        self.play(Transform(legenda, self.texto_na_borda(
            "FB(30) = 2; FB(15) = -1: rotacao dupla LR", DOWN
        )))
        self.wait(2)

        def atualizar_desenho(raiz_atual):
            novos_pais = obter_pais(raiz_atual)
            animacoes = []
            for filho in list(arestas):
                if filho not in novos_pais:
                    animacoes.append(FadeOut(arestas.pop(filho)))
            for filho, pai in novos_pais.items():
                if filho in arestas:
                    if pais.get(filho) != pai:
                        animacoes.append(Transform(
                            arestas[filho], criar_aresta(pai, filho)
                        ))
                else:
                    arestas[filho] = criar_aresta(pai, filho)
                    animacoes.append(Create(arestas[filho]))
            if animacoes:
                self.play(*animacoes)
            pais.clear()
            pais.update(novos_pais)
            self.wait(0.5)

            destinos = calcular_posicoes(raiz_atual)
            movimentos = [
                nos[valor].animate.move_to(posicao)
                for valor, posicao in destinos.items()
            ]
            for filho, pai in novos_pais.items():
                movimentos.append(UpdateFromFunc(
                    arestas[filho],
                    lambda linha, p=pai, f=filho: linha.become(criar_aresta(p, f)),
                ))
            self.play(*movimentos, run_time=2)

        self.play(
            Transform(titulo, self.texto_na_borda(
                "1. Rotacao a esquerda em 15", UP
            )),
            Transform(legenda, self.texto_na_borda(
                "15.dir = 20; 22.esq = 15; 30.esq = 22", DOWN
            )),
            nos[15][0].animate.set_color(YELLOW),
            nos[22][0].animate.set_color(ORANGE),
        )
        self.wait(1)
        filhos[30][0] = rotacionar_esquerda(15)
        atualizar_desenho(raiz)
        self.wait(2)

        self.play(
            Transform(titulo, self.texto_na_borda(
                "2. Rotacao a direita em 30", UP
            )),
            Transform(legenda, self.texto_na_borda(
                "30.esq = None; 22.dir = 30; raiz = 22", DOWN
            )),
            nos[15][0].animate.set_color(WHITE),
            nos[30][0].animate.set_color(YELLOW),
        )
        self.wait(1)
        raiz = rotacionar_direita(raiz)
        atualizar_desenho(raiz)
        self.play(
            nos[30][0].animate.set_color(WHITE),
            nos[22][0].animate.set_color(GREEN),
            Transform(titulo, self.texto_na_borda(
                "Arvore balanceada: raiz = 22", UP
            )),
            Transform(legenda, self.texto_na_borda(
                f"FB(22) = {fator_balanceamento(22)}; "
                f"FB(15) = {fator_balanceamento(15)}; "
                f"FB(30) = {fator_balanceamento(30)}", DOWN
            )),
        )
        self.wait(3)

"""Nove exemplos com C sincronizado.

manim -pqh lista_operacoes_c.py ListaOperacoesC
manim -pql lista_operacoes_c.py ListaPreviaC

Cada exemplo parte de 10 <-> 20 <-> 30 <-> 40.
pos=None significa inserir/mover para o fim; pos e um no, nao um indice.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass(eq=False)
class No:
    valor: int
    prev: Optional["No"] = None
    next: Optional["No"] = None


@dataclass
class Passo:
    linha: str
    texto: str
    pagina: str
    criado: Optional[No] = None
    apagado: Optional[No] = None


class ModeloLista:
    """Referencias reais dirigem o desenho. Cada yield sucede uma instrucao."""

    def __init__(self, valores=(10, 20, 30, 40)):
        self.nos = [No(v) for v in valores]
        self.head = self.nos[0] if self.nos else None
        self.tail = self.nos[-1] if self.nos else None
        self.locais = {}
        for i, no in enumerate(self.nos):
            no.prev = self.nos[i - 1] if i else None
            no.next = self.nos[i + 1] if i + 1 < len(self.nos) else None

    def sequencia(self):
        ordem, vistos = [], set()
        no = self.head
        while no is not None:
            assert no not in vistos, "Ciclo na cadeia next"
            vistos.add(no)
            ordem.append(no)
            no = no.next
        return ordem

    def verificar(self):
        ordem = self.sequencia()
        assert len(ordem) == len(self.nos)
        assert set(ordem) == set(self.nos)
        assert (ordem[0] if ordem else None) is self.head
        assert (ordem[-1] if ordem else None) is self.tail
        for i, no in enumerate(ordem):
            assert no.prev is (ordem[i - 1] if i else None)
            assert no.next is (ordem[i + 1] if i + 1 < len(ordem) else None)
        inversa, no = [], self.tail
        while no is not None:
            assert no not in inversa, "Ciclo na cadeia prev"
            inversa.append(no)
            no = no.prev
        assert inversa == ordem[::-1]
        return [no.valor for no in ordem]

    def inserir_antes(self, pos, valor):
        assert pos is None or pos in self.nos
        self.locais = {"pos": pos}
        n = No(valor)
        self.nos.append(n)
        self.locais["n"] = n
        yield Passo("novo", "Alocar o novo no; prev e next comecam nulos.", "inserir", criado=n)
        a = pos.prev if pos is not None else self.tail
        self.locais["a"] = a
        yield Passo("a", "Guardar o vizinho anterior em a.", "inserir")
        b = pos
        self.locais["b"] = b
        yield Passo("b", "Guardar em b o no que ficara depois do novo.", "inserir")
        n.prev = a
        yield Passo("prev", "O prev do novo no aponta para a.", "inserir")
        n.next = b
        yield Passo("next", "O next do novo no aponta para b.", "inserir")
        if a is not None:
            a.next = n
            yield Passo("a_next", "Redirecionar o next do vizinho anterior.", "inserir")
        else:
            self.head = n
            yield Passo("head", "Nao ha anterior: o novo no passa a ser head.", "inserir")
        if b is not None:
            b.prev = n
            yield Passo("b_prev", "Redirecionar o prev do proximo vizinho.", "inserir")
        else:
            self.tail = n
            yield Passo("tail", "Nao ha proximo: o novo no passa a ser tail.", "inserir")
        self.verificar()

    def remover(self, p):
        self.locais = {"p": p}
        if p is None:
            yield Passo("guarda", "Ponteiro nulo: nenhuma remocao.", "remover")
            return
        assert p in self.nos
        a = p.prev
        self.locais["a"] = a
        yield Passo("a", "Guardar p->prev antes de alterar a lista.", "remover")
        b = p.next
        self.locais["b"] = b
        yield Passo("b", "Guardar p->next antes de alterar a lista.", "remover")
        if a is not None:
            a.next = b
            yield Passo("a_next", "O next de a passa a contornar p.", "remover")
        else:
            self.head = b
            yield Passo("head", "p era o primeiro: atualizar head.", "remover")
        if b is not None:
            b.prev = a
            yield Passo("b_prev", "O prev de b passa a contornar p.", "remover")
        else:
            self.tail = a
            yield Passo("tail", "p era o ultimo: atualizar tail.", "remover")
        self.nos.remove(p)
        self.locais.pop("p", None)
        yield Passo("liberar", "So agora liberar p e seus campos de ponteiro.", "remover", apagado=p)
        self.verificar()

    def mover_antes(self, p, pos):
        self.locais = {"p": p, "pos": pos}
        if p is None or p is pos or p.next is pos:
            yield Passo("guarda", "O no ja esta nessa posicao: nada a fazer.", "mover1")
            return
        assert p in self.nos and (pos is None or pos in self.nos)
        a = p.prev
        self.locais["a"] = a
        yield Passo("a", "Guardar o anterior na posicao de origem.", "mover1")
        b = p.next
        self.locais["b"] = b
        yield Passo("b", "Guardar o proximo na posicao de origem.", "mover1")
        if a is not None:
            a.next = b
            yield Passo("a_next", "Desconectar p: o next de a contorna p.", "mover1")
        else:
            self.head = b
            yield Passo("head", "p sai do comeco: atualizar head.", "mover1")
        if b is not None:
            b.prev = a
            yield Passo("b_prev", "Desconectar p: o prev de b contorna p.", "mover1")
        else:
            self.tail = a
            yield Passo("tail", "p sai do fim: atualizar tail.", "mover1")
        # Vizinhos do destino calculados DEPOIS da desconexao.
        b = pos
        self.locais["b"] = b
        yield Passo("b", "Definir o proximo vizinho no destino.", "mover2")
        a = b.prev if b is not None else self.tail
        self.locais["a"] = a
        yield Passo("a", "Definir o anterior no destino, apos desconectar p.", "mover2")
        p.prev = a
        yield Passo("prev", "Religar o prev de p ao novo anterior.", "mover2")
        p.next = b
        yield Passo("next", "Religar o next de p ao novo proximo.", "mover2")
        if a is not None:
            a.next = p
            yield Passo("a_next", "O novo anterior passa a apontar para p.", "mover2")
        else:
            self.head = p
            yield Passo("head", "Destino no comeco: p passa a ser head.", "mover2")
        if b is not None:
            b.prev = p
            yield Passo("b_prev", "O novo proximo passa a apontar para p.", "mover2")
        else:
            self.tail = p
            yield Passo("tail", "Destino no fim: p passa a ser tail.", "mover2")
        self.verificar()


# Chaves das linhas ligam o C a cada instrucao executada pelo modelo.
CODIGO = {
    "inserir": [
        ("", "void inserir_antes(Lista *l, No *pos, int valor) {"),
        ("novo", "  No *n = criar_no(valor);"),
        ("a", "  No *a = pos ? pos->prev : l->tail;"),
        ("b", "  No *b = pos;"),
        ("prev", "  n->prev = a;"), ("next", "  n->next = b;"),
        ("a_next", "  if (a) a->next = n;"), ("head", "  else l->head = n;"),
        ("b_prev", "  if (b) b->prev = n;"), ("tail", "  else l->tail = n;"),
        ("", "}"),
    ],
    "remover": [
        ("", "void remover(Lista *l, No *p) {"), ("guarda", "  if (!p) return;"),
        ("a", "  No *a = p->prev;"), ("b", "  No *b = p->next;"),
        ("a_next", "  if (a) a->next = b;"), ("head", "  else l->head = b;"),
        ("b_prev", "  if (b) b->prev = a;"), ("tail", "  else l->tail = a;"),
        ("liberar", "  free(p);"), ("", "}"),
    ],
    "mover1": [
        ("", "void mover_antes(Lista *l, No *p, No *pos) {"),
        ("", "  // 1/2: desconectar da origem"),
        ("guarda", "  if (!p || p == pos || p->next == pos)"),
        ("", "    return;"),
        ("a", "  No *a = p->prev;"), ("b", "  No *b = p->next;"),
        ("a_next", "  if (a) a->next = b;"), ("head", "  else l->head = b;"),
        ("b_prev", "  if (b) b->prev = a;"), ("tail", "  else l->tail = a;"),
        ("", "  // continua na proxima pagina"),
    ],
    "mover2": [
        ("", "  // 2/2: religar no destino"), ("b", "  b = pos;"),
        ("a", "  a = b ? b->prev : l->tail;"),
        ("prev", "  p->prev = a;"), ("next", "  p->next = b;"),
        ("a_next", "  if (a) a->next = p;"), ("head", "  else l->head = p;"),
        ("b_prev", "  if (b) b->prev = p;"), ("tail", "  else l->tail = p;"),
        ("", "}"),
    ],
}

CASOS = [
    ("Insercao no comeco", "inserir", 0, 5, [5, 10, 20, 30, 40]),
    ("Insercao no meio", "inserir", 2, 25, [10, 20, 25, 30, 40]),
    ("Insercao no fim", "inserir", None, 50, [10, 20, 30, 40, 50]),
    ("Remocao no comeco", "remover", 0, None, [20, 30, 40]),
    ("Remocao no meio", "remover", 1, None, [10, 30, 40]),
    ("Remocao no fim", "remover", 3, None, [10, 20, 30]),
    ("Mover do fim para o comeco", "mover", 3, 0, [40, 10, 20, 30]),
    ("Mover do comeco para o meio", "mover", 0, 3, [20, 30, 10, 40]),
    ("Mover do meio para o fim", "mover", 1, None, [10, 30, 40, 20]),
]

# A parte logica acima nao depende do Manim.
from manim import *
import numpy as np
import os


class ListaOperacoesC(Scene):
    """Uma Scene e um video com nove capitulos independentes."""

    TEMPO = 1.0
    FUNDO = "#101725"

    def animar(self, *animacoes, duracao=0.55):
        self.play(*animacoes, run_time=duracao * self.TEMPO)

    def pausa(self, segundos=0.5):
        self.wait(segundos * self.TEMPO)

    def texto(self, conteudo, tamanho=22, cor=WHITE, largura=None, mono=False):
        texto = Text(conteudo, font="Consolas" if mono else "Arial",
                     font_size=tamanho, color=cor, disable_ligatures=True)
        if largura and texto.width > largura:
            texto.scale_to_fit_width(largura)
        return texto

    def construct(self):
        self.demonstrar_listas()

    def demonstrar_listas(self):
        self.camera.background_color = self.FUNDO
        self.fw, self.fh = config.frame_width, config.frame_height
        self.cx = -self.fw * 0.25
        self.dx = self.fw * 0.46
        self.base_y = 0.1
        self.no_w = min(1.0, self.dx / 6.1)
        self.no_h = 0.72
        # Opcao de verificacao: LISTA_CASO=1..9 renderiza um so capitulo.
        caso_unico = os.environ.get("LISTA_CASO")
        indices = [int(caso_unico) - 1] if caso_unico else range(len(CASOS))
        for indice in indices:
            if self.mobjects:
                self.animar(*[FadeOut(m) for m in list(self.mobjects)], duracao=0.35)
                self.clear()
            self.executar_caso(indice)

    def posicoes(self, ordem):
        passo = min(1.4, (self.dx - 1.8) / max(1, len(ordem) - 1))
        return {
            no: np.array([self.cx + (i - (len(ordem) - 1) / 2) * passo,
                          self.base_y, 0])
            for i, no in enumerate(ordem)
        }

    def criar_no_visual(self, no, posicao):
        w, h = self.no_w, self.no_h
        caixa = RoundedRectangle(
            width=w, height=h, corner_radius=0.06,
            color="#CBD5E1", stroke_width=2,
            fill_color="#1E293B", fill_opacity=1,
        )
        divisoes = VGroup(*[
            Line([x, -h / 2, 0], [x, h / 2, 0], color="#64748B", stroke_width=1)
            for x in (-w * 0.27, w * 0.27)
        ])
        valor = self.texto(str(no.valor), 22, largura=w * 0.48)
        prev = self.texto("P", 11, BLUE_B).shift(LEFT * w * 0.385)
        next_ = self.texto("N", 11, GOLD).shift(RIGHT * w * 0.385)
        return VGroup(caixa, divisoes, valor, prev, next_).move_to(posicao).set_z_index(3)

    def painel_codigo(self, pagina):
        if self.pagina == pagina:
            return
        anterior = self.codigo
        if self.destaque is not None:
            self.remove(self.destaque)
            self.destaque = None
        grupo = VGroup()
        self.linhas_codigo = {}
        for i, (chave, fonte) in enumerate(CODIGO[pagina]):
            sem_recuo = fonte.lstrip()
            recuo = len(fonte) - len(sem_recuo)
            cor = "#94A3B8" if sem_recuo.startswith("//") else "#E2E8F0"
            linha = self.texto(sem_recuo, 17, cor, mono=True)
            linha.move_to([self.codigo_x + recuo * 0.075, 1.75 - i * 0.30, 0], aligned_edge=LEFT)
            grupo.add(linha)
            if chave:
                self.linhas_codigo[chave] = linha
        if grupo.width > self.painel_w - 0.45:
            ancora = np.array([self.codigo_x, 1.75, 0])
            grupo.scale((self.painel_w - 0.45) / grupo.width, about_point=ancora)
        grupo.set_z_index(2)
        self.codigo, self.pagina = grupo, pagina
        if anterior is None:
            self.animar(FadeIn(grupo), duracao=0.25)
        else:
            self.animar(FadeOut(anterior), FadeIn(grupo), duracao=0.25)

    def destacar(self, linha):
        alvo = self.linhas_codigo[linha]
        retangulo = RoundedRectangle(
            width=self.painel_w - 0.24, height=0.27,
            corner_radius=0.035, stroke_color=GOLD, stroke_width=1,
            fill_color=GOLD, fill_opacity=0.12,
        ).move_to([self.painel_cx, alvo.get_y(), 0]).set_z_index(1)
        if self.destaque is None:
            self.destaque = retangulo
            return FadeIn(self.destaque)
        return Transform(self.destaque, retangulo)

    def texto_contexto(self):
        def valor(no):
            return "NULL" if no is None else str(no.valor)
        partes = [f"{nome}={valor(no)}" for nome, no in self.modelo.locais.items()]
        return self.texto("  ".join(partes) or "Lista inicial: 10, 20, 30, 40", 19,
                          largura=self.dx - 0.1).move_to([self.cx, 2.0, 0])

    def descricao_ponteiros(self):
        descricao = {("head", None): self.modelo.head, ("tail", None): self.modelo.tail}
        for no in self.modelo.nos:
            descricao[(no, "prev")] = no.prev
            descricao[(no, "next")] = no.next
        return descricao

    def desenhar_ponteiro(self, chave, destino):
        origem, campo = chave
        externo = isinstance(origem, str)
        if externo:
            ancora = self.head_label if origem == "head" else self.tail_label
            inicio = ancora.get_bottom() + DOWN * 0.04
            cor = GREEN_B if origem == "head" else TEAL_B
            fim = (self.visuais[destino][0].get_top() + UP * 0.04
                   if destino is not None else inicio + DOWN * 0.42)
            arco = 0
        else:
            caixa = self.visuais[origem][0]
            sinal = 1 if campo == "next" else -1
            cor = GOLD if campo == "next" else BLUE_B
            inicio = (caixa.get_right() if sinal == 1 else caixa.get_left())
            inicio = inicio + UP * (0.15 * sinal) + RIGHT * (0.025 * sinal)
            if destino is None:
                fim = inicio + RIGHT * (0.32 * sinal)
                arco = 0
            else:
                caixa_destino = self.visuais[destino][0]
                fim = (caixa_destino.get_left() if sinal == 1 else caixa_destino.get_right())
                fim = fim + UP * (0.15 * sinal) - RIGHT * (0.025 * sinal)
                longo = abs(fim[0] - inicio[0]) > 1.3
                desnivel = abs(fim[1] - inicio[1]) > 0.1
                curvatura = PI / 3 if longo else (PI / 8 if desnivel else 0)
                direcao_x = 1 if fim[0] >= inicio[0] else -1
                arco = -sinal * direcao_x * curvatura
        seta = Arrow(inicio, fim, buff=0, path_arc=arco, color=cor,
                     stroke_width=2.4, tip_length=0.095,
                     max_tip_length_to_length_ratio=0.3)
        grupo = VGroup(seta)
        if destino is None:
            null = self.texto("NULL", 11, cor)
            null.next_to(fim, DOWN, buff=0.04)
            grupo.add(null)
        return grupo.set_z_index(1)

    def sincronizar_ponteiros(self):
        novos = self.descricao_ponteiros()
        animacoes = []
        for chave in list(self.ponteiros):
            if chave not in novos:
                animacoes.append(FadeOut(self.ponteiros.pop(chave)))
        for chave, destino in novos.items():
            if chave not in self.ponteiros:
                visual = self.desenhar_ponteiro(chave, destino)
                self.ponteiros[chave] = visual
                animacoes.append(FadeIn(visual))
            elif self.destinos_anteriores.get(chave) is not destino:
                animacoes.append(Transform(
                    self.ponteiros[chave], self.desenhar_ponteiro(chave, destino)
                ))
        self.destinos_anteriores = novos
        return animacoes

    def mover_visuais(self, destinos, duracao=0.9):
        animacoes = [self.visuais[no].animate.move_to(p) for no, p in destinos.items()]
        for chave, destino in self.descricao_ponteiros().items():
            animacoes.append(UpdateFromFunc(
                self.ponteiros[chave],
                lambda objeto, c=chave, d=destino: objeto.become(self.desenhar_ponteiro(c, d)),
            ))
        self.animar(*animacoes, duracao=duracao)

    def executar_caso(self, indice):
        nome, operacao, origem, argumento, esperado = CASOS[indice]
        self.modelo = ModeloLista()
        self.visuais = {
            no: self.criar_no_visual(no, posicao)
            for no, posicao in self.posicoes(self.modelo.nos).items()
        }
        self.codigo = self.pagina = self.destaque = None
        self.ponteiros = {}
        self.destinos_anteriores = {}
        self.painel_w = self.fw * 0.46
        self.painel_cx = self.fw * 0.25
        self.codigo_x = self.painel_cx - self.painel_w / 2 + 0.20

        titulo = self.texto(f"{indice + 1}/9  |  {nome}", 30, largura=self.fw - 0.8)
        titulo.move_to([0, self.fh / 2 - 0.45, 0])
        subtitulo = self.texto("Cada exemplo reinicia a mesma lista.", 17, "#94A3B8")
        subtitulo.move_to([self.cx, 2.65, 0])
        fundo_codigo = RoundedRectangle(
            width=self.painel_w, height=5.45, corner_radius=0.12,
            stroke_color="#334155", fill_color="#172133", fill_opacity=1,
        ).move_to([self.painel_cx, 0, 0]).set_z_index(0)
        nome_painel = self.texto("C  |  instrucao executada em destaque", 18, "#94A3B8",
                                  largura=self.painel_w - 0.4)
        nome_painel.move_to([self.painel_cx, 2.37, 0])
        self.head_label = self.texto("head", 19, GREEN_B).move_to([self.cx - 1.6, 1.2, 0])
        self.tail_label = self.texto("tail", 19, TEAL_B).move_to([self.cx + 1.6, 1.2, 0])
        self.contexto = self.texto_contexto()
        legenda = self.texto("P = prev (azul)     N = next (dourado)", 16,
                             "#94A3B8", largura=self.dx)
        legenda.move_to([self.cx, -2.5, 0])
        self.estado_texto = self.texto("Observar a lista e seus ponteiros.", 22,
                                     largura=self.fw - 0.8).move_to([0, -3.22, 0])
        self.animar(*[FadeIn(m) for m in [
            titulo, subtitulo, fundo_codigo, nome_painel, self.head_label,
            self.tail_label, self.contexto, legenda, self.estado_texto,
            *self.visuais.values(),
        ]])
        self.animar(*self.sincronizar_ponteiros())

        base = list(self.modelo.nos)
        if operacao == "inserir":
            pos = base[origem] if origem is not None else None
            operacoes = self.modelo.inserir_antes(pos, argumento)
            chamada = f"inserir_antes(&lista, pos, {argumento});  // pos={pos.valor if pos else 'NULL'}"
            pagina_inicial = "inserir"
            foco = None
            pos_novo = self.cx if pos is None else self.visuais[pos].get_x()
        elif operacao == "remover":
            foco = base[origem]
            operacoes = self.modelo.remover(foco)
            chamada = f"remover(&lista, p);  // p aponta para {foco.valor}"
            pagina_inicial = "remover"
        else:
            foco = base[origem]
            pos = base[argumento] if argumento is not None else None
            operacoes = self.modelo.mover_antes(foco, pos)
            chamada = f"mover_antes(&lista, p, pos); // p={foco.valor}, pos={pos.valor if pos else 'NULL'}"
            pagina_inicial = "mover1"
        self.chamada = self.texto(chamada, 16, "#C4B5FD", largura=self.painel_w - 0.4,
                                  mono=True).move_to([self.painel_cx, -2.38, 0])
        self.animar(FadeIn(self.chamada), duracao=0.25)
        self.painel_codigo(pagina_inicial)
        if foco is not None:
            self.animar(self.visuais[foco][0].animate.set_color(ORANGE))
        self.pausa(1)

        for passo in operacoes:
            mudou_pagina = passo.pagina != self.pagina
            if mudou_pagina and operacao == "mover":
                # Movimento apenas visual: o no ja esta desconectado,
                # continua alocado e ainda conserva seus campos reais.
                self.animar(Transform(self.estado_texto, self.texto(
                    "No desconectado, ainda alocado: preparar o destino.", 22,
                    largura=self.fw - 0.8).move_to([0, -3.22, 0])))
                self.mover_visuais({foco: np.array([self.visuais[foco].get_x(), -1.35, 0])})
            self.painel_codigo(passo.pagina)
            animacoes = [
                self.destacar(passo.linha),
                Transform(self.contexto, self.texto_contexto()),
                Transform(self.estado_texto, self.texto(
                    passo.texto, 22, largura=self.fw - 0.8
                ).move_to([0, -3.22, 0])),
            ]
            if passo.criado is not None:
                self.visuais[passo.criado] = self.criar_no_visual(
                    passo.criado, np.array([pos_novo, -1.35, 0])
                )
                self.visuais[passo.criado][0].set_color(GREEN_B)
                animacoes.append(FadeIn(self.visuais[passo.criado]))
            animacoes.extend(self.sincronizar_ponteiros())
            if passo.apagado is not None:
                animacoes.append(FadeOut(self.visuais.pop(passo.apagado)))
            self.animar(*animacoes, duracao=0.65)
            self.pausa(0.65)

        assert self.modelo.verificar() == esperado
        if self.destaque is not None:
            self.animar(FadeOut(self.destaque), duracao=0.2)
            self.destaque = None
        self.animar(Transform(self.estado_texto, self.texto(
            "Ponteiros atualizados. Agora, apenas organizar o desenho.", 22,
            largura=self.fw - 0.8
        ).move_to([0, -3.22, 0])))
        self.mover_visuais(self.posicoes(self.modelo.sequencia()), duracao=1.2)
        self.animar(*[visual[0].animate.set_color("#CBD5E1") for visual in self.visuais.values()])
        resultado = " <-> ".join(map(str, esperado))
        mensagem = ("Mesmo no e mesmo valor; nenhuma alocacao/free.  "
                    if operacao == "mover" else "Resultado:  ") + resultado
        self.animar(Transform(self.estado_texto, self.texto(
            mensagem, 22, GREEN_B, largura=self.fw - 0.8
        ).move_to([0, -3.22, 0])))
        self.pausa(2.2)


class ListaPreviaC(ListaOperacoesC):
    """Mesmas etapas, mais rapidas, para conferir o video inteiro."""
    TEMPO = 0.25


"""Nove exemplos com C sincronizado.

manim -pqh lista_operacoes_c_classica.py ListaOperacoesClassica
manim -pql lista_operacoes_c_classica.py ListaPreviaClassica

Cada exemplo parte de 10 <-> 20 <-> 30 <-> 40.
pos=None significa inserir/mover para o fim; pos e um no, nao um indice.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass(eq=False)
class No:
    valor: int
    prev: Optional["No"] = None
    next: Optional["No"] = None


@dataclass
class Passo:
    linha: str
    texto: str
    pagina: str
    criado: Optional[No] = None
    apagado: Optional[No] = None


class ModeloLista:
    """Referencias reais dirigem o desenho. Cada yield sucede uma instrucao."""

    def __init__(self, valores=(10, 20, 30, 40)):
        self.nos = [No(v) for v in valores]
        self.head = self.nos[0] if self.nos else None
        self.tail = self.nos[-1] if self.nos else None
        self.locais = {}
        for i, no in enumerate(self.nos):
            no.prev = self.nos[i - 1] if i else None
            no.next = self.nos[i + 1] if i + 1 < len(self.nos) else None

    def sequencia(self):
        ordem, vistos = [], set()
        no = self.head
        while no is not None:
            assert no not in vistos, "Ciclo na cadeia next"
            vistos.add(no)
            ordem.append(no)
            no = no.next
        return ordem

    def verificar(self):
        ordem = self.sequencia()
        assert len(ordem) == len(self.nos)
        assert set(ordem) == set(self.nos)
        assert (ordem[0] if ordem else None) is self.head
        assert (ordem[-1] if ordem else None) is self.tail
        for i, no in enumerate(ordem):
            assert no.prev is (ordem[i - 1] if i else None)
            assert no.next is (ordem[i + 1] if i + 1 < len(ordem) else None)
        inversa, no = [], self.tail
        while no is not None:
            assert no not in inversa, "Ciclo na cadeia prev"
            inversa.append(no)
            no = no.prev
        assert inversa == ordem[::-1]
        return [no.valor for no in ordem]

    def inserir_antes(self, pos, valor):
        assert pos is None or pos in self.nos
        self.locais = {"pos": pos}
        n = No(valor)
        self.nos.append(n)
        self.locais["n"] = n
        yield Passo("novo", "Alocar o novo no; prev e next comecam nulos.", "inserir", criado=n)
        a = pos.prev if pos is not None else self.tail
        self.locais["a"] = a
        yield Passo("a", "Guardar o vizinho anterior em a.", "inserir")
        b = pos
        self.locais["b"] = b
        yield Passo("b", "Guardar em b o no que ficara depois do novo.", "inserir")
        n.prev = a
        yield Passo("prev", "O prev do novo no aponta para a.", "inserir")
        n.next = b
        yield Passo("next", "O next do novo no aponta para b.", "inserir")
        if a is not None:
            a.next = n
            yield Passo("a_next", "Redirecionar o next do vizinho anterior.", "inserir")
        else:
            self.head = n
            yield Passo("head", "Nao ha anterior: o novo no passa a ser head.", "inserir")
        if b is not None:
            b.prev = n
            yield Passo("b_prev", "Redirecionar o prev do proximo vizinho.", "inserir")
        else:
            self.tail = n
            yield Passo("tail", "Nao ha proximo: o novo no passa a ser tail.", "inserir")
        self.verificar()

    def remover(self, p):
        self.locais = {"p": p}
        if p is None:
            yield Passo("guarda", "Ponteiro nulo: nenhuma remocao.", "remover")
            return
        assert p in self.nos
        a = p.prev
        self.locais["a"] = a
        yield Passo("a", "Guardar p->prev antes de alterar a lista.", "remover")
        b = p.next
        self.locais["b"] = b
        yield Passo("b", "Guardar p->next antes de alterar a lista.", "remover")
        if a is not None:
            a.next = b
            yield Passo("a_next", "O next de a passa a contornar p.", "remover")
        else:
            self.head = b
            yield Passo("head", "p era o primeiro: atualizar head.", "remover")
        if b is not None:
            b.prev = a
            yield Passo("b_prev", "O prev de b passa a contornar p.", "remover")
        else:
            self.tail = a
            yield Passo("tail", "p era o ultimo: atualizar tail.", "remover")
        self.nos.remove(p)
        self.locais.pop("p", None)
        yield Passo("liberar", "So agora liberar p e seus campos de ponteiro.", "remover", apagado=p)
        self.verificar()

    def mover_antes(self, p, pos):
        self.locais = {"p": p, "pos": pos}
        if p is None or p is pos or p.next is pos:
            yield Passo("guarda", "O no ja esta nessa posicao: nada a fazer.", "mover1")
            return
        assert p in self.nos and (pos is None or pos in self.nos)
        a = p.prev
        self.locais["a"] = a
        yield Passo("a", "Guardar o anterior na posicao de origem.", "mover1")
        b = p.next
        self.locais["b"] = b
        yield Passo("b", "Guardar o proximo na posicao de origem.", "mover1")
        if a is not None:
            a.next = b
            yield Passo("a_next", "Desconectar p: o next de a contorna p.", "mover1")
        else:
            self.head = b
            yield Passo("head", "p sai do comeco: atualizar head.", "mover1")
        if b is not None:
            b.prev = a
            yield Passo("b_prev", "Desconectar p: o prev de b contorna p.", "mover1")
        else:
            self.tail = a
            yield Passo("tail", "p sai do fim: atualizar tail.", "mover1")
        # Vizinhos do destino calculados DEPOIS da desconexao.
        b = pos
        self.locais["b"] = b
        yield Passo("b", "Definir o proximo vizinho no destino.", "mover2")
        a = b.prev if b is not None else self.tail
        self.locais["a"] = a
        yield Passo("a", "Definir o anterior no destino, apos desconectar p.", "mover2")
        p.prev = a
        yield Passo("prev", "Religar o prev de p ao novo anterior.", "mover2")
        p.next = b
        yield Passo("next", "Religar o next de p ao novo proximo.", "mover2")
        if a is not None:
            a.next = p
            yield Passo("a_next", "O novo anterior passa a apontar para p.", "mover2")
        else:
            self.head = p
            yield Passo("head", "Destino no comeco: p passa a ser head.", "mover2")
        if b is not None:
            b.prev = p
            yield Passo("b_prev", "O novo proximo passa a apontar para p.", "mover2")
        else:
            self.tail = p
            yield Passo("tail", "Destino no fim: p passa a ser tail.", "mover2")
        self.verificar()


# Chaves das linhas ligam o C a cada instrucao executada pelo modelo.
CODIGO = {
    "inserir": [
        ("", "void inserir_antes("),
        ("", "    Lista *l, No *pos, int valor) {"),
        ("novo", "  No *n = criar_no(valor);"),
        ("a", "  No *a = pos ? pos->prev : l->tail;"),
        ("b", "  No *b = pos;"),
        ("prev", "  n->prev = a;"), ("next", "  n->next = b;"),
        ("a_next", "  if (a) a->next = n;"), ("head", "  else l->head = n;"),
        ("b_prev", "  if (b) b->prev = n;"), ("tail", "  else l->tail = n;"),
        ("", "}"),
    ],
    "remover": [
        ("", "void remover(Lista *l, No *p) {"), ("guarda", "  if (!p) return;"),
        ("a", "  No *a = p->prev;"), ("b", "  No *b = p->next;"),
        ("a_next", "  if (a) a->next = b;"), ("head", "  else l->head = b;"),
        ("b_prev", "  if (b) b->prev = a;"), ("tail", "  else l->tail = a;"),
        ("liberar", "  free(p);"), ("", "}"),
    ],
    "mover1": [
        ("", "void mover_antes("),
        ("", "    Lista *l, No *p, No *pos) {"),
        ("", "  // 1/2: desconectar da origem"),
        ("guarda", "  if (!p || p == pos || p->next == pos)"),
        ("", "    return;"),
        ("a", "  No *a = p->prev;"), ("b", "  No *b = p->next;"),
        ("a_next", "  if (a) a->next = b;"), ("head", "  else l->head = b;"),
        ("b_prev", "  if (b) b->prev = a;"), ("tail", "  else l->tail = a;"),
        ("", "  // continua na proxima pagina"),
    ],
    "mover2": [
        ("", "  // 2/2: religar no destino"), ("b", "  b = pos;"),
        ("a", "  a = b ? b->prev : l->tail;"),
        ("prev", "  p->prev = a;"), ("next", "  p->next = b;"),
        ("a_next", "  if (a) a->next = p;"), ("head", "  else l->head = p;"),
        ("b_prev", "  if (b) b->prev = p;"), ("tail", "  else l->tail = p;"),
        ("", "}"),
    ],
}

CASOS = [
    ("Insercao no comeco", "inserir", 0, 5, [5, 10, 20, 30, 40]),
    ("Insercao no meio", "inserir", 2, 25, [10, 20, 25, 30, 40]),
    ("Insercao no fim", "inserir", None, 50, [10, 20, 30, 40, 50]),
    ("Remocao no comeco", "remover", 0, None, [20, 30, 40]),
    ("Remocao no meio", "remover", 1, None, [10, 30, 40]),
    ("Remocao no fim", "remover", 3, None, [10, 20, 30]),
    ("Mover do fim para o comeco", "mover", 3, 0, [40, 10, 20, 30]),
    ("Mover do comeco para o meio", "mover", 0, 3, [20, 30, 10, 40]),
    ("Mover do meio para o fim", "mover", 1, None, [10, 30, 40, 20]),
]

# A parte logica acima nao depende do Manim.
from manim import *
import numpy as np
import os


class ListaOperacoesClassica(Scene):
    """Uma Scene e um video com nove capitulos independentes."""

    TEMPO = 1.0
    FUNDO = BLACK

    def animar(self, *animacoes, duracao=0.55):
        self.play(*animacoes, run_time=duracao * self.TEMPO)

    def pausa(self, segundos=0.5):
        self.wait(segundos * self.TEMPO)

    def texto(self, conteudo, tamanho=22, cor=WHITE, largura=None, mono=False):
        texto = Text(conteudo, font="Consolas" if mono else "Arial",
                     font_size=tamanho, color=cor, disable_ligatures=True)
        if largura and texto.width > largura:
            texto.scale_to_fit_width(largura)
        return texto

    def construct(self):
        self.demonstrar_listas()

    def demonstrar_listas(self):
        self.camera.background_color = self.FUNDO
        self.fw, self.fh = config.frame_width, config.frame_height
        self.cx = -self.fw * 0.19
        self.dx = self.fw * 0.59
        self.base_y = 0.1
        self.no_w = min(1.5, self.dx / 5.6)
        self.no_h = self.no_w / 2.4
        # Opcao de verificacao: LISTA_CASO=1..9 renderiza um so capitulo.
        caso_unico = os.environ.get("LISTA_CASO")
        indices = [int(caso_unico) - 1] if caso_unico else range(len(CASOS))
        for indice in indices:
            if self.mobjects:
                self.animar(*[FadeOut(m) for m in list(self.mobjects)], duracao=0.35)
                self.clear()
            self.executar_caso(indice)

    def posicoes(self, ordem):
        passo = min(self.no_w * 3.4 / 2.4,
                    (self.dx - 2.2) / max(1, len(ordem) - 1))
        return {
            no: np.array([self.cx + (i - (len(ordem) - 1) / 2) * passo,
                          self.base_y, 0])
            for i, no in enumerate(ordem)
        }

    def criar_no_visual(self, no, posicao):
        # Mesmas proporcoes e campos do trecho de referencia.
        w, h = self.no_w, self.no_h
        escala = w / 2.4
        caixa = Rectangle(width=w, height=h, color=WHITE, stroke_width=2)
        divisoes = VGroup(*[
            Line([x, -h / 2, 0], [x, h / 2, 0],
                 color=WHITE, stroke_width=2)
            for x in (-w / 4, w / 4)
        ])
        valor = Text(str(no.valor), weight=BOLD, font_size=28 * escala)
        if valor.width > w * 0.45:
            valor.scale_to_fit_width(w * 0.45)
        # Os nomes dos campos ficam legiveis mesmo com cinco nos.
        prev = self.texto("prev", 11, BLUE, largura=w * 0.22)
        prev.shift(LEFT * w * 0.375)
        next_ = self.texto("next", 11, GOLD, largura=w * 0.22)
        next_.shift(RIGHT * w * 0.375)
        return VGroup(caixa, divisoes, valor, prev, next_).move_to(
            posicao
        ).set_z_index(3)

    def painel_codigo(self, pagina):
        if self.pagina == pagina:
            return
        anterior = self.codigo
        if self.destaque is not None:
            self.remove(self.destaque)
            self.destaque = None
        grupo = VGroup()
        self.linhas_codigo = {}
        for i, (chave, fonte) in enumerate(CODIGO[pagina]):
            sem_recuo = fonte.lstrip()
            recuo = len(fonte) - len(sem_recuo)
            cor = GRAY_B if sem_recuo.startswith("//") else WHITE
            linha = self.texto(sem_recuo, 16, cor, mono=True)
            linha.move_to([self.codigo_x + recuo * 0.075, 1.75 - i * 0.30, 0], aligned_edge=LEFT)
            grupo.add(linha)
            if chave:
                self.linhas_codigo[chave] = linha
        if grupo.width > self.painel_w - 0.45:
            ancora = np.array([self.codigo_x, 1.75, 0])
            grupo.scale((self.painel_w - 0.45) / grupo.width, about_point=ancora)
        grupo.set_z_index(2)
        self.codigo, self.pagina = grupo, pagina
        if anterior is None:
            self.animar(FadeIn(grupo), duracao=0.25)
        else:
            self.animar(FadeOut(anterior), FadeIn(grupo), duracao=0.25)

    def destacar(self, linha):
        alvo = self.linhas_codigo[linha]
        retangulo = Rectangle(
            width=self.painel_w - 0.24, height=0.27,
            color=GOLD, stroke_width=1, fill_opacity=0,
        ).move_to([self.painel_cx, alvo.get_y(), 0]).set_z_index(1)
        if self.destaque is None:
            self.destaque = retangulo
            return FadeIn(self.destaque)
        return Transform(self.destaque, retangulo)

    def texto_contexto(self):
        def valor(no):
            return "NULL" if no is None else str(no.valor)
        partes = [f"{nome}={valor(no)}" for nome, no in self.modelo.locais.items()]
        return self.texto("  ".join(partes) or "Lista inicial: 10, 20, 30, 40", 19,
                          largura=self.dx - 0.1).move_to([self.cx, 2.0, 0])

    def descricao_ponteiros(self):
        descricao = {("head", None): self.modelo.head, ("tail", None): self.modelo.tail}
        for no in self.modelo.nos:
            descricao[(no, "prev")] = no.prev
            descricao[(no, "next")] = no.next
        return descricao

    def desenhar_ponteiro(self, chave, destino):
        origem, campo = chave
        externo = isinstance(origem, str)
        if externo:
            ancora = self.head_label if origem == "head" else self.tail_label
            inicio = ancora.get_bottom() + DOWN * 0.04
            cor = WHITE
            fim = (self.visuais[destino][0].get_top() + UP * 0.04
                   if destino is not None else inicio + DOWN * 0.42)
            arco = 0
        else:
            caixa = self.visuais[origem][0]
            sinal = 1 if campo == "next" else -1
            cor = GOLD if campo == "next" else BLUE
            inicio = (caixa.get_right() if sinal == 1 else caixa.get_left())
            inicio = inicio + UP * (0.15 * sinal) + RIGHT * (0.025 * sinal)
            if destino is None:
                fim = inicio + RIGHT * (0.32 * sinal)
                arco = 0
            else:
                caixa_destino = self.visuais[destino][0]
                fim = (caixa_destino.get_left() if sinal == 1 else caixa_destino.get_right())
                fim = fim + UP * (0.15 * sinal) - RIGHT * (0.025 * sinal)
                longo = abs(fim[0] - inicio[0]) > 1.3
                desnivel = abs(fim[1] - inicio[1]) > 0.1
                curvatura = PI / 3 if longo else (PI / 8 if desnivel else 0)
                direcao_x = 1 if fim[0] >= inicio[0] else -1
                arco = -sinal * direcao_x * curvatura
        seta = Arrow(inicio, fim, buff=0, path_arc=arco, color=cor,
                     stroke_width=2.4, tip_length=0.095,
                     max_tip_length_to_length_ratio=0.3)
        grupo = VGroup(seta)
        if destino is None:
            null = self.texto("NULL", 11, cor)
            null.next_to(fim, DOWN, buff=0.04)
            grupo.add(null)
        return grupo.set_z_index(1)

    def sincronizar_ponteiros(self):
        novos = self.descricao_ponteiros()
        animacoes = []
        for chave in list(self.ponteiros):
            if chave not in novos:
                animacoes.append(FadeOut(self.ponteiros.pop(chave)))
        for chave, destino in novos.items():
            if chave not in self.ponteiros:
                visual = self.desenhar_ponteiro(chave, destino)
                self.ponteiros[chave] = visual
                animacoes.append(FadeIn(visual))
            elif self.destinos_anteriores.get(chave) is not destino:
                animacoes.append(Transform(
                    self.ponteiros[chave], self.desenhar_ponteiro(chave, destino)
                ))
        self.destinos_anteriores = novos
        return animacoes

    def mover_visuais(self, destinos, duracao=0.9):
        animacoes = [self.visuais[no].animate.move_to(p) for no, p in destinos.items()]
        for chave, destino in self.descricao_ponteiros().items():
            animacoes.append(UpdateFromFunc(
                self.ponteiros[chave],
                lambda objeto, c=chave, d=destino: objeto.become(self.desenhar_ponteiro(c, d)),
            ))
        self.animar(*animacoes, duracao=duracao)

    def executar_caso(self, indice):
        nome, operacao, origem, argumento, esperado = CASOS[indice]
        self.modelo = ModeloLista()
        self.visuais = {
            no: self.criar_no_visual(no, posicao)
            for no, posicao in self.posicoes(self.modelo.nos).items()
        }
        self.codigo = self.pagina = self.destaque = None
        self.ponteiros = {}
        self.destinos_anteriores = {}
        self.painel_w = self.fw * 0.34
        self.painel_cx = self.fw * 0.31
        self.codigo_x = self.painel_cx - self.painel_w / 2 + 0.20

        titulo = self.texto(f"{indice + 1}/9  |  {nome}", 30, largura=self.fw - 0.8)
        titulo.move_to([0, self.fh / 2 - 0.45, 0])
        subtitulo = self.texto("Cada exemplo reinicia a mesma lista.", 17, GRAY_B)
        subtitulo.move_to([self.cx, 2.65, 0])
        fundo_codigo = Rectangle(
            width=self.painel_w, height=5.45,
            stroke_opacity=0, fill_opacity=0,
        ).move_to([self.painel_cx, 0, 0]).set_z_index(0)
        nome_painel = self.texto("Codigo C", 22, WHITE,
                                  largura=self.painel_w - 0.4)
        nome_painel.move_to([self.painel_cx, 2.37, 0])
        self.head_label = self.texto("head", 19, WHITE).move_to([self.cx - 1.6, 1.2, 0])
        self.tail_label = self.texto("tail", 19, WHITE).move_to([self.cx + 1.6, 1.2, 0])
        self.contexto = self.texto_contexto()
        legenda = self.texto("Azul: prev     Dourado: next", 16,
                             GRAY_B, largura=self.dx)
        legenda.move_to([self.cx, -2.5, 0])
        self.estado_texto = self.texto("Observar a lista e seus ponteiros.", 22,
                                     largura=self.fw - 0.8).move_to([0, -3.22, 0])
        self.animar(*[FadeIn(m) for m in [
            titulo, subtitulo, fundo_codigo, nome_painel, self.head_label,
            self.tail_label, self.contexto, legenda, self.estado_texto,
            *self.visuais.values(),
        ]])
        self.animar(*self.sincronizar_ponteiros())

        base = list(self.modelo.nos)
        if operacao == "inserir":
            pos = base[origem] if origem is not None else None
            operacoes = self.modelo.inserir_antes(pos, argumento)
            chamada = f"inserir_antes(&lista, pos, {argumento});  // pos={pos.valor if pos else 'NULL'}"
            pagina_inicial = "inserir"
            foco = None
            pos_novo = self.cx if pos is None else self.visuais[pos].get_x()
        elif operacao == "remover":
            foco = base[origem]
            operacoes = self.modelo.remover(foco)
            chamada = f"remover(&lista, p);  // p aponta para {foco.valor}"
            pagina_inicial = "remover"
        else:
            foco = base[origem]
            pos = base[argumento] if argumento is not None else None
            operacoes = self.modelo.mover_antes(foco, pos)
            chamada = f"mover_antes(&lista, p, pos); // p={foco.valor}, pos={pos.valor if pos else 'NULL'}"
            pagina_inicial = "mover1"
        self.chamada = self.texto(chamada, 16, WHITE, largura=self.painel_w - 0.4,
                                  mono=True).move_to([self.painel_cx, -2.38, 0])
        self.animar(FadeIn(self.chamada), duracao=0.25)
        self.painel_codigo(pagina_inicial)
        if foco is not None:
            cor_foco = RED if operacao == "remover" else YELLOW
            self.animar(self.visuais[foco][0].animate.set_color(cor_foco))
        self.pausa(1)

        for passo in operacoes:
            mudou_pagina = passo.pagina != self.pagina
            if mudou_pagina and operacao == "mover":
                # Movimento apenas visual: o no ja esta desconectado,
                # continua alocado e ainda conserva seus campos reais.
                self.animar(Transform(self.estado_texto, self.texto(
                    "No desconectado, ainda alocado: preparar o destino.", 22,
                    largura=self.fw - 0.8).move_to([0, -3.22, 0])))
                self.mover_visuais({foco: np.array([self.visuais[foco].get_x(), -1.35, 0])})
            self.painel_codigo(passo.pagina)
            animacoes = [
                self.destacar(passo.linha),
                Transform(self.contexto, self.texto_contexto()),
                Transform(self.estado_texto, self.texto(
                    passo.texto, 22, largura=self.fw - 0.8
                ).move_to([0, -3.22, 0])),
            ]
            if passo.criado is not None:
                self.visuais[passo.criado] = self.criar_no_visual(
                    passo.criado, np.array([pos_novo, -1.35, 0])
                )
                self.visuais[passo.criado][0].set_color(GREEN_B)
                animacoes.append(FadeIn(self.visuais[passo.criado]))
            animacoes.extend(self.sincronizar_ponteiros())
            if passo.apagado is not None:
                animacoes.append(FadeOut(self.visuais.pop(passo.apagado)))
            self.animar(*animacoes, duracao=0.65)
            self.pausa(0.65)

        assert self.modelo.verificar() == esperado
        if self.destaque is not None:
            self.animar(FadeOut(self.destaque), duracao=0.2)
            self.destaque = None
        self.animar(Transform(self.estado_texto, self.texto(
            "Ponteiros atualizados. Agora, apenas organizar o desenho.", 22,
            largura=self.fw - 0.8
        ).move_to([0, -3.22, 0])))
        self.mover_visuais(self.posicoes(self.modelo.sequencia()), duracao=1.2)
        self.animar(*[visual[0].animate.set_color(WHITE) for visual in self.visuais.values()])
        resultado = " <-> ".join(map(str, esperado))
        mensagem = ("Mesmo no e mesmo valor; nenhuma alocacao/free.  "
                    if operacao == "mover" else "Resultado:  ") + resultado
        self.animar(Transform(self.estado_texto, self.texto(
            mensagem, 22, GREEN_B, largura=self.fw - 0.8
        ).move_to([0, -3.22, 0])))
        self.pausa(2.2)


class ListaPreviaClassica(ListaOperacoesClassica):
    """Mesmas etapas, mais rapidas, para conferir o video inteiro."""
    TEMPO = 0.25

"""Aula de AVL em uma cena. manim -pqh aula_avl.py AulaAVL"""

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


class AulaAVLPrevia(AulaAVL):
    RITMO = 0.30

class TesteAVLHerdado(AulaAVL):
    RITMO = 1.0
    def construct(self):
        # Nao chama super().construct(): executa apenas este teste.
        self.camera.background_color = BLACK
        self.abrir("Teste isolado: rotacao a esquerda")

        modelo = ModeloAVL()
        modelo.raiz = 10
        modelo.filhos = {
            10: [5, 20],
            5: [None, None],
            20: [15, 30],
            15: [None, None],
            30: [None, 40],
            40: [None, None],
        }

        self.desenhar(modelo.foto(), foco=10)
        self.pausa(1)

        evento = modelo.girar(10, None, None, "esq")
        self.giro(evento)  # Usa o codigo C e os indicadores da AulaAVL.
        self.pausa(2)

