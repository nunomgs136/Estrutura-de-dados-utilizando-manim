"""Aula completa: manim -pqh aula_listas.py AulaListas"""
from dataclasses import dataclass
from typing import Optional
from manim import *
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
        yield Passo("novo", "Alocar o novo nó; prev e next começam nulos.", "inserir", criado=n)
        a = pos.prev if pos is not None else self.tail
        self.locais["a"] = a
        yield Passo("a", "Guardar o vizinho anterior em a.", "inserir")
        b = pos
        self.locais["b"] = b
        yield Passo("b", "Guardar em b o nó que ficará depois do novo.", "inserir")
        n.prev = a
        yield Passo("prev", "O prev do novo nó aponta para a.", "inserir")
        n.next = b
        yield Passo("next", "O next do novo nó aponta para b.", "inserir")
        if a is not None:
            a.next = n
            yield Passo("a_next", "Redirecionar o next do vizinho anterior.", "inserir")
        else:
            self.head = n
            yield Passo("head", "Não há anterior: o novo nó passa a ser head.", "inserir")
        if b is not None:
            b.prev = n
            yield Passo("b_prev", "Redirecionar o prev do próximo vizinho.", "inserir")
        else:
            self.tail = n
            yield Passo("tail", "Nao há próximo: o novo nó passa a ser tail.", "inserir")
        self.verificar()

    def remover(self, p):
        self.locais = {"p": p}
        if p is None:
            yield Passo("guarda", "Ponteiro nulo: nenhuma remoção.", "remover")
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
            yield Passo("tail", "p era o último: atualizar tail.", "remover")
        self.nos.remove(p)
        self.locais.pop("p", None)
        yield Passo("liberar", "Só agora liberar p e seus campos de ponteiro.", "remover", apagado=p)
        self.verificar()

    def mover_antes(self, p, pos):
        self.locais = {"p": p, "pos": pos}
        if p is None or p is pos or p.next is pos:
            yield Passo("guarda", "O nó já está nessa posição: nada a fazer.", "mover1")
            return
        assert p in self.nos and (pos is None or pos in self.nos)
        a = p.prev
        self.locais["a"] = a
        yield Passo("a", "Guardar o anterior na posição de origem.", "mover1")
        b = p.next
        self.locais["b"] = b
        yield Passo("b", "Guardar o proximo na posição de origem.", "mover1")
        if a is not None:
            a.next = b
            yield Passo("a_next", "Desconectar p: o next de a contorna p.", "mover1")
        else:
            self.head = b
            yield Passo("head", "p sai do começo: atualizar head.", "mover1")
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
        yield Passo("a", "Definir o anterior no destino, após desconectar p.", "mover2")
        p.prev = a
        yield Passo("prev", "Religar o prev de p ao novo anterior.", "mover2")
        p.next = b
        yield Passo("next", "Religar o next de p ao novo próximo.", "mover2")
        if a is not None:
            a.next = p
            yield Passo("a_next", "O novo anterior passa a apontar para p.", "mover2")
        else:
            self.head = p
            yield Passo("head", "Destino no começo: p passa a ser head.", "mover2")
        if b is not None:
            b.prev = p
            yield Passo("b_prev", "O novo próximo passa a apontar para p.", "mover2")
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
    ("Inserção no começo", "inserir", 0, 5, [5, 10, 20, 30, 40]),
    ("Inserção no meio", "inserir", 2, 25, [10, 20, 25, 30, 40]),
    ("Inserção no fim", "inserir", None, 50, [10, 20, 30, 40, 50]),
    ("Remoção no começo", "remover", 0, None, [20, 30, 40]),
    ("Remoção no meio", "remover", 1, None, [10, 30, 40]),
    ("Remoção no fim", "remover", 3, None, [10, 20, 30]),
    ("Mover do fim para o começo", "mover", 3, 0, [40, 10, 20, 30]),
    ("Mover do começo para o meio", "mover", 0, 3, [20, 30, 10, 40]),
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
        if animacoes:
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
        resumo = "  ".join(partes)
        if not resumo:
            resumo = "Lista inicial: " + (", ".join(str(n.valor) for n in self.modelo.sequencia()) or "vazia")
        return self.texto(resumo, 19,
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

    def executar_caso(self, indice=0, valores=(10, 20, 30, 40),
                      caso=None, continuar=False, numero=None, subtitulo=None):
        nome, operacao, origem, argumento, esperado = (
            CASOS[indice] if caso is None else caso
        )
        if not continuar:
            self.modelo = ModeloLista(valores)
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

            titulo = self.texto(numero or f"{indice + 1}/9  |  {nome}", 30, largura=self.fw - 0.8)
            self.titulo_caso = titulo
            titulo.move_to([0, self.fh / 2 - 0.45, 0])
            subtitulo = self.texto(subtitulo or "Cada exemplo reinicia a mesma lista.", 17, "#94A3B8")
            self.subtitulo_caso = subtitulo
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

        else:
            self.animar(
                Transform(self.titulo_caso, self.texto(
                    numero or nome, 30, largura=self.fw - 0.8
                ).move_to(self.titulo_caso.get_center())),
                FadeOut(self.chamada),
            )
            # Mesmos nos e ponteiros da etapa anterior do exercicio.
            self.modelo.locais = {}

        base = self.modelo.sequencia()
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
                    "Nó desconectado, ainda alocado: preparar o destino.", 22,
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
        resultado = " <-> ".join(map(str, esperado)) or "NULL (lista vazia)"
        mensagem = ("Mesmo no e mesmo valor; nenhuma alocacao/free.  "
                    if operacao == "mover" else "Resultado:  ") + resultado
        self.animar(Transform(self.estado_texto, self.texto(
            mensagem, 22, GREEN_B, largura=self.fw - 0.8
        ).move_to([0, -3.22, 0])))
        self.pausa(2.2)

# Etapas cumulativas. Os indices se referem a ordem ATUAL da lista.
EXERCICIO_LISTAS = [
    ("Inserir 50 na lista vazia", "inserir", None, 50, [50]),
    ("Inserir 40 no inicio", "inserir", 0, 40, [40, 50]),
    ("Inserir 70 no fim", "inserir", None, 70, [40, 50, 70]),
    ("Inserir 60 antes de 70", "inserir", 2, 60, [40, 50, 60, 70]),
    ("Remover 60 do meio", "remover", 2, None, [40, 50, 70]),
    ("Mover 70 para o inicio", "mover", 2, 0, [70, 40, 50]),
    ("Remover o primeiro (70)", "remover", 0, None, [40, 50]),
    ("Remover o ultimo (50)", "remover", 1, None, [40]),
    ("Remover o unico no (40)", "remover", 0, None, []),
]

CODIGO["estrutura"] = [
    ("", "typedef struct No {"),
    ("", "    int valor;"),
    ("", "    struct No *prev;"),
    ("", "    struct No *next;"),
    ("", "} No;"),
    ("", ""),
    ("", "typedef struct {"),
    ("", "    No *head;"),
    ("", "    No *tail;"),
    ("", "} Lista;"),
]


class AulaListas(ListaOperacoesC):
    """Teoria, nove operacoes e exercicio cumulativo no mesmo video."""
    TEMPO = 1.0

    def configurar(self):
        self.camera.background_color = self.FUNDO
        self.fw, self.fh = config.frame_width, config.frame_height
        self.cx = -self.fw * 0.25
        self.dx = self.fw * 0.46
        self.base_y = 0.1
        self.no_w = min(1.0, self.dx / 6.1)
        self.no_h = 0.72

    def transicao(self):
        if self.mobjects:
            self.animar(*[FadeOut(m) for m in list(self.mobjects)], duracao=0.35)
            self.clear()

    def cartao(self, titulo, linhas, pausa=4):
        self.transicao()
        t = self.texto(titulo, 39, largura=self.fw - 1).to_edge(UP, buff=0.45)
        conteudo = VGroup(*[
            self.texto(linha, 25, largura=self.fw - 1.4)
            for linha in linhas
        ]).arrange(DOWN, buff=0.36).move_to(DOWN * 0.12)
        self.animar(Write(t), FadeIn(conteudo), duracao=0.8)
        self.pausa(pausa)

    def introducao(self):
        self.cartao("Listas Duplamente Ligadas", [
            "Estrutura dinamica | Dois ponteiros por no",
            "Teoria, operacoes em C e um exercicio resolvido",
        ], 2.5)
        self.cartao("O que e uma lista duplamente ligada?", [
            "Uma sequencia de nos ligados por referencias.",
            "Cada no contem um valor, prev (anterior) e next (proximo).",
            "Os nos nao precisam ocupar enderecos contiguos.",
            "A ordem da lista e definida pelos ponteiros, nao pela posicao na memoria.",
        ])
        self.cartao("Como representar a lista?", [
            "head (primeiro) aponta para o primeiro no.",
            "Neste codigo, tail tambem aponta para o ultimo no.",
            "head->prev == NULL e tail->next == NULL, quando a lista nao esta vazia.",
            "Lista vazia: head == NULL e tail == NULL.",
            "Lista unitaria: head e tail apontam para o mesmo no.",
        ], 5)
        self.demonstrar_percurso()
        self.cartao("Inserir, remover e mudar de lugar", [
            "Inserir: alocar um no e ligar os dois vizinhos.",
            "Remover: redirecionar os vizinhos antes de executar free.",
            "Mover: desconectar e religar o MESMO no, sem alocar ou liberar.",
            "No inicio ou no fim, atualizar tambem head ou tail.",
        ])
        self.cartao("Custo e cuidados", [
            "Buscar um valor: O(n), percorrendo no por no.",
            "Com os nos ja localizados, alterar os ponteiros: O(1).",
            "Os campos prev e next devem continuar coerentes ao final.",
            "Ponteiros ocupam memoria adicional; evitar acessar um no ja liberado.",
        ])

    def demonstrar_percurso(self):
        self.transicao()
        self.modelo = ModeloLista((40, 50, 70))
        self.codigo = self.pagina = self.destaque = None
        self.ponteiros, self.destinos_anteriores = {}, {}
        self.painel_w, self.painel_cx = self.fw * 0.46, self.fw * 0.25
        self.codigo_x = self.painel_cx - self.painel_w / 2 + 0.20
        self.visuais = {
            no: self.criar_no_visual(no, pos)
            for no, pos in self.posicoes(self.modelo.nos).items()
        }
        titulo = self.texto("Uma celula e dois sentidos de percurso", 35).to_edge(UP)
        self.head_label = self.texto("head", 19, GREEN_B).move_to([self.cx-1.6, 1.2, 0])
        self.tail_label = self.texto("tail", 19, TEAL_B).move_to([self.cx+1.6, 1.2, 0])
        self.estado_texto = self.texto("prev | valor | next", 24).move_to(DOWN*3.15)
        self.animar(FadeIn(titulo), FadeIn(self.head_label), FadeIn(self.tail_label),
                    FadeIn(self.estado_texto), *[FadeIn(n) for n in self.visuais.values()])
        self.animar(*self.sincronizar_ponteiros())
        self.painel_codigo("estrutura")
        for sentido in ("next", "prev"):
            frase = "head -> next: 40, 50, 70" if sentido == "next" else "tail -> prev: 70, 50, 40"
            self.animar(Transform(self.estado_texto, self.texto(frase, 24).move_to(DOWN*3.15)))
            atual = self.modelo.head if sentido == "next" else self.modelo.tail
            while atual is not None:
                self.animar(self.visuais[atual][0].animate.set_color(YELLOW), duracao=0.3)
                self.pausa(0.3)
                self.animar(self.visuais[atual][0].animate.set_color("#CBD5E1"), duracao=0.2)
                atual = getattr(atual, sentido)
        self.pausa(1)

    def exercicio(self):
        self.cartao("Exercicio: qual será o estado da lista?", [
            "Comece com uma lista vazia.",
            "1. Inserir 50.  2. Inserir 40 no início.  3. Inserir 70 no fim.",
            "4. Inserir 60 antes de 70.  5. Remover 60.",
            "6. Mover 70 para o início.  7. Remover o primeiro.",
            "8. Remover o último.  9. Remover o único no restante.",
            "Após 4, 6 e 9: determine a ordem, head, tail e os campos NULL.",
        ], 8)
        self.transicao()
        self.configurar()
        for i, caso in enumerate(EXERCICIO_LISTAS):
            self.executar_caso(
                valores=(), caso=caso, continuar=i > 0,
                numero=f"Exercicio {i+1}/9 | {caso[0]}",
                subtitulo="Etapas cumulativas: a lista continua da etapa anterior.",
            )
        self.cartao("Resolucao: conferindo as respostas", [
            "Após 4: 40 <-> 50 <-> 60 <-> 70; head=40, tail=70.",
            "Após 6: 70 <-> 40 <-> 50; head=70, tail=50.",
            "Nessas etapas: head->prev=NULL e tail->next=NULL.",
            "Após 9: lista vazia; head=NULL e tail=NULL.",
            "Na etapa 6, o nó 70 manteve sua identidade e seu valor.",
        ], 5)

    def construct(self):
        self.configurar()
        self.introducao()
        self.cartao("Operações: começo, meio e fim", [
            "Os nove exemplos a seguir reiniciam a lista 10, 20, 30, 40.",
            "A instrução C destacada corresponde a mudanca dos ponteiros.",
            "Aproximar os retangulos ao final apenas organiza o desenho.",
        ], 3)
        self.demonstrar_listas()
        self.exercicio()
        self.cartao("Listas duplamente ligadas: revisão", [
            "Um valor e duas referencias por nó.",
            "Percurso em ambos os sentidos.",
            "Redirecionar os ponteiros antes de liberar um nó.",
            "Tratar explicitamente lista vazia e lista unitaria.",
        ], 3)


class AulaListasPrevia(AulaListas):
    TEMPO = 0.20


class TesteTeoriaListas(AulaListas):
    def construct(self):
        self.configurar()
        self.introducao()


class TesteExercicioListas(AulaListas):
    def construct(self):
        self.configurar()
        self.exercicio()


class TesteOperacaoListas(AulaListas):
    def construct(self):
        self.configurar()
        self.executar_caso(1)
