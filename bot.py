"""
bot de discord - dados, campo de batalha e fichas
prefixo: !

todas as respostas sao cartoes (imagem) no tema escolhido com !tema.

ajuda:
    !ajuda              -> mostra todos os comandos
    !ajuda campo        -> so uma parte (dado, campo, players, marcar, fichas, rg, dinheiro, notas)

comandos de dado:
    !d 20           -> gira um d20 (tambem aceita !dado)
    !d 20 +5        -> gira um d20 e soma 5
    !d 20 -2        -> gira um d20 e subtrai 2
    !d 20 *2        -> gira um d20 e multiplica por 2
    !d 20 /2        -> gira um d20 e divide por 2

comandos de campo/mapa (um por canal; !mapa tambem responde por !campo, !mapas por !campos):
    !mapa                       -> mostra o mapa atual (cria um 10x10 se nao existir)
    !mapa 15                    -> cria um mapa novo 15x15 (apaga players e marcas)
    !mapa 20 12                 -> mapa novo com 20 colunas e 12 linhas (tambem aceita 20x12)
    !x                          -> manda o mapa de novo (se ele ficou para tras no chat)

    !adicionar E7               -> adiciona Player 1, Player 2, ... (tambem aceita !adcionar e !add)
    !adicionar E7 Player A      -> com nome; na malha aparece "A"
    !adicionar E7 Goblin        -> nomes livres aparecem com ate 3 letras ("Gob")
    !adicionar E7 Dragao 3x3    -> com tamanho (3 colunas de largura e 3 linhas de altura a partir de E7)
    !adicionar E7 Ogro 1x2      -> tamanho retangular: 1 coluna de largura e 2 linhas de altura
    !adicionar E7 3x2           -> tamanho sem nome (tambem aceita "tam 3", que vira 3x3)
    !mover Player A E7          -> move (tambem aceita "A E7", "P1 E7" ou "1 E7")
    !tamanho Player A 2         -> muda o tamanho depois (2 = 2x2; tambem aceita 1x2, 3x1...)
    !renomear P1 Player A       -> renomeia um player do mapa (tambem aceita "P1 > Player A")
    !remover Player A

    !marcar vermelho E1 E2 E3   -> pinta casas (cores em portugues ou ingles, ou #ff8800)
    !marcar azul A1:C3          -> pinta um retangulo inteiro
    !desmarcar E1 E2            -> apaga marcas dessas casas (tambem aceita A1:C3)
    !desmarcar vermelho         -> apaga todas as marcas vermelhas
    !desmarcar                  -> apaga todas as marcas

    !salvar nome                -> guarda o mapa do canal (tamanho e marcas, sem players)
    !carregar nome              -> troca o mapa do canal pelo salvo (sem players)
    !desligar                   -> desfaz o mapa atual do canal
    !desfazer nome              -> apaga um mapa salvo
    !mapas                      -> lista os mapas salvos (campos.json)

    colunas = letras (A, B, C...), linhas = numeros (1, 2, 3...). E7 = coluna E, linha 7.
    tamanhos sao largura x altura (colunas x linhas), de 1 a 6 em cada lado.
    o mapa e enviado como imagem: ate 26 colunas (A-Z) e 50 linhas.

comandos de ficha (so armazenam; nao tem ligacao com o !d; salvas em fichas.json).
quase tudo e publico no canal; vao para a DM (reacao 📬 no canal):
!olhar, !vida, !atributos, !saldo, !ler, !notas e !caderno.
nomes aceitam parcial e sem acento. quando voce nao diz o nome da ficha, vale a sua
ficha de ORDEM 1 (veja !ordem), mesmo que voce tenha varias.
    !criar Nome                 -> cria uma ficha sua (adm: !criar Nome @dono) [publico]
    !apagarficha Nome           -> apaga a ficha (pede confirmacao com "sim")
    !transferir Nome @novodono  -> troca o dono (so adm)
    !ordem                      -> mostra a ordem das suas fichas
    !ordem 1 2                  -> troca a ficha 1 de lugar com a 2
    !rg Nome                    -> cartao estilo RG no canal (nome, nivel, dono, titulos, foto)
    !titulo Nome A | B          -> define os dois titulos do RG
    !foto Nome url              -> define a foto da ficha (link da imagem)
    !tema nome                  -> muda a paleta dos cartoes (!rg, !olhar, !vida, !atributos)
    !olhar Nome                 -> cartao principal, com o saldo (DM)
    !vida Nome                  -> cartao Corpo e Mente (DM)
    !atributos Nome             -> cartao atributos e derivados (DM)
    !fichas                     -> lista todas as fichas e donos [publico]
    !mudar Nome FOR, AGI 5, 3   -> define o valor dos atributos (3 pontos por nivel; -5 a 20 por atributo)
    !mudar Nome FOR, AGI +2, -1 -> soma ou tira pontos (com sinal = relativo; sem sinal = valor fixo)
    !bonusracial Nome FOR, RES 2, 1    -> define bonus de RACA (afeta Corpo e Mente; nao gasta pontos)
    !bonusracial Nome FOR, RES +1, -2  -> soma ou tira bonus de raca
    !bonusracial Nome MNT 5            -> bonus flat de Mente (tambem CRP; depois da formula)
    !bonus Nome FOR, RES 2, 1          -> define bonus de armas/equipamento (NAO afeta Corpo e Mente)
    !bonus Nome FOR, RES +1, -2        -> soma ou tira bonus de equipamento
    !renomearficha Nome NovoNome -> renomeia a ficha

dinheiro (cada ficha tem um saldo, que tambem aparece no !olhar):
    !saldo [Nome]                       -> ve o saldo (DM)
    !pix [Nome] quantidade Destino      -> manda dinheiro da sua ficha para outra
    !depositar quantidade Destino       -> so adm: poe dinheiro na ficha

dano e cura (dono da ficha ou adm):
    !dano Nome 10 crp           -> tira Corpo (mnt = Mente), minimo 0
    !curar Nome 10 mnt          -> recupera Mente (crp = Corpo), ate o maximo

notas:
    !anotar Nome nota texto     -> cria uma nota na ficha
    !reescrever Nome nota texto -> troca o texto da nota
    !rasgar Nome nota           -> apaga a nota
    !renomearnota Nome nota novo
    !notas Nome                 -> notas da ficha (sem nome: de todas as suas)
    !caderno @dono              -> so os nomes das notas de alguem (sem mencao: as suas)
    !ler Nome nota              -> manda a nota
    o nome da ficha e opcional (vale a ficha de ordem 1; ou a nota e so sua).

    os atributos derivados ficam na lista DERIVADOS, na parte das fichas (Corpo e Mente usam base + bonus racial + bonus flat CRP/MNT do !bonusracial; os demais usam tambem o !bonus).

instalacao:
    python3 -m venv venv
    source venv/bin/activate
    pip install -U discord.py pillow

token:
    export DISCORD_TOKEN="seu_token"   (ou arquivo token.txt ao lado deste script)

executar:
    python bot.py

lembre de ativar "Message Content Intent" no portal de desenvolvedores do discord
(Bot -> Privileged Gateway Intents).
"""

import asyncio
import functools
import io
import json
import math
import os
import random
import re
import traceback
import unicodedata
import urllib.error
import urllib.request

import discord
from discord.ext import commands
from PIL import Image, ImageDraw, ImageFont

PASTA = os.path.dirname(os.path.abspath(__file__))
MAX_LADOS = 1_000_000

# numero de lados, e opcionalmente um operador com um numero (aceita "20+5", "20 + 5", "20 +5")
PADRAO = re.compile(r"^\s*(\d+)\s*(?:([+\-*/x×÷])\s*(\d+(?:[.,]\d+)?))?\s*$")

USO = "Uso: `!d 20` ou `!d 20 +5` (operadores: `+` `-` `*` `/`)"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)


def formatar(numero: float) -> str:
    """mostra inteiro quando possivel, senao ate 2 casas decimais."""
    if float(numero).is_integer():
        return str(int(numero))
    return f"{numero:.2f}".rstrip("0").rstrip(".")


@bot.event
async def on_ready():
    print(f"conectado como {bot.user}")


@bot.command(name="d", aliases=["dado"])
async def dado(ctx, *, raw: str = ""):
    m = PADRAO.match(raw)
    if not m:
        await avisar(ctx, USO)
        return

    lados = int(m.group(1))
    if not 1 <= lados <= MAX_LADOS:
        await avisar(ctx, f"O dado precisa ter entre 1 e {MAX_LADOS} lados.")
        return

    rolagem = random.randint(1, lados)

    async def mostrar(conta: str, total: str):
        imagem = await asyncio.to_thread(cartao_dado, ctx.author.display_name, lados, rolagem, conta, total,
                                         tema_do_usuario(ctx.author.id))
        await enviar_imagens(ctx, [imagem], "dado",
                             f"🎲 **{ctx.author.display_name}** d{lados}: {conta + ' = ' if conta else ''}**{total}**")

    operador = m.group(2)
    if not operador:
        await mostrar("", str(rolagem))
        return

    valor = float(m.group(3).replace(",", "."))
    if operador == "+":
        total = rolagem + valor
    elif operador == "-":
        total = rolagem - valor
    elif operador in ("*", "x", "×"):
        operador = "*"
        total = rolagem * valor
    else:  # / ou ÷
        operador = "/"
        if valor == 0:
            await avisar(ctx, "Não dá para dividir por zero.")
            return
        total = rolagem / valor

    await mostrar(f"{rolagem} {operador} {formatar(valor)}", formatar(total))


# ---------------------------------------------------------------- campo

LIMITE_MENSAGEM = 2000
MAX_COLUNAS = 26             # A..Z
MAX_LINHAS = 50
MAX_JOGADORES = 99
MAX_TAMANHO = 6              # um player pode ocupar ate 6x6 casas
MAX_NOME = 32
MAX_ROTULO = 3               # caracteres que aparecem dentro do circulo
TAMANHO_PADRAO = (10, 10)

# visual da imagem
CELULA_MAX = 48              # tamanho da casa em pixels (diminui em campos grandes)
CELULA_MIN = 24
IMAGEM_MAX = 1400            # maior lado da imagem, sem contar as margens
OPACIDADE_MARCA = 0.55       # 0 = invisivel, 1 = cor solida
CORES_JOGADORES = [
    (237, 66, 69), (87, 242, 135), (88, 101, 242), (254, 231, 92),
    (235, 69, 158), (255, 140, 0), (0, 200, 215), (180, 120, 255),
    (160, 220, 60), (255, 170, 170), (120, 180, 255), (200, 160, 100),
]
FONTES = [
    "DejaVuSans-Bold.ttf",                                     # linux (nome curto)
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",    # debian/ubuntu
    "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf",  # fedora
    "arialbd.ttf",                                             # windows
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",       # mac
]

# cores do !marcar (portugues e ingles). tambem aceita hexadecimal: #ff8800
CORES_MARCA = {
    "vermelho": (220, 50, 50), "red": (220, 50, 50),
    "azul": (50, 110, 230), "blue": (50, 110, 230),
    "verde": (50, 180, 80), "green": (50, 180, 80),
    "amarelo": (240, 210, 40), "yellow": (240, 210, 40),
    "laranja": (245, 140, 30), "orange": (245, 140, 30),
    "roxo": (150, 80, 210), "purple": (150, 80, 210),
    "rosa": (240, 110, 180), "pink": (240, 110, 180),
    "ciano": (40, 200, 220), "cyan": (40, 200, 220),
    "marrom": (140, 90, 50), "brown": (140, 90, 50),
    "cinza": (150, 150, 150), "gray": (150, 150, 150), "grey": (150, 150, 150),
    "branco": (245, 245, 245), "white": (245, 245, 245),
    "preto": (10, 10, 10), "black": (10, 10, 10),
}

PADRAO_TAMANHO_CAMPO = re.compile(r"^\s*(\d+)\s*(?:[x×\s]\s*(\d+))?\s*$", re.IGNORECASE)
PADRAO_POSICAO = re.compile(r"^\s*([A-Za-z])\s*(\d{1,2})\s*$")
PADRAO_INTERVALO = re.compile(r"^\s*([A-Za-z]\d{1,2})\s*[:\-]\s*([A-ZaZ]\d{1,2})\s*$")
# tamanho do player no fim do comando: "2", "2x2", "t2", "tam 2", "tamanho 2"
PADRAO_TAMANHO_PLAYER = re.compile(
    r"^(.*?)\s*(?:(?:\b(?:tamanho|tam|t)\s*=?\s*(\d+))|(?:\b(\d+)\s*[x×]\s*(\d+)))\s*$",
    re.IGNORECASE,
)
PADRAO_HEX = re.compile(r"^#?([0-9a-fA-F]{6})$")


FONTES_NORMAL = [
    "DejaVuSans.ttf",                                          # linux (nome curto)
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",         # debian/ubuntu
    "/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf",       # fedora
    "arial.ttf",                                               # windows
    "/System/Library/Fonts/Supplemental/Arial.ttf",            # mac
]

# tipografias por tema (os caminhos locais são preferidos; o sistema sempre tem fallback)
_FONTES_USUARIO = os.path.expanduser("~/.local/share/fonts")
FONTES_TEMA = {
    "padrao": {
        "negrito": ["DejaVuSans-Bold.ttf", os.path.join(_FONTES_USUARIO, "Timeless-Bold.ttf")],
        "normal":  ["DejaVuSans.ttf", os.path.join(_FONTES_USUARIO, "Timeless.ttf")],
    },
    "vicecity": {
        "negrito": [os.path.join(_FONTES_USUARIO, "VcrOsdMonoByRicieryLeal.ttf")],
        "normal":  [os.path.join(_FONTES_USUARIO, "VcrOsdMonoByRicieryLeal.ttf")],
    },
    "fulgornegro": {
        "negrito": [os.path.join(_FONTES_USUARIO, "ShadowOfXizorByBobaFonts.TTF"), os.path.join(_FONTES_USUARIO, "alagardByHewettTsoi.ttf")],
        "normal":  [os.path.join(_FONTES_USUARIO, "OldNewspaperTypesManfredKlein.ttf"),
                    os.path.join(_FONTES_USUARIO, "MonospaceTypewriterByManfredKlein.ttf")],
    },
    "omni": {
        "negrito": [os.path.join(_FONTES_USUARIO, "VividlyByTata.otf")],
        "normal":  [os.path.join(_FONTES_USUARIO, "Droid1997ByTypodermicFonts.otf")],
    },
    "electro": {
        "negrito": [os.path.join(_FONTES_USUARIO, "SubwayHazeByBach.ttf")],
        "normal":  [os.path.join(_FONTES_USUARIO, "KiwiSodaByJeti.ttf")],
    },
    "cosmico": {
        "negrito": [os.path.join(_FONTES_USUARIO, "Timeless-Bold.ttf")],
        "normal":  [os.path.join(_FONTES_USUARIO, "Timeless-Bold.ttf")],
    },
}

# temas com fonte enfeitada só nos títulos; o texto comum usa a Ubuntu, bem legível
_UBUNTU = ["/usr/share/fonts/truetype/ubuntu/Ubuntu[wdth,wght].ttf"]
for _tema, _arquivo in {
    "mare": "DominicanByHarold'sFonts.TTF",
    "medusa": "WitchwoodeBySinisterFonts.ttf",
    "neon": "SubwayHazeByBach.ttf",
    "dopamina": "ThirstyCapsByNearzooStudio.otf",
}.items():
    FONTES_TEMA[_tema] = {"negrito": [os.path.join(_FONTES_USUARIO, _arquivo)], "normal": _UBUNTU}

_cache_fontes: dict[tuple, ImageFont.ImageFont] = {}


def fonte(tamanho: int, negrito: bool = True, tema: dict | None = None):
    """Carrega uma fonte temática válida e sempre usa um fallback do sistema."""
    chave_tema = (tema or {}).get("_chave", "")
    ck = (tamanho, negrito, chave_tema)
    if ck not in _cache_fontes:
        caminhos: list[str] = []
        if tema is not None:
            pack = tema.get("fontes") or FONTES_TEMA.get(chave_tema)
            if pack:
                caminhos.extend(pack.get("negrito" if negrito else "normal", []))

        caminhos.extend(FONTES if negrito else FONTES_NORMAL)
        escolhida = None
        for caminho in caminhos:
            try:
                if caminho and os.path.exists(caminho):
                    escolhida = ImageFont.truetype(caminho, tamanho)
                    break
                if caminho:
                    escolhida = ImageFont.truetype(caminho, tamanho)
                    break
            except (OSError, TypeError):
                continue
        if escolhida is None:
            try:
                escolhida = ImageFont.load_default(size=tamanho)
            except TypeError:
                escolhida = ImageFont.load_default()
        _cache_fontes[ck] = escolhida
    return _cache_fontes[ck]


# ---- legibilidade das fontes dos cartões
# cada fonte de tema é medida contra a DejaVu: se for baixa, aumenta; se for estreita, alarga.
TAMANHO_MINIMO = 13                  # nenhum texto dos cartões fica menor que isso
LARGURA_ALVO = (0.95, 1.10)          # largura aceita em relação à DejaVu
AUMENTO_MAX = 1.5                    # limite do aumento de tamanho
ESTICAR_MAX = 1.5                    # limite do alargamento horizontal
ENGROSSAR = {"fulgornegro": 0.018}   # traço fino: contorno no texto comum (não no negrito)
ALARGAR_TITULOS = {"fulgornegro": 1.35}  # alargamento extra da fonte de destaque (aumente se quiser mais larga)
TITULO_MINIMO = {"fulgornegro": 22, "electro": 22, "mare": 22, "medusa": 22, "neon": 22, "dopamina": 22}      # abaixo deste tamanho usa a fonte comum, mais legível
AMOSTRA = "REGISTRO de Personagem 0123456789"

_cache_ajustes: dict[tuple, tuple[float, float]] = {}


def ajuste_fonte(negrito: bool, tema: dict) -> tuple[float, float]:
    """(aumento do tamanho, alargamento) para a fonte do tema ficar legível."""
    ck = (negrito, tema.get("_chave", ""))
    if ck not in _cache_ajustes:
        f, ref = fonte(100, negrito, tema), fonte(100, negrito)

        def altura(font):
            caixa = font.getbbox("H0", anchor="ls")
            return max(1, caixa[3] - caixa[1])

        aumento = max(1.0, min(AUMENTO_MAX, altura(ref) / altura(f)))
        largura = f.getlength(AMOSTRA) * aumento / ref.getlength(AMOSTRA)
        minimo, maximo = LARGURA_ALVO
        esticar = 1.0
        if largura < minimo:
            esticar = min(ESTICAR_MAX, minimo / largura)
        elif largura > maximo:
            aumento = max(1.0, aumento * maximo / largura)
        _cache_ajustes[ck] = (aumento, esticar)
    return _cache_ajustes[ck]


def preparar_fonte(px: int, negrito: bool, tema: dict):
    """(fonte, alargamento, contorno) para um texto de px pixels."""
    chave_tema = tema.get("_chave", "")
    if px < TITULO_MINIMO.get(chave_tema, 0) * ESCALA:
        negrito = False
    aumento, esticar = ajuste_fonte(negrito, tema)
    if negrito:
        esticar *= ALARGAR_TITULOS.get(chave_tema, 1.0)
    grossura = 0 if negrito else ENGROSSAR.get(chave_tema, 0)
    contorno = max(1, round(px * grossura)) if grossura else 0
    return fonte(round(px * aumento), negrito, tema), esticar, contorno


_cache_glifos: dict[tuple, bool] = {}


def tem_glifo(font, c: str) -> bool:
    ck = (getattr(font, "path", id(font)), c)
    if ck not in _cache_glifos:
        grande = font.font_variant(size=32)
        vazio, glifo = grande.getmask("\U0010FFFD"), grande.getmask(c)
        _cache_glifos[ck] = (vazio.size, bytes(vazio)) != (glifo.size, bytes(glifo))
    return _cache_glifos[ck]


def fonte_para(txt: str, px: int, negrito: bool, tema: dict):
    """como preparar_fonte, mas cai na fonte comum se a do tema não tiver algum símbolo do texto."""
    font, esticar, contorno = preparar_fonte(px, negrito, tema)
    if all(c.isspace() or tem_glifo(font, c) for c in set(txt)):
        return font, esticar, contorno
    return fonte(px, negrito), 1.0, 0


def misturar(base, cor, opacidade):
    return tuple(int(b + (c - b) * opacidade) for b, c in zip(base, cor))


def rotulo_do_nome(nome: str) -> str:
    """'Player A' -> 'A', 'Player 12' -> '12', 'Goblin' -> 'Gob'."""
    texto = nome.strip()
    if texto.lower().startswith("player ") and texto[7:].strip():
        texto = texto[7:].strip()
    return texto[:MAX_ROTULO]


def ler_cor(texto: str):
    texto = texto.strip().lower()
    if texto in CORES_MARCA:
        return CORES_MARCA[texto]
    m = PADRAO_HEX.match(texto)
    if m:
        h = m.group(1)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return None


class Jogador:
    def __init__(self, nome: str, pos: tuple[int, int], tamanho: tuple[int, int], indice_cor: int):
        self.nome = nome
        self.pos = pos                # casa de cima a esquerda (base 0)
        self.tamanho = tamanho        # (largura, altura) em casas: (1, 2) ocupa 1 coluna e 2 linhas
        self.indice_cor = indice_cor

    @property
    def rotulo(self) -> str:
        return rotulo_do_nome(self.nome)

    @property
    def cor(self):
        return CORES_JOGADORES[self.indice_cor % len(CORES_JOGADORES)]

    def casas(self, pos=None, tamanho=None) -> set[tuple[int, int]]:
        c0, l0 = pos or self.pos
        largura, altura = tamanho or self.tamanho
        return {(c0 + dc, l0 + dl) for dc in range(largura) for dl in range(altura)}


class Campo:
    def __init__(self, colunas: int, linhas: int):
        self.colunas = colunas
        self.linhas = linhas
        self.jogadores: list[Jogador] = []
        self.marcas: dict[tuple[int, int], tuple[int, int, int]] = {}
        self.proxima_cor = 0

    # ---- posicoes

    def nome_posicao(self, pos: tuple[int, int]) -> str:
        return f"{chr(65 + pos[0])}{pos[1] + 1}"

    def nome_area(self, jogador: Jogador, pos=None) -> str:
        pos = pos or jogador.pos
        largura, altura = jogador.tamanho
        if (largura, altura) == (1, 1):
            return self.nome_posicao(pos)
        fim = (pos[0] + largura - 1, pos[1] + altura - 1)
        return f"{self.nome_posicao(pos)}–{self.nome_posicao(fim)}"

    def dentro(self, pos: tuple[int, int]) -> bool:
        return 0 <= pos[0] < self.colunas and 0 <= pos[1] < self.linhas

    def ler_posicao(self, texto: str) -> tuple[int, int]:
        m = PADRAO_POSICAO.match(texto)
        if not m:
            raise ValueError(f"`{texto}` não é uma posição válida. Use letra + número, ex: `E7`.")
        pos = (ord(m.group(1).upper()) - 65, int(m.group(2)) - 1)
        if not self.dentro(pos):
            ultima = self.nome_posicao((self.colunas - 1, self.linhas - 1))
            raise ValueError(f"`{texto.upper()}` está fora do campo (vai de A1 até {ultima}).")
        return pos

    def ler_casas(self, textos: list[str]) -> set[tuple[int, int]]:
        """aceita 'E1 E2 E3', 'E1,E2' e intervalos 'A1:C3' (retangulo)."""
        casas = set()
        for parte in " ".join(textos).replace(",", " ").split():
            m = PADRAO_INTERVALO.match(parte)
            if m:
                a, b = self.ler_posicao(m.group(1)), self.ler_posicao(m.group(2))
                for c in range(min(a[0], b[0]), max(a[0], b[0]) + 1):
                    for l in range(min(a[1], b[1]), max(a[1], b[1]) + 1):
                        casas.add((c, l))
            else:
                casas.add(self.ler_posicao(parte))
        return casas

    # ---- jogadores

    def achar(self, texto: str) -> Jogador:
        alvo = texto.strip().lower()
        if not alvo:
            raise ValueError("Diga qual player, ex: `Player 1` ou `Player A`.")
        candidatos = [alvo, f"player {alvo}"]
        if alvo.startswith("p") and alvo[1:].strip():          # "P1", "PA"
            candidatos.append(f"player {alvo[1:].strip()}")
        for nome in candidatos:
            for j in self.jogadores:
                if j.nome.lower() == nome:
                    return j
        por_rotulo = [j for j in self.jogadores if j.rotulo.lower() == alvo]
        if len(por_rotulo) == 1:
            return por_rotulo[0]
        raise ValueError(f"Não achei `{texto.strip()}` no campo.")

    def achar_no_inicio(self, texto: str):
        """'Player 1 Player A' -> (player 'Player 1', 'Player A'): o maior começo que seja um player."""
        palavras = texto.split()
        for n in range(len(palavras) - 1, 0, -1):
            try:
                return self.achar(" ".join(palavras[:n])), " ".join(palavras[n:])
            except ValueError:
                continue
        raise ValueError("Não achei esse player no campo (ou faltou o nome novo).")

    def nome_livre(self) -> str:
        usados = {j.nome.lower() for j in self.jogadores}
        n = 1
        while f"player {n}" in usados:
            n += 1
        return f"Player {n}"

    def conflito(self, jogador_ou_none, pos, tamanho) -> str | None:
        """retorna uma mensagem de erro se a area nao couber ou bater em alguem."""
        largura, altura = tamanho
        fim = (pos[0] + largura - 1, pos[1] + altura - 1)
        if not self.dentro(fim):
            return f"Um player {largura}x{altura} em **{self.nome_posicao(pos)}** sai do campo."
        area = {(pos[0] + dc, pos[1] + dl) for dc in range(largura) for dl in range(altura)}
        for outro in self.jogadores:
            if outro is jogador_ou_none:
                continue
            if area & outro.casas():
                return f"Esse espaço já está ocupado por **{outro.nome}**."
        return None

    # ---- desenho

    def desenhar(self, destaque: Jogador | None = None, origem=None, tema: dict | None = None) -> io.BytesIO:
        """desenha o campo como png. 'origem' marca de onde 'destaque' saiu."""
        celula = max(CELULA_MIN, min(CELULA_MAX, IMAGEM_MAX // max(self.colunas, self.linhas)))
        margem = int(celula * 0.9)
        largura = margem * 2 + self.colunas * celula
        altura = margem * 2 + self.linhas * celula

        t = tema or TEMAS["padrao"]
        casa_a = misturar(t["painel"], t["texto"], 0.07)
        casa_b = t["painel"]

        img = Image.new("RGB", (largura, altura), t["fundo"])
        d = ImageDraw.Draw(img)
        fonte_eixo = fonte(int(celula * 0.42))

        def canto(pos):
            return margem + pos[0] * celula, margem + pos[1] * celula

        # casas (xadrez suave) + marcas coloridas
        for c in range(self.colunas):
            for l in range(self.linhas):
                x0, y0 = canto((c, l))
                cor = casa_a if (c + l) % 2 == 0 else casa_b
                if (c, l) in self.marcas:
                    cor = misturar(cor, self.marcas[(c, l)], OPACIDADE_MARCA)
                d.rectangle([x0, y0, x0 + celula, y0 + celula], fill=cor, outline=t["linha"])

        # letras em cima e embaixo, numeros dos dois lados
        for c in range(self.colunas):
            x = margem + c * celula + celula / 2
            d.text((x, margem / 2), chr(65 + c), font=fonte_eixo, fill=t["texto"], anchor="mm")
            d.text((x, altura - margem / 2), chr(65 + c), font=fonte_eixo, fill=t["texto"], anchor="mm")
        for l in range(self.linhas):
            y = margem + l * celula + celula / 2
            d.text((margem / 2, y), str(l + 1), font=fonte_eixo, fill=t["texto"], anchor="mm")
            d.text((largura - margem / 2, y), str(l + 1), font=fonte_eixo, fill=t["texto"], anchor="mm")

        # rastro do ultimo movimento
        if destaque is not None and origem is not None:
            x0, y0 = canto(origem)
            lado_x, lado_y = celula * destaque.tamanho[0], celula * destaque.tamanho[1]
            folga_x, folga_y = lado_x * 0.3, lado_y * 0.3
            d.ellipse([x0 + folga_x, y0 + folga_y, x0 + lado_x - folga_x, y0 + lado_y - folga_y],
                      outline=destaque.cor, width=max(2, celula // 14))

        # jogadores: oval colorido com o rotulo (maiores primeiro, para os pequenos ficarem por cima)
        for j in sorted(self.jogadores, key=lambda j: -(j.tamanho[0] * j.tamanho[1])):
            x0, y0 = canto(j.pos)
            lado_x, lado_y = celula * j.tamanho[0], celula * j.tamanho[1]
            folga = celula * 0.1
            d.ellipse([x0 + folga, y0 + folga, x0 + lado_x - folga, y0 + lado_y - folga],
                      fill=j.cor, outline=(0, 0, 0), width=max(1, celula // 20) * min(j.tamanho))
            rotulo = j.rotulo
            proporcao = {1: 0.50, 2: 0.42, 3: 0.32}.get(len(rotulo), 0.32)
            fnt = fonte(max(8, int(min(lado_x, lado_y) * proporcao)))
            claro = sum(j.cor) / 3 > 150
            d.text((x0 + lado_x / 2, y0 + lado_y / 2), rotulo, font=fnt,
                   fill=(20, 20, 20) if claro else (255, 255, 255), anchor="mm")

        saida = io.BytesIO()
        img.save(saida, format="PNG")
        saida.seek(0)
        return saida

    def legenda(self) -> str:
        if not self.jogadores:
            return "_Nenhum player no campo. Use `!adicionar E7`._"
        linhas = []
        for j in self.jogadores:
            extra = f" ({j.tamanho[0]}x{j.tamanho[1]})" if j.tamanho != (1, 1) else ""
            linhas.append(f"`{j.rotulo:>3}` **{j.nome}**{extra} — {self.nome_area(j)}")
        return "\n".join(linhas)


CAMPOS: dict[int, Campo] = {}  # um campo por canal


def campo_do_canal(ctx) -> Campo:
    campo = CAMPOS.get(ctx.channel.id)
    if campo is None:
        campo = Campo(*TAMANHO_PADRAO)
        CAMPOS[ctx.channel.id] = campo
    return campo


def juntar_ao_mapa(mapa: io.BytesIO, texto: str, tema: dict) -> list[io.BytesIO]:
    """põe o aviso e a legenda em um cartão embaixo do mapa, na mesma imagem."""
    topo = Image.open(mapa)
    largura = max(LARGURA_AVISO, topo.width)
    paginas = cartoes_texto("No mapa", texto, tema, largura=largura)
    base = Image.open(paginas[0])
    final = Image.new("RGB", (largura, topo.height + base.height), tema["fundo"])
    final.paste(topo, ((largura - topo.width) // 2, 0))
    final.paste(base, (0, topo.height))
    saida = io.BytesIO()
    final.save(saida, format="PNG")
    saida.seek(0)
    return [saida] + paginas[1:]


async def mostrar_campo(ctx, campo: Campo, aviso: str = "", destaque=None, origem=None):
    # desenha fora do loop principal para nao travar o bot em campos grandes
    tema = tema_do_usuario(ctx.author.id)
    mensagem = "\n".join(p for p in (aviso, campo.legenda()) if p)
    mensagem = await trocar_mencoes(ctx, mensagem)

    def desenhar():
        return juntar_ao_mapa(campo.desenhar(destaque, origem, tema), mensagem, tema)

    imagens = await asyncio.to_thread(desenhar)
    await enviar_imagens(ctx, imagens, "campo", mensagem)


def separar_tamanho(texto: str) -> tuple[str, tuple[int, int] | None]:
    """'Goblin 2x2' -> ('Goblin', (2, 2)); 'Ogro 1x2' -> ('Ogro', (1, 2));
    'Player A tam 3' -> ('Player A', (3, 3)); 'Orc' -> ('Orc', None).
    o formato e largura x altura (colunas x linhas), de 1 a 6 em cada lado."""
    m = PADRAO_TAMANHO_PLAYER.match(texto)
    if not m:
        return texto.strip(), None
    if m.group(2):
        n = int(m.group(2))
        return m.group(1).strip(), (n, n)
    return m.group(1).strip(), (int(m.group(3)), int(m.group(4)))


def validar_tamanho(tamanho: tuple[int, int]):
    if not all(1 <= lado <= MAX_TAMANHO for lado in tamanho):
        raise ValueError(f"O tamanho vai de 1 a {MAX_TAMANHO} em cada lado (ex: `2x2`, `1x2`, `3x1`).")


@bot.command(name="mapa", aliases=["campo"])
async def campo_cmd(ctx, *, raw: str = ""):
    if not raw.strip():
        await mostrar_campo(ctx, campo_do_canal(ctx))
        return

    m = PADRAO_TAMANHO_CAMPO.match(raw)
    if not m:
        await avisar(ctx, "Uso: `!mapa`, `!mapa 15` ou `!mapa 20 12` (colunas e linhas).")
        return

    colunas = int(m.group(1))
    linhas = int(m.group(2)) if m.group(2) else colunas
    if not 1 <= colunas <= MAX_COLUNAS:
        await avisar(ctx, f"O campo pode ter de 1 a {MAX_COLUNAS} colunas (A até Z).")
        return
    if not 1 <= linhas <= MAX_LINHAS:
        await avisar(ctx, f"O campo pode ter de 1 a {MAX_LINHAS} linhas.")
        return

    CAMPOS[ctx.channel.id] = Campo(colunas, linhas)
    await mostrar_campo(ctx, CAMPOS[ctx.channel.id], f"🗺️ Campo novo de {colunas}x{linhas} criado.")


@bot.command(name="x")
async def reenviar_campo(ctx):
    """!x  -> manda o campo de novo (para quando ele ficar para tras na conversa)"""
    campo = CAMPOS.get(ctx.channel.id)
    if campo is None:
        await avisar(ctx, "Não há campo neste canal. Use `!mapa` para criar um.")
        return
    await mostrar_campo(ctx, campo)


@bot.command(name="adicionar", aliases=["adcionar", "add"])
async def adicionar(ctx, *, raw: str = ""):
    """!adicionar E7 [nome] [tamanho]"""
    campo = campo_do_canal(ctx)
    partes = raw.strip().split(maxsplit=1)
    if not partes:
        await avisar(ctx, "Uso: `!adicionar E7`, `!adicionar E7 Player A` ou `!adicionar E7 Ogro 1x2` "
                       "(tamanho = largura x altura)")
        return
    try:
        pos = campo.ler_posicao(partes[0])
        nome, tamanho = separar_tamanho(partes[1] if len(partes) > 1 else "")
        tamanho = tamanho or (1, 1)
        validar_tamanho(tamanho)
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")
        return

    nome = nome or campo.nome_livre()
    if len(nome) > MAX_NOME:
        await avisar(ctx, f"O nome pode ter no máximo {MAX_NOME} caracteres.")
        return
    if any(j.nome.lower() == nome.lower() for j in campo.jogadores):
        await avisar(ctx, f"Já existe um **{nome}** no campo.")
        return
    if len(campo.jogadores) >= MAX_JOGADORES:
        await avisar(ctx, f"O campo aceita no máximo {MAX_JOGADORES} players.")
        return
    erro = campo.conflito(None, pos, tamanho)
    if erro:
        await avisar(ctx, erro, tom="erro")
        return

    jogador = Jogador(nome, pos, tamanho, campo.proxima_cor)
    campo.proxima_cor += 1
    campo.jogadores.append(jogador)
    await mostrar_campo(ctx, campo, f"➕ **{nome}** entrou em **{campo.nome_area(jogador)}**.")


@bot.command(name="mover")
async def mover(ctx, *, raw: str = ""):
    """!mover Player A E7"""
    campo = campo_do_canal(ctx)
    partes = raw.strip().rsplit(maxsplit=1)
    if len(partes) != 2:
        await avisar(ctx, "Uso: `!mover Player 1 E7`")
        return
    try:
        jogador = campo.achar(partes[0])
        destino = campo.ler_posicao(partes[1])
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")
        return

    origem = jogador.pos
    if destino == origem:
        await avisar(ctx, f"**{jogador.nome}** já está em **{campo.nome_area(jogador)}**.")
        return
    erro = campo.conflito(jogador, destino, jogador.tamanho)
    if erro:
        await avisar(ctx, erro, tom="erro")
        return

    texto_origem = campo.nome_area(jogador)
    jogador.pos = destino
    await mostrar_campo(
        ctx, campo,
        f"🚶 **{jogador.nome}**: {texto_origem} → **{campo.nome_area(jogador)}**",
        destaque=jogador, origem=origem,
    )


@bot.command(name="tamanho")
async def tamanho_cmd(ctx, *, raw: str = ""):
    """!tamanho Player A 2   |   !tamanho Ogro 1x2"""
    campo = campo_do_canal(ctx)
    try:
        texto, tamanho = separar_tamanho(raw)
        if tamanho is None:                                   # "!tamanho Player A 2" = 2x2
            partes = raw.strip().rsplit(maxsplit=1)
            if len(partes) != 2 or not partes[1].isdigit():
                await avisar(ctx, "Uso: `!tamanho Player A 2` ou `!tamanho Ogro 1x2` (largura x altura)")
                return
            texto, tamanho = partes[0], (int(partes[1]), int(partes[1]))
        validar_tamanho(tamanho)
        jogador = campo.achar(texto)
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")
        return

    erro = campo.conflito(jogador, jogador.pos, tamanho)
    if erro:
        await avisar(ctx, erro, tom="erro")
        return
    jogador.tamanho = tamanho
    await mostrar_campo(ctx, campo, f"📏 **{jogador.nome}** agora é {tamanho[0]}x{tamanho[1]}.")


@bot.command(name="renomear")
async def renomear(ctx, *, raw: str = ""):
    """!renomear P1 Player A   (também aceita P1 > Player A; só players do mapa; ficha = !renomearficha)"""
    uso = ("Uso: `!renomear Player 1 Player A` (renomeia um player do mapa; também aceita `Player 1 > Player A`).\n"
           "Para renomear uma ficha, use `!renomearficha NomeDaFicha NovoNome`.")
    campo = campo_do_canal(ctx)
    raw = raw.strip()
    try:
        if ">" in raw:
            antigo, novo = (p.strip() for p in raw.split(">", 1))
            jogador = campo.achar(antigo)
        else:
            jogador, novo = campo.achar_no_inicio(raw)
    except ValueError as erro:
        await avisar(ctx, f"{erro}\n{uso}")
        return
    if not novo or len(novo) > MAX_NOME:
        await avisar(ctx, f"O nome novo precisa ter de 1 a {MAX_NOME} caracteres.")
        return
    if any(j is not jogador and j.nome.lower() == novo.lower() for j in campo.jogadores):
        await avisar(ctx, f"Já existe um **{novo}** no campo.")
        return
    velho = jogador.nome
    jogador.nome = novo
    await mostrar_campo(ctx, campo, f"✏️ **{velho}** agora se chama **{novo}**.")


@bot.command(name="remover")
async def remover(ctx, *, raw: str = ""):
    campo = campo_do_canal(ctx)
    try:
        jogador = campo.achar(raw)
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")
        return
    campo.jogadores.remove(jogador)
    await mostrar_campo(ctx, campo, f"➖ **{jogador.nome}** saiu do campo.")


@bot.command(name="marcar")
async def marcar(ctx, cor: str = "", *casas: str):
    """!marcar vermelho E1 E2 E3  |  !marcar azul A1:C3"""
    campo = campo_do_canal(ctx)
    rgb = ler_cor(cor)
    if rgb is None or not casas:
        nomes = ", ".join(sorted(CORES_MARCA))
        inicio = f"Não conheço a cor `{cor}`.\n" if cor and rgb is None else ""
        await avisar(ctx, f"{inicio}Uso: `!marcar vermelho E1 E2 E3` ou `!marcar azul A1:C3`\n"
            f"Cores: {nomes} (ou hexadecimal, ex: `#ff8800`)")
        return
    try:
        alvo = campo.ler_casas(list(casas))
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")
        return
    for pos in alvo:
        campo.marcas[pos] = rgb
    await mostrar_campo(ctx, campo, f"🎨 {len(alvo)} casa(s) marcada(s) de **{cor.lower()}**.")


@bot.command(name="desmarcar", aliases=["limpar"])
async def desmarcar(ctx, *casas: str):
    """!desmarcar E1 E2  |  !desmarcar A1:C3  |  !desmarcar vermelho  |  !desmarcar (tudo)"""
    campo = campo_do_canal(ctx)
    if not casas or (len(casas) == 1 and casas[0].lower() in ("tudo", "todas", "all")):
        quantas = len(campo.marcas)
        campo.marcas.clear()
        await mostrar_campo(ctx, campo, f"🧽 {quantas} marcação(ões) apagada(s).")
        return
    if len(casas) == 1 and ler_cor(casas[0]) is not None:
        rgb = ler_cor(casas[0])
        alvo = {p for p, c in campo.marcas.items() if c == rgb}
    else:
        try:
            alvo = campo.ler_casas(list(casas))
        except ValueError as erro:
            await avisar(ctx, str(erro), tom="erro")
            return
    apagadas = 0
    for pos in alvo:
        if campo.marcas.pop(pos, None) is not None:
            apagadas += 1
    await mostrar_campo(ctx, campo, f"🧽 {apagadas} marcação(ões) apagada(s).")


# ---------------------------------------------------------------- campos salvos
# !salvar / !carregar / !desfazer / !desligar. guarda so o campo (tamanho e marcacoes), sem players.
# fica em campos.json, separado por servidor.

ARQUIVO_CAMPOS = os.path.join(PASTA, "campos.json")
CAMPOS_SALVOS: dict[str, dict[str, dict]] = {}


def carregar_campos_salvos():
    if not os.path.exists(ARQUIVO_CAMPOS):
        return
    try:
        with open(ARQUIVO_CAMPOS, encoding="utf-8") as arq:
            CAMPOS_SALVOS.update(json.load(arq))
    except (OSError, ValueError):
        copia = ARQUIVO_CAMPOS + ".corrompido"
        print(f"campos.json ilegivel; guardei uma copia em {copia} e vou comecar do zero.")
        try:
            os.replace(ARQUIVO_CAMPOS, copia)
        except OSError:
            pass


def salvar_campos_salvos():
    temporario = ARQUIVO_CAMPOS + ".tmp"
    with open(temporario, "w", encoding="utf-8") as arq:
        json.dump(CAMPOS_SALVOS, arq, ensure_ascii=False, indent=2)
    os.replace(temporario, ARQUIVO_CAMPOS)


carregar_campos_salvos()


def campos_do_servidor(ctx) -> dict[str, dict]:
    return CAMPOS_SALVOS.setdefault(str(ctx.guild.id), {})


def nome_do_campo(raw: str, uso: str) -> str:
    nome = raw.strip()
    if not nome:
        raise ValueError(uso)
    if len(nome) > MAX_NOME or "\n" in nome:
        raise ValueError(f"O nome do campo pode ter no máximo {MAX_NOME} caracteres, em uma linha.")
    return nome


def campo_cmd_seguro(func):
    @functools.wraps(func)
    async def envoltorio(ctx, *args, **kwargs):
        try:
            await func(ctx, *args, **kwargs)
        except ValueError as erro:
            await avisar(ctx, str(erro), tom="erro")
    return envoltorio


@bot.command(name="salvar")
@commands.guild_only()
@campo_cmd_seguro
async def salvar_campo(ctx, *, raw: str = ""):
    """!salvar nome  -> guarda o campo do canal (tamanho e marcacoes, sem players)"""
    nome = nome_do_campo(raw, "Uso: `!salvar nomedocampo`")
    campo = CAMPOS.get(ctx.channel.id)
    if campo is None:
        raise ValueError("Não há campo neste canal. Use `!mapa` primeiro.")
    salvos = campos_do_servidor(ctx)
    existia = nome.lower() in salvos
    salvos[nome.lower()] = {
        "nome": nome, "colunas": campo.colunas, "linhas": campo.linhas,
        "marcas": [[c, l, list(cor)] for (c, l), cor in sorted(campo.marcas.items())],
    }
    salvar_campos_salvos()
    verbo = "atualizado" if existia else "salvo"
    await avisar(ctx, f"💾 Campo **{nome}** {verbo} ({campo.colunas}x{campo.linhas}, {len(campo.marcas)} marcação(ões)). "
                   "Os players não são salvos.")


@bot.command(name="carregar")
@commands.guild_only()
@campo_cmd_seguro
async def carregar_campo(ctx, *, raw: str = ""):
    """!carregar nome  -> troca o campo do canal pelo salvo (sem players)"""
    nome = nome_do_campo(raw, "Uso: `!carregar nomedocampo` (veja `!mapas`)")
    dados = campos_do_servidor(ctx).get(nome.lower())
    if dados is None:
        raise ValueError(f"Não achei o campo `{nome}`. Veja `!mapas`.")
    campo = Campo(dados["colunas"], dados["linhas"])
    for c, l, cor in dados["marcas"]:
        campo.marcas[(c, l)] = tuple(cor)
    antigo = CAMPOS.get(ctx.channel.id)
    removidos = len(antigo.jogadores) if antigo else 0
    CAMPOS[ctx.channel.id] = campo
    aviso = f"📂 Campo **{dados['nome']}** carregado."
    if removidos:
        aviso += f" ({removidos} player(s) do campo anterior saíram.)"
    await mostrar_campo(ctx, campo, aviso)


@bot.command(name="desligar")
@commands.guild_only()
async def desligar_campo(ctx):
    """!desligar  -> desfaz o campo atual do canal (o salvo continua salvo)"""
    if CAMPOS.pop(ctx.channel.id, None) is None:
        await avisar(ctx, "Não há campo neste canal.")
        return
    await avisar(ctx, "🔌 Campo desligado. `!mapa` cria um novo ou `!carregar nome` abre um salvo.")


@bot.command(name="desfazer")
@commands.guild_only()
@campo_cmd_seguro
async def desfazer_campo(ctx, *, raw: str = ""):
    """!desfazer nome  -> apaga um campo salvo"""
    nome = nome_do_campo(raw, "Uso: `!desfazer nomedocampo`")
    salvos = campos_do_servidor(ctx)
    if nome.lower() not in salvos:
        raise ValueError(f"Não achei o campo `{nome}`. Veja `!mapas`.")
    apagado = salvos.pop(nome.lower())["nome"]
    salvar_campos_salvos()
    await avisar(ctx, f"🗑️ Campo salvo **{apagado}** apagado.")


@bot.command(name="mapas", aliases=["campos"])
@commands.guild_only()
async def listar_campos(ctx):
    """!mapas  -> lista os mapas salvos do servidor"""
    salvos = sorted(campos_do_servidor(ctx).values(), key=lambda c: c["nome"].lower())
    if not salvos:
        await avisar(ctx, "_Nenhum campo salvo. Use `!salvar nome`._")
        return
    linhas = [f"💾 **{len(salvos)} campo(s) salvo(s)**"]
    linhas += [f"`{c['nome']}` — {c['colunas']}x{c['linhas']}, {len(c['marcas'])} marcação(ões)" for c in salvos]
    await avisar(ctx, "\n".join(linhas))


# ---------------------------------------------------------------- fichas
# fichas de personagem (sistema Infinito E8). So guardam e mostram dados:
# nao tem ligacao nenhuma com o !d. Ficam salvas em fichas.json, ao lado do bot.
# tudo que envolve ficha e respondido na DM de quem usou o comando (veja responder()).

ARQUIVO_FICHAS = os.path.join(PASTA, "fichas.json")
ATRIBUTOS = ["FOR", "RES", "AGI", "INT", "SAB", "CAR"]
NOMES_ATRIBUTOS = {
    "FOR": "Força", "RES": "Resistência", "AGI": "Agilidade",
    "INT": "Inteligência", "SAB": "Sabedoria", "CAR": "Carisma",
}
PONTOS_POR_NIVEL = 3         # nivel 1 = 3 pontos, e +3 a cada nivel
NIVEL_MAX = 20
ATRIBUTO_MIN = -5            # limites do valor base (antes dos bonus)
ATRIBUTO_MAX = 20
BONUS_MAX = 99
MAX_NOTA_NOME = 32
MAX_NOTA_TEXTO = 3000
MAX_NOTAS = 100              # por ficha
LIMITE_BLOCO = 1900          # tamanho maximo de cada mensagem enviada em partes
SEM_MENCOES = discord.AllowedMentions.none()   # mostra @dono sem notificar ninguem

PADRAO_MENCAO = re.compile(r"<@[!&]?\d+>")
PADRAO_NUMERO = re.compile(r"[+-]?\d+")
PADRAO_TOKEN = re.compile(r"[+-]?\d+|[^\W\d_]+")   # numeros (com sinal) ou palavras


def sem_acento(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


ALIAS_ATRIBUTOS: dict[str, str] = {}
for _sigla, _nome in NOMES_ATRIBUTOS.items():
    ALIAS_ATRIBUTOS[_sigla.lower()] = _sigla
    ALIAS_ATRIBUTOS[sem_acento(_nome).lower()] = _sigla
ALIAS_NIVEL = {"nivel", "level", "lvl"}

# bônus racial flat de Corpo/Mente (só via !bonusracial; somado depois da fórmula)
ALIAS_VITAIS: dict[str, str] = {
    "crp": "CRP", "corpo": "CRP",
    "mnt": "MNT", "mente": "MNT",
}

# FICHAS[id_do_servidor][nome_em_minusculas] = ficha (dict simples, vai direto pro json)
FICHAS: dict[str, dict[str, dict]] = {}


def carregar_fichas():
    if not os.path.exists(ARQUIVO_FICHAS):
        return
    try:
        with open(ARQUIVO_FICHAS, encoding="utf-8") as arq:
            FICHAS.update(json.load(arq))
    except (OSError, ValueError):
        copia = ARQUIVO_FICHAS + ".corrompido"
        print(f"fichas.json ilegivel; guardei uma copia em {copia} e vou comecar do zero.")
        try:
            os.replace(ARQUIVO_FICHAS, copia)
        except OSError:
            pass


def salvar_fichas():
    temporario = ARQUIVO_FICHAS + ".tmp"
    with open(temporario, "w", encoding="utf-8") as arq:
        json.dump(FICHAS, arq, ensure_ascii=False, indent=2)
    os.replace(temporario, ARQUIVO_FICHAS)      # troca atomica: nunca fica arquivo pela metade


carregar_fichas()


# ---- utilidades

async def avisar_canal(ctx, ok: bool = True):
    """no canal fica so uma reacao (ou uma frase curta, se o bot nao puder reagir)."""
    try:
        await ctx.message.add_reaction("📬" if ok else "❌")
    except discord.HTTPException:
        await avisar(ctx, "📬 Mandei na sua DM." if ok else "❌ Não deu certo — veja sua DM.")


async def responder(ctx, texto: str = "", arquivo=None, ok: bool = True, dm: bool = False):
    """responde no canal (padrão) ou na DM (só !olhar / !vida / !atributos)."""
    if dm:
        try:
            if arquivo is not None:
                await ctx.author.send(texto or None, file=arquivo, allowed_mentions=SEM_MENCOES)
            elif texto:
                await avisar(ctx, texto, destino=ctx.author)
        except discord.Forbidden:
            await avisar(ctx, "⚠️ Não consegui te mandar DM. Ative as mensagens diretas de membros "
                              "deste servidor e tente de novo.", tom="erro")
            return
        await avisar_canal(ctx, ok)
        return

    if arquivo is not None:
        await ctx.send(texto or None, file=arquivo, allowed_mentions=SEM_MENCOES)
    elif texto:
        await avisar(ctx, texto)


def ficha_cmd(func):
    """comandos de ficha: erros de regra (ValueError) vão para o canal."""
    @functools.wraps(func)
    async def envoltorio(ctx, *args, **kwargs):
        try:
            await func(ctx, *args, **kwargs)
        except ValueError as erro:
            await avisar(ctx, str(erro), tom="erro")
    return envoltorio


def chave(nome: str) -> str:
    return nome.strip().lower()


def fichas_do_servidor(ctx) -> dict[str, dict]:
    return FICHAS.setdefault(str(ctx.guild.id), {})


def eh_admin(ctx) -> bool:
    return bool(ctx.author.guild_permissions.administrator)


def pode_mexer(ctx, ficha: dict) -> bool:
    return ficha["dono"] == ctx.author.id or eh_admin(ctx)


def exigir_acesso(ctx, ficha: dict):
    if not pode_mexer(ctx, ficha):
        raise ValueError(f"Só o dono (<@{ficha['dono']}>) ou um adm pode mexer na ficha **{ficha['nome']}**.")


# ---- ordem das fichas e dinheiro

SALDO_MAX = 10**12
PADRAO_QUANTIDADE = re.compile(r"^(?:\d+|\d{1,3}(?:\.\d{3})+)$")


def fichas_do_dono(ctx, dono_id: int | None = None) -> list[dict]:
    """fichas de um jogador na ordem dele; a de ordem 1 vale quando ele não diz o nome da ficha."""
    dono_id = ctx.author.id if dono_id is None else dono_id
    lista = [f for f in fichas_do_servidor(ctx).values() if f["dono"] == dono_id]
    return sorted(lista, key=lambda f: f.get("ordem", 10**9))   # estável: empate = ordem de criação


def renumerar_ordem(ctx, dono_id: int):
    """deixa a ordem do jogador como 1, 2, 3... (sem buracos)."""
    for i, f in enumerate(fichas_do_dono(ctx, dono_id), 1):
        f["ordem"] = i


def ficha_principal(ctx) -> dict:
    """a ficha de ordem 1 de quem usou o comando."""
    minhas = fichas_do_dono(ctx)
    if not minhas:
        raise ValueError("Você não tem fichas. Use `!criar Nome`.")
    return minhas[0]


def bonus_extra_de(ficha: dict, sigla: str) -> int:
    return int(ficha.get("bonus_extra", {}).get(sigla, 0))     # fichas antigas não têm o campo


def saldo_de(ficha: dict) -> int:
    return int(ficha.get("saldo", 0))      # fichas antigas não têm o campo


def formatar_dinheiro(valor: int) -> str:
    return f"{valor:,}".replace(",", ".")


def ler_quantidade(texto: str, uso: str) -> int:
    t = texto.strip()
    if not PADRAO_QUANTIDADE.match(t):
        raise ValueError("A quantidade precisa ser um número inteiro maior que zero (ex.: `100` ou `1.500`).\n" + uso)
    valor = int(t.replace(".", ""))
    if not 1 <= valor <= SALDO_MAX:
        raise ValueError(f"A quantidade vai de 1 a {formatar_dinheiro(SALDO_MAX)}.")
    return valor


async def nome_do_dono(ctx, dono_id: int) -> str:
    """nome de exibição do dono; usa cache e, se precisar, fetch_member."""
    membro = ctx.guild.get_member(dono_id)
    if membro is None:
        try:
            membro = await ctx.guild.fetch_member(dono_id)
        except (discord.NotFound, discord.HTTPException):
            return f"usuário {dono_id}"
    return membro.display_name


def validar_nome_ficha(nome: str):
    if not nome:
        raise ValueError("Diga o nome da ficha.")
    if len(nome) > MAX_NOME:
        raise ValueError(f"O nome da ficha pode ter no máximo {MAX_NOME} caracteres.")
    if ">" in nome or "\n" in nome:
        raise ValueError("O nome da ficha não pode ter `>` nem quebra de linha.")


def nova_ficha(nome: str, dono_id: int) -> dict:
    return {
        "nome": nome,
        "dono": dono_id,
        "nivel": 1,
        "atributos": {a: 0 for a in ATRIBUTOS},
        "bonus": {a: 0 for a in ATRIBUTOS},         # bônus de raça (!bônusracial): afeta Corpo e Mente
        "bonus_extra": {a: 0 for a in ATRIBUTOS},   # bônus de armas etc. (!bônus): NÃO afeta Corpo e Mente
        "notas": {},          # nome_em_minusculas -> {"nome": ..., "valor": ...}
        "foto": None,         # URL da imagem do personagem (usada no !rg)
        "titulos": ["", ""],  # dois títulos exibidos no !rg
        "saldo": 0,           # dinheiro da ficha (!saldo, !pix, !depositar)
    }


def normalizar_busca(texto: str) -> str:
    """minúsculas sem acento, para comparar nomes de ficha."""
    return sem_acento(texto).lower().strip()


def _listar_candidatos(ctx, consulta: str) -> list[dict]:
    """fichas cujo nome normalizado é igual, começa com ou contém a consulta."""
    q = normalizar_busca(consulta)
    if not q:
        return []
    fichas = list(fichas_do_servidor(ctx).values())
    iguais = [f for f in fichas if normalizar_busca(f["nome"]) == q]
    if iguais:
        return iguais
    prefixo = [f for f in fichas if normalizar_busca(f["nome"]).startswith(q)]
    if prefixo:
        return prefixo
    return [f for f in fichas if q in normalizar_busca(f["nome"])]


def achar_fichas_por_nome(ctx, texto: str) -> dict:
    """acha uma ficha por nome completo, parcial ou sem acento.
    se houver várias, levanta ValueError listando as opções."""
    nome = texto.strip()
    if not nome:
        raise ValueError("Diga o nome da ficha. Veja `!fichas`.")
    candidatos = _listar_candidatos(ctx, nome)
    if not candidatos:
        raise ValueError(f"Não achei a ficha `{nome}`. Veja `!fichas`.")
    if len(candidatos) > 1:
        lista = ", ".join(f"**{f['nome']}**" for f in sorted(candidatos, key=lambda f: f["nome"].lower()))
        raise ValueError(f"Há várias fichas com esse nome: {lista}. Seja mais específico.")
    return candidatos[0]


def pontos_totais(nivel: int) -> int:
    return PONTOS_POR_NIVEL * nivel


def pontos_gastos(atributos: dict) -> int:
    return sum(atributos.values())


def achar_ficha_exata(ctx, texto: str) -> dict:
    """compat: nome completo, parcial ou sem acento (único)."""
    return achar_fichas_por_nome(ctx, texto)


def ficha_no_inicio(ctx, texto: str):
    """se o texto começa com o nome (ou prefixo único) de uma ficha, devolve (ficha, resto).
    prefere o nome mais longo; aceita parcial/sem acento quando não for ambíguo."""
    texto = texto.strip()
    if not texto:
        return None, texto
    baixo = normalizar_busca(texto)
    fichas = list(fichas_do_servidor(ctx).values())

    # 1) nome completo no início (mais longo primeiro)
    melhores = []
    for ficha in fichas:
        k = normalizar_busca(ficha["nome"])
        if baixo.startswith(k) and (len(baixo) == len(k) or baixo[len(k)].isspace()):
            melhores.append((len(k), ficha, len(ficha["nome"])))
    if melhores:
        melhores.sort(key=lambda x: -x[0])
        _, ficha, nlen = melhores[0]
        # avança pelo texto original na mesma quantidade de palavras do nome
        # (usa o tamanho do nome original para fatiar o raw)
        # fatia pelo prefixo normalizado: conta quantos chars do raw correspondem
        return ficha, _cortar_prefixo_nome(texto, ficha["nome"])

    # 2) prefixo parcial único: primeira palavra (ou mais) que case com um único nome
    tokens = texto.split()
    for n in range(len(tokens), 0, -1):
        tentativa = " ".join(tokens[:n])
        candidatos = _listar_candidatos(ctx, tentativa)
        # só aceita se a consulta for prefixo do nome (não "contém no meio")
        q = normalizar_busca(tentativa)
        candidatos = [f for f in candidatos if normalizar_busca(f["nome"]).startswith(q)]
        if len(candidatos) == 1:
            return candidatos[0], " ".join(tokens[n:]).strip()
        if len(candidatos) > 1 and n == len(tokens):
            # o texto inteiro é ambíguo — deixa o caller tratar via achar
            break
    return None, texto


def _cortar_prefixo_nome(texto: str, nome: str) -> str:
    """remove do início de texto o equivalente ao nome da ficha (ignorando acento/caixa)."""
    t_norm = normalizar_busca(texto)
    n_norm = normalizar_busca(nome)
    if not t_norm.startswith(n_norm):
        return texto
    # menor pedaço do texto original que corresponde ao nome inteiro (espaços contam)
    for i in range(1, len(texto) + 1):
        if normalizar_busca(texto[:i]) == n_norm:
            return texto[i:].lstrip()
    return texto


def resolver_ficha(ctx, texto: str, implicita: bool = True):
    """acha a ficha no começo do texto. se não tiver nome e você só tem uma ficha, usa ela."""
    ficha, resto = ficha_no_inicio(ctx, texto)
    if ficha is not None:
        exigir_acesso(ctx, ficha)
        return ficha, resto
    if implicita:
        minhas = fichas_do_dono(ctx)
        if minhas:
            # sem nome da ficha vale a de ordem 1; resto = texto inteiro (ex: "!mudar FOR +2")
            return minhas[0], texto.strip()
        if not texto.strip():
            raise ValueError("Você não tem fichas. Use `!criar Nome`.")
    raise ValueError("Não achei essa ficha. Veja `!fichas`.")


def resolver_nota(ctx, texto: str):
    """devolve (ficha, chave_da_nota, resto). aceita '[ficha] nota ...'.
    sem nome de ficha, procura a nota nas suas fichas (ou em todas, se for adm)."""
    ficha, resto = ficha_no_inicio(ctx, texto)
    if ficha is not None:
        exigir_acesso(ctx, ficha)
    partes = resto.split(maxsplit=1)
    if not partes:
        raise ValueError("Diga o nome da nota.")
    nome, sobra = partes[0], (partes[1] if len(partes) > 1 else "")
    k = nome.lower()
    if ficha is None:
        candidatas = [f for f in fichas_do_servidor(ctx).values() if pode_mexer(ctx, f) and k in f["notas"]]
        if not candidatas:
            raise ValueError(f"Não achei a nota `{nome}` nas suas fichas.")
        if len(candidatas) > 1:
            nomes = ", ".join(f"**{f['nome']}**" for f in candidatas)
            raise ValueError(f"A nota `{nome}` existe em várias fichas ({nomes}). Diga a ficha antes do nome da nota.")
        ficha = candidatas[0]
    elif k not in ficha["notas"]:
        raise ValueError(f"A ficha **{ficha['nome']}** não tem a nota `{nome}`.")
    return ficha, k, sobra


def ler_pares(texto: str, uso: str, permitir_nivel: bool = False, permitir_vitais: bool = False) -> list[tuple[str, int, bool]]:
    """'FOR, AGI 5, 3' -> [('FOR', 5, False), ('AGI', 3, False)]  (sem sinal = valor fixo)
    'FOR, AGI +2, -1' -> [('FOR', 2, True), ('AGI', -1, True)]    (com sinal = soma/tira).
    Com permitir_vitais=True também aceita CRP/MNT (bônus racial flat de Corpo/Mente)."""
    tokens = PADRAO_TOKEN.findall(texto)
    nomes = [t for t in tokens if not PADRAO_NUMERO.fullmatch(t)]
    valores = [t for t in tokens if PADRAO_NUMERO.fullmatch(t)]
    if not nomes or not valores:
        raise ValueError(uso)
    if len(nomes) != len(valores):
        raise ValueError(
            f"Você mandou {len(nomes)} atributo(s) e {len(valores)} valor(es); precisam ser a mesma quantidade.\n{uso}"
        )
    pares = []
    for nome, bruto in zip(nomes, valores):
        k = sem_acento(nome).lower()
        relativo = bruto[0] in "+-"
        valor = int(bruto)
        if k in ALIAS_ATRIBUTOS:
            pares.append((ALIAS_ATRIBUTOS[k], valor, relativo))
        elif permitir_vitais and k in ALIAS_VITAIS:
            pares.append((ALIAS_VITAIS[k], valor, relativo))
        elif permitir_nivel and k in ALIAS_NIVEL:
            pares.append(("NIVEL", valor, relativo))
        else:
            opcoes = ", ".join(ATRIBUTOS)
            if permitir_vitais:
                opcoes += ", CRP, MNT"
            raise ValueError(f"`{nome}` não é um atributo. Use: {opcoes}.")
    return pares


# ---- cartoes (imagens) das fichas
# !olhar, !vida e !atributos desenham a ficha como imagem (igual ao campo) e mandam na DM.

# atributos derivados (documento Infinito E8). cada linha: (sigla, nome, formula, usa_bonus_equip).
# a formula usa as siglas dos atributos e o resultado arredonda para baixo.
# sigla None = derivado sem sigla. todos usam base + bonus racial (!bonusracial); so Corpo e Mente
# (usa_bonus_equip = False) deixam de fora o bonus de armas/equipamento (!bonus).
DERIVADOS = [
    ("CRP", "Corpo", "20 + RES*3", False),
    ("MNT", "Mente", "20 + SAB*3", False),
    ("COM", "Combate", "(FOR + AGI) / 2", True),
    ("PRE", "Precisão", "(INT + SAB) / 2", True),
    (None, "Mobilidade", "5 + AGI", True),
    (None, "Peso carregável", "20 + FOR", True),
    (None, "Percepção", "(SAB + INT + CAR) / 3", True),
    (None, "Enganação", "(SAB / 2) + CAR", True),
    (None, "Persistência Física", "(FOR / 2) + RES", True),
    (None, "Persistência Mágica", "(INT / 2) + SAB", True),
    (None, "Parkour", "(AGI + INT) / 2", True),
    (None, "Instinto / Intuição", "(INT + SAB) / 2", True),
    (None, "Furtividade", "(AGI + SAB + INT) / 3", True),
    (None, "Adrenalina", "(RES + SAB) / 2", True),
    (None, "Atletismo", "(FOR + AGI) / 2", True),
]

ESCALA = 2                       # desenha em 2x e reduz no fim (bordas suaves)
MARGEM = 20
VITAIS = ("CRP", "MNT")          # o que !olhar e !vida destacam: Corpo e Mente

# ---- temas visuais dos cartões (!olhar, !vida, !atributos, !rg)
# cada tema define a paleta; o texto principal fica claro o bastante sobre o fundo.

def _tema_base(**kwargs):
    """preenche um tema com o padrão e sobrescreve o que vier em kwargs."""
    base = {
        "titulo": "Padrão",
        "_chave": "padrao",
        "fundo": (43, 45, 49),
        "painel": (54, 57, 63),
        "linha": (30, 31, 34),
        "texto": (242, 243, 245),
        "suave": (163, 166, 173),
        "nivel": (88, 101, 242),
        "nivel_texto": (214, 218, 255),
        "pontos": (87, 242, 135),
        "erro": (237, 66, 69),
        "atributos": {
            "FOR": (237, 66, 69), "RES": (255, 140, 0), "AGI": (87, 242, 135),
            "INT": (88, 101, 242), "SAB": (180, 120, 255), "CAR": (235, 69, 158),
        },
        "derivados": {"CRP": (237, 84, 84), "MNT": (88, 160, 255)},
        "derivado_padrao": (0, 200, 215),
        "derivado_neutro": (110, 116, 128),
        "rg_fundo": (236, 240, 243),
        "rg_cabecalho": (20, 70, 120),
        "rg_faixa": (180, 40, 40),
        "rg_texto": (25, 30, 40),
        "rg_suave": (90, 100, 115),
        "rg_linha": (180, 190, 200),
        "rg_foto_fundo": (200, 205, 215),
        "rg_borda": (40, 55, 80),
        "rg_titulo": (255, 255, 255),
        "rg_destaque": (255, 220, 180),
        "rg_rodape": (200, 210, 230),
        "rg_vital_crp": (200, 60, 60),
        "rg_vital_mnt": (50, 110, 190),
        "rg_caixa": (255, 255, 255),
    }
    base.update(kwargs)
    # tipografia do tema (pode ser sobrescrita em kwargs)
    if "fontes" not in base:
        base["fontes"] = FONTES_TEMA.get(base.get("_chave", "padrao"), FONTES_TEMA["padrao"])
    return base


TEMAS: dict[str, dict] = {
    "padrao": _tema_base(titulo="Padrão", _chave="padrao"),

    "vicecity": _tema_base(
        titulo="Vice City", _chave="vicecity",
        fundo=(28, 12, 40), painel=(48, 22, 62), linha=(70, 30, 90),
        texto=(255, 240, 250), suave=(210, 160, 200),
        nivel=(255, 70, 160), nivel_texto=(255, 210, 235),
        pontos=(0, 230, 230), erro=(255, 90, 90),
        atributos={
            "FOR": (255, 90, 140), "RES": (255, 140, 80), "AGI": (0, 230, 210),
            "INT": (120, 160, 255), "SAB": (200, 120, 255), "CAR": (255, 80, 180),
        },
        derivados={"CRP": (255, 90, 140), "MNT": (0, 210, 230)},
        derivado_padrao=(255, 160, 80), derivado_neutro=(160, 120, 170),
        rg_fundo=(40, 18, 55), rg_cabecalho=(18, 8, 30), rg_faixa=(255, 70, 160),
        rg_texto=(255, 240, 250), rg_suave=(210, 160, 200), rg_linha=(100, 50, 120),
        rg_foto_fundo=(60, 30, 80), rg_borda=(255, 70, 160),
        rg_titulo=(255, 255, 255), rg_destaque=(0, 230, 230), rg_rodape=(200, 170, 210),
        rg_vital_crp=(255, 90, 140), rg_vital_mnt=(0, 210, 230), rg_caixa=(55, 25, 70),
    ),

    "fulgornegro": _tema_base(
        titulo="Fulgor Negro", _chave="fulgornegro",
        fundo=(10, 8, 12), painel=(28, 18, 24), linha=(50, 25, 35),
        texto=(250, 245, 248), suave=(180, 150, 160),
        nivel=(220, 40, 70), nivel_texto=(255, 200, 210),
        pontos=(255, 120, 160), erro=(255, 60, 60),
        atributos={
            "FOR": (220, 40, 70), "RES": (255, 100, 80), "AGI": (255, 140, 170),
            "INT": (180, 100, 140), "SAB": (200, 80, 120), "CAR": (255, 110, 150),





        },
        derivados={"CRP": (220, 40, 70), "MNT": (255, 130, 170)},
        derivado_padrao=(200, 90, 110), derivado_neutro=(120, 90, 100),
        rg_fundo=(16, 12, 14), rg_cabecalho=(8, 6, 8), rg_faixa=(220, 40, 70),
        rg_texto=(250, 245, 248), rg_suave=(180, 150, 160), rg_linha=(60, 30, 40),
        rg_foto_fundo=(35, 22, 28), rg_borda=(220, 40, 70),
        rg_titulo=(255, 255, 255), rg_destaque=(255, 130, 170), rg_rodape=(190, 160, 170),
        rg_vital_crp=(220, 40, 70), rg_vital_mnt=(255, 130, 170), rg_caixa=(30, 20, 24),
    ),

    "omni": _tema_base(
        titulo="Omni", _chave="omni",
        fundo=(8, 14, 8), painel=(18, 36, 18), linha=(30, 55, 30),
        texto=(235, 255, 235), suave=(140, 180, 140),
        # verde um pouco mais escuro para o número do nível (branco) continuar legível
        nivel=(28, 150, 40), nivel_texto=(210, 255, 210),
        pontos=(80, 230, 80), erro=(220, 60, 50),
        atributos={
            "FOR": (50, 200, 60), "RES": (180, 200, 50), "AGI": (40, 220, 120),
            "INT": (60, 160, 80), "SAB": (100, 200, 140), "CAR": (140, 220, 80),
        },
        derivados={"CRP": (50, 200, 60), "MNT": (80, 200, 160)},
        derivado_padrao=(40, 180, 80), derivado_neutro=(80, 110, 80),
        rg_fundo=(12, 20, 12), rg_cabecalho=(6, 12, 6), rg_faixa=(40, 200, 50),
        rg_texto=(235, 255, 235), rg_suave=(140, 180, 140), rg_linha=(40, 70, 40),
        rg_foto_fundo=(25, 45, 25), rg_borda=(40, 200, 50),
        rg_titulo=(255, 255, 255), rg_destaque=(120, 255, 120), rg_rodape=(160, 200, 160),
        rg_vital_crp=(50, 200, 60), rg_vital_mnt=(80, 200, 160), rg_caixa=(20, 40, 20),
    ),

    "electro": _tema_base(
        titulo="Electro", _chave="electro",
        fundo=(12, 16, 32), painel=(24, 32, 58), linha=(40, 50, 80),
        texto=(255, 250, 230), suave=(180, 190, 160),
        # amarelo mais fechado: número do nível em texto escuro continua legível
        nivel=(230, 185, 20), nivel_texto=(30, 28, 10),
        pontos=(255, 230, 80), erro=(255, 100, 80),
        atributos={
            "FOR": (255, 200, 40), "RES": (255, 160, 40), "AGI": (100, 180, 255),
            "INT": (80, 140, 255), "SAB": (200, 220, 100), "CAR": (255, 220, 100),
        },
        derivados={"CRP": (255, 180, 40), "MNT": (100, 170, 255)},
        derivado_padrao=(255, 220, 80), derivado_neutro=(120, 130, 150),
        rg_fundo=(18, 22, 42), rg_cabecalho=(10, 14, 28), rg_faixa=(255, 210, 40),
        rg_texto=(255, 250, 230), rg_suave=(180, 190, 160), rg_linha=(50, 60, 90),
        rg_foto_fundo=(30, 40, 70), rg_borda=(255, 210, 40),
        # título do RG precisa ser claro sobre o cabeçalho escuro (antes estava quase invisível)
        rg_titulo=(255, 245, 200), rg_destaque=(255, 240, 150), rg_rodape=(200, 210, 180),
        rg_vital_crp=(255, 180, 40), rg_vital_mnt=(100, 170, 255), rg_caixa=(28, 36, 60),
    ),

    "cosmico": _tema_base(
        titulo="Cósmico", _chave="cosmico",
        fundo=(8, 6, 18), painel=(22, 16, 45), linha=(40, 30, 70),
        texto=(240, 235, 255), suave=(160, 150, 200),
        nivel=(160, 100, 255), nivel_texto=(230, 210, 255),
        pontos=(100, 220, 255), erro=(255, 90, 120),
        atributos={
            "FOR": (200, 100, 255), "RES": (140, 120, 255), "AGI": (100, 220, 255),
            "INT": (120, 160, 255), "SAB": (180, 140, 255), "CAR": (255, 120, 200),
        },
        derivados={"CRP": (200, 100, 255), "MNT": (100, 220, 255)},
        derivado_padrao=(160, 140, 255), derivado_neutro=(100, 90, 140),
        rg_fundo=(12, 10, 28), rg_cabecalho=(6, 4, 16), rg_faixa=(160, 100, 255),
        rg_texto=(240, 235, 255), rg_suave=(160, 150, 200), rg_linha=(50, 40, 90),
        rg_foto_fundo=(30, 24, 55), rg_borda=(160, 100, 255),
        rg_titulo=(255, 255, 255), rg_destaque=(100, 220, 255), rg_rodape=(180, 170, 220),
        rg_vital_crp=(200, 100, 255), rg_vital_mnt=(100, 220, 255), rg_caixa=(25, 20, 50),
    ),
    "mare": _tema_base(
        titulo="Maré Azul", _chave="mare",
        fundo=(12, 24, 92), painel=(21, 41, 138), linha=(8, 16, 66),
        texto=(236, 248, 255), suave=(160, 205, 250),
        nivel=(0, 187, 253), nivel_texto=(236, 248, 255),
        pontos=(100, 185, 249), erro=(255, 94, 102),
        atributos={"FOR": (255, 94, 102), "RES": (255, 150, 160), "AGI": (0, 187, 253), "INT": (100, 185, 249), "SAB": (150, 205, 255), "CAR": (255, 196, 214)},
        derivados={"CRP": (255, 94, 102), "MNT": (0, 187, 253)},
        derivado_padrao=(56, 155, 248), derivado_neutro=(69, 116, 184),
        rg_fundo=(21, 41, 138), rg_cabecalho=(12, 24, 92), rg_faixa=(255, 94, 102),
        rg_texto=(236, 248, 255), rg_suave=(160, 205, 250), rg_linha=(69, 116, 184),
        rg_foto_fundo=(12, 24, 92), rg_borda=(0, 187, 253),
        rg_titulo=(255, 255, 255), rg_destaque=(255, 196, 214), rg_rodape=(160, 205, 250),
        rg_vital_crp=(255, 94, 102), rg_vital_mnt=(0, 187, 253), rg_caixa=(12, 24, 92),
    ),

    "medusa": _tema_base(
        titulo="Medusa", _chave="medusa",
        fundo=(17, 11, 11), painel=(52, 16, 13), linha=(90, 14, 11),
        texto=(248, 236, 196), suave=(214, 156, 112),
        nivel=(238, 136, 20), nivel_texto=(248, 236, 196),
        pontos=(227, 210, 138), erro=(255, 92, 60),
        atributos={"FOR": (224, 46, 11), "RES": (238, 136, 20), "AGI": (227, 210, 138), "INT": (255, 170, 70), "SAB": (246, 120, 80), "CAR": (255, 100, 50)},
        derivados={"CRP": (224, 46, 11), "MNT": (238, 136, 20)},
        derivado_padrao=(227, 210, 138), derivado_neutro=(148, 17, 8),
        rg_fundo=(17, 11, 11), rg_cabecalho=(90, 14, 11), rg_faixa=(224, 46, 11),
        rg_texto=(248, 236, 196), rg_suave=(214, 156, 112), rg_linha=(90, 14, 11),
        rg_foto_fundo=(52, 16, 13), rg_borda=(238, 136, 20),
        rg_titulo=(255, 255, 255), rg_destaque=(227, 210, 138), rg_rodape=(214, 156, 112),
        rg_vital_crp=(224, 46, 11), rg_vital_mnt=(238, 136, 20), rg_caixa=(52, 16, 13),
    ),

    "neon": _tema_base(
        titulo="Hyper Neon", _chave="neon",
        fundo=(12, 14, 9), painel=(32, 35, 22), linha=(62, 66, 28),
        texto=(253, 255, 228), suave=(192, 196, 132),
        nivel=(255, 32, 112), nivel_texto=(253, 255, 228),
        pontos=(252, 255, 26), erro=(255, 96, 60),
        atributos={"FOR": (255, 32, 112), "RES": (255, 130, 60), "AGI": (252, 255, 26), "INT": (120, 230, 255), "SAB": (190, 130, 255), "CAR": (255, 110, 180)},
        derivados={"CRP": (255, 32, 112), "MNT": (252, 255, 26)},
        derivado_padrao=(255, 120, 170), derivado_neutro=(120, 124, 80),
        rg_fundo=(252, 255, 26), rg_cabecalho=(12, 14, 9), rg_faixa=(255, 32, 112),
        rg_texto=(12, 14, 9), rg_suave=(70, 74, 20), rg_linha=(12, 14, 9),
        rg_foto_fundo=(232, 236, 20), rg_borda=(12, 14, 9),
        rg_titulo=(255, 255, 255), rg_destaque=(200, 0, 80), rg_rodape=(12, 14, 9),
        rg_vital_crp=(255, 32, 112), rg_vital_mnt=(252, 255, 26), rg_caixa=(232, 236, 20),
    ),

    "dopamina": _tema_base(
        titulo="Dopamina", _chave="dopamina",
        fundo=(131, 56, 236), painel=(96, 34, 188), linha=(70, 20, 148),
        texto=(255, 255, 255), suave=(220, 202, 255),
        nivel=(136, 255, 95), nivel_texto=(255, 255, 255),
        pontos=(136, 255, 95), erro=(255, 176, 160),
        atributos={"FOR": (255, 150, 170), "RES": (255, 196, 100), "AGI": (136, 255, 95), "INT": (130, 235, 255), "SAB": (230, 200, 255), "CAR": (255, 160, 230)},
        derivados={"CRP": (255, 140, 190), "MNT": (110, 240, 255)},
        derivado_padrao=(136, 255, 95), derivado_neutro=(170, 130, 230),
        rg_fundo=(136, 255, 95), rg_cabecalho=(131, 56, 236), rg_faixa=(131, 56, 236),
        rg_texto=(60, 12, 130), rg_suave=(90, 40, 170), rg_linha=(131, 56, 236),
        rg_foto_fundo=(120, 236, 84), rg_borda=(131, 56, 236),
        rg_titulo=(255, 255, 255), rg_destaque=(131, 56, 236), rg_rodape=(60, 12, 130),
        rg_vital_crp=(255, 140, 190), rg_vital_mnt=(110, 240, 255), rg_caixa=(120, 236, 84),
    ),
}

ALIAS_TEMAS = {
    "mare": "mare", "maré": "mare", "mareazul": "mare", "azul": "mare",
    "medusa": "medusa", "aguaviva": "medusa", "laranja": "medusa",
    "neon": "neon", "hyperneon": "neon", "amarelo": "neon",
    "dopamina": "dopamina", "dopamine": "dopamina", "roxo": "dopamina",
    "padrão": "padrao", "default": "padrao", "normal": "padrao",
    "vice": "vicecity", "vicecity": "vicecity", "gta": "vicecity", "gta6": "vicecity",
    "fulgor": "fulgornegro", "fulgornegro": "fulgornegro", "kokusen": "fulgornegro",
    "itadori": "fulgornegro", "yuji": "fulgornegro",
    "ben10": "omni", "ben": "omni", "omnitrix": "omni", "omni": "omni",
    "zapdos": "electro", "eletrico": "electro", "elétrico": "electro",
    "electro": "electro", "thunder": "electro",
    "garou": "cosmico", "cosmic": "cosmico", "cósmico": "cosmico", "cosmico": "cosmico",
}

ARQUIVO_TEMAS = os.path.join(PASTA, "temas.json")
TEMAS_USUARIO: dict[str, str] = {}


def carregar_temas_usuario():
    if not os.path.exists(ARQUIVO_TEMAS):
        return
    try:
        with open(ARQUIVO_TEMAS, encoding="utf-8") as arq:
            TEMAS_USUARIO.update(json.load(arq))
    except (OSError, ValueError):
        pass


def salvar_temas_usuario():
    temporario = ARQUIVO_TEMAS + ".tmp"
    with open(temporario, "w", encoding="utf-8") as arq:
        json.dump(TEMAS_USUARIO, arq, ensure_ascii=False, indent=2)
    os.replace(temporario, ARQUIVO_TEMAS)


carregar_temas_usuario()


def resolver_chave_tema(texto: str) -> str | None:
    bruto = texto.strip().lower()
    k = sem_acento(bruto).replace(" ", "").replace("-", "").replace("_", "")
    if k in TEMAS:
        return k
    for alias, alvo in ALIAS_TEMAS.items():
        if sem_acento(alias).lower().replace(" ", "").replace("-", "").replace("_", "") == k:
            return alvo
    return None


def tema_do_usuario(user_id: int) -> dict:
    chave = TEMAS_USUARIO.get(str(user_id), "padrao")
    return TEMAS.get(chave, TEMAS["padrao"])


def limpo(texto: str) -> str:
    """tira emojis e simbolos que a fonte da imagem nao desenha (viram quadradinhos)."""
    saida = "".join(
        c for c in str(texto)
        if ord(c) <= 0xFFFF and not 0xFE00 <= ord(c) <= 0xFE0F
        and unicodedata.category(c) not in ("So", "Cs", "Cc", "Cf")
    )
    return saida.strip() or "?"


def texto_sobre(cor):
    """escolhe texto claro ou escuro conforme a luminância da cor de fundo (WCAG-ish)."""
    r, g, b = (c / 255 for c in cor[:3])
    # luminância relativa aproximada
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return (20, 20, 20) if lum > 0.55 else (255, 255, 255)


def calcular_derivados(ficha: dict) -> list[dict]:
    """[{'sigla', 'nome', 'formula', 'conta', 'valor'}] dos derivados que tem formula."""
    racial = {s: ficha["atributos"][s] + ficha["bonus"].get(s, 0) for s in ATRIBUTOS}
    total = {s: racial[s] + bonus_extra_de(ficha, s) for s in ATRIBUTOS}
    # bônus racial flat de Corpo/Mente (só !bonusracial; somado depois da fórmula)
    bonus_vitais = {s: int(ficha.get("bonus", {}).get(s, 0)) for s in VITAIS}

    saida = []
    for sigla, nome, formula, usa_bonus in DERIVADOS:
        if not formula:
            continue
        valores = total if usa_bonus else racial

        def colocar(m):
            v = valores.get(m.group())
            if v is None:
                return m.group()
            return str(v) if v >= 0 else f"({v})"

        valor = math.floor(eval(formula, {"__builtins__": {}}, dict(valores)))
        conta = re.sub(r"\b[A-Z]{3}\b", colocar, formula)
        # bônus racial flat (CRP/MNT) entra depois da fórmula
        if sigla in bonus_vitais and bonus_vitais[sigla]:
            flat = bonus_vitais[sigla]
            valor += flat
            conta = f"({conta}) {flat:+d}"
        enfeitar = lambda t: t.replace("*", "×").replace(" / ", " ÷ ")
        saida.append({
            "sigla": sigla or "—", "nome": nome, "valor": valor,
            "formula": enfeitar(formula), "conta": enfeitar(conta),
        })
    # Descanso: 10% do maximo de Corpo ou de Mente (o jogador escolhe), arredondado para baixo
    por_sigla = {d["sigla"]: d for d in saida}
    if "CRP" in por_sigla and "MNT" in por_sigla:
        crp, mnt = por_sigla["CRP"]["valor"], por_sigla["MNT"]["valor"]
        descanso = {
            "sigla": "—", "nome": "Descanso", "formula": "10% do CRP ou do MNT",
            "conta": f"10% de {crp} ou de {mnt}", "valor": f"{crp // 10} - CRP ou {mnt // 10} - MNT",
        }
        posicao = next((i + 1 for i, d in enumerate(saida) if d["nome"] == "Persistência Mágica"), len(saida))
        saida.insert(posicao, descanso)
    return saida


class Pintor:
    """desenha em escala dupla usando coordenadas normais; png() reduz e devolve o arquivo."""

    def __init__(self, largura: int, tema: dict | None = None, altura_max: int = 1600):
        self.largura = largura
        self.tema = tema or TEMAS["padrao"]
        self.img = Image.new("RGB", (largura * ESCALA, altura_max * ESCALA), self.tema["fundo"])
        self.d = ImageDraw.Draw(self.img)

    def painel(self, x, y, w, h, cor=None, raio=14, contorno=None):
        if cor is None:
            cor = self.tema["painel"]
        w, h = max(w, 1), max(h, 1)
        raio = max(0, min(raio, w / 2, h / 2))
        caixa = [round(x * ESCALA), round(y * ESCALA),
                 round((x + w) * ESCALA) - 1, round((y + h) * ESCALA) - 1]
        extra = {"outline": contorno, "width": ESCALA} if contorno else {}
        self.d.rounded_rectangle(caixa, radius=round(raio * ESCALA), fill=cor, **extra)

    def circulo(self, cx, cy, r, cor):
        self.d.ellipse([(cx - r) * ESCALA, (cy - r) * ESCALA, (cx + r) * ESCALA, (cy + r) * ESCALA], fill=cor)

    def linha(self, x1, y1, x2, y2, cor=None):
        if cor is None:
            cor = self.tema["linha"]
        self.d.line([x1 * ESCALA, y1 * ESCALA, x2 * ESCALA, y2 * ESCALA], fill=cor, width=ESCALA)

    def texto(self, x, y, txt, tam, cor=None, ancora="la", negrito=True):
        if cor is None:
            cor = self.tema["texto"]
        txt = str(txt)
        if not txt:
            return
        px = round(max(tam, TAMANHO_MINIMO) * ESCALA)
        font, esticar, contorno = fonte_para(txt, px, negrito, self.tema)

        # a posição vertical segue a fonte de referência, então não muda de um tema para outro
        ref = fonte(px, negrito)
        if ancora[1] == "m":
            base = y * ESCALA - ref.getbbox("H", anchor="ls")[1] / 2
        else:
            base = y * ESCALA + ref.getmetrics()[0]

        caixa = font.getbbox(txt, anchor="ls", stroke_width=contorno)
        esq, topo = math.floor(caixa[0]), math.floor(caixa[1])
        w, h = math.ceil(caixa[2]) - esq, math.ceil(caixa[3]) - topo
        if w <= 0 or h <= 0:
            return
        mascara = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mascara).text((-esq, -topo), txt, font=font, fill=255, anchor="ls",
                                     stroke_width=contorno, stroke_fill=255)
        if esticar != 1.0:
            mascara = mascara.resize((max(1, round(w * esticar)), h), Image.LANCZOS)
        avanco = font.getlength(txt) * esticar
        inicio = x * ESCALA - avanco * {"l": 0, "m": 0.5, "r": 1}[ancora[0]]
        self.img.paste(cor, (round(inicio + esq * esticar), round(base + topo)), mascara)

    def largura_de(self, txt, tam, negrito=True) -> float:
        px = round(max(tam, TAMANHO_MINIMO) * ESCALA)
        font, esticar, contorno = fonte_para(str(txt), px, negrito, self.tema)
        return (font.getlength(str(txt)) * esticar + 2 * contorno) / ESCALA

    def caber(self, txt, tam, largura_max, negrito=True) -> str:
        """corta o texto com reticencias se nao couber na largura."""
        if self.largura_de(txt, tam, negrito) <= largura_max:
            return txt
        while txt and self.largura_de(txt + "…", tam, negrito) > largura_max:
            txt = txt[:-1]
        return txt.rstrip() + "…"

    def barra(self, x, y, w, h, fracao, cor, fundo=None):
        if fundo is None:
            fundo = self.tema["linha"]
        self.painel(x, y, w, h, fundo, raio=h / 2)
        fracao = max(0.0, min(1.0, fracao))
        if fracao > 0:
            self.painel(x, y, max(h, w * fracao), h, cor, raio=h / 2)

    def png(self, fim) -> io.BytesIO:
        recorte = self.img.crop((0, 0, self.largura * ESCALA, round(fim * ESCALA)))
        final = recorte.resize((self.largura, round(fim)), Image.LANCZOS)
        saida = io.BytesIO()
        final.save(saida, format="PNG")
        saida.seek(0)
        return saida


def cabecalho_cartao(p: Pintor, y, ficha: dict, dono: str) -> float:
    """cabeçalho minimalista: nome, nível, dono e pontos."""
    t = p.tema
    x, w = MARGEM, p.largura - 2 * MARGEM
    h = 78

    # faixa fina de destaque à esquerda
    p.painel(x, y, 4, h, t["nivel"], raio=2)

    # nome + dono
    p.texto(x + 18, y + 10, p.caber(limpo(ficha["nome"]), 26, w - 160), 26)
    p.texto(x + 18, y + 42, p.caber(limpo(dono), 13, w - 160, False), 13, t["suave"], negrito=False)

    # nível (canto superior direito)
    rx = x + w - 8
    p.texto(rx, y + 8, "NV", 11, t["suave"], "ra")
    p.texto(rx, y + 22, str(ficha["nivel"]), 28, t["nivel"], "ra")

    # pontos
    gastos, total = pontos_gastos(ficha["atributos"]), pontos_totais(ficha["nivel"])
    livres = total - gastos
    p.texto(rx, y + 54, f"{gastos}/{total}", 13, t["texto"], "ra", negrito=False)
    cor_bar = t["pontos"] if livres >= 0 else t["erro"]
    p.barra(rx - 100, y + 70, 100, 3, gastos / total if total else 0, cor_bar)

    # linha separadora
    p.linha(x, y + h + 4, x + w, y + h + 4, t["linha"])
    return y + h + 8


def rodape_cartao(p: Pintor, y, texto: str) -> float:
    t = p.tema
    p.linha(MARGEM, y, p.largura - MARGEM, y, t["linha"])
    p.texto(MARGEM + 2, y + 8, p.caber(texto, 11, p.largura - 2 * MARGEM - 4, False),
            11, t["suave"], negrito=False)
    return y + 24 + MARGEM


def vital_atual(ficha: dict, sigla: str, maximo: int) -> int:
    """CRP/MNT atual = maximo - dano sofrido, sempre entre 0 e o maximo.
    guarda o dano (e nao o valor atual) para a ficha acompanhar quando o maximo muda."""
    dano = int(ficha.get("dano", {}).get(sigla, 0))
    return max(0, min(maximo - dano, maximo))


def painel_vital(p: Pintor, x, y, w, h, d: dict):
    """Corpo / Mente — bloco limpo com acento lateral."""
    t = p.tema
    cor = t["derivados"].get(d["sigla"], t["derivado_padrao"])
    p.painel(x, y, w, h, t["painel"], raio=10)
    p.painel(x, y, 3, h, cor, raio=1.5)
    p.texto(x + 16, y + 12, d["nome"].upper(), 14, cor)
    p.texto(x + 16, y + 36, p.caber(f"{d['sigla']}  {d['conta']}", 14, w - 100, False), 14, t["suave"], negrito=False)
    p.texto(x + w - 14, y + h / 2 - 4, d.get("exibir", str(d["valor"])), 30 if "exibir" in d else 36,
            t["texto"], "rm")


def tile_atributo(p: Pintor, x: int, y: int, w: int, h: int, sigla: str, ficha: dict):
    """atributo minimalista: sigla, valor, barra fina."""
    t = p.tema
    base, racial, extra = ficha["atributos"][sigla], ficha["bonus"][sigla], bonus_extra_de(ficha, sigla)
    total = base + racial + extra
    cor = t["atributos"][sigla]
    p.painel(x, y, w, h, t["painel"], raio=10)
    p.texto(x + 14, y + 12, sigla, 16, cor)
    p.texto(x + 14, y + 34, NOMES_ATRIBUTOS[sigla], 11, t["suave"], negrito=False)
    p.texto(x + w - 14, y + 10, str(total), 28, t["texto"], "ra")
    detalhe = f"{base}" + (f" {racial:+d} raça" if racial else "") + (f" {extra:+d} bônus" if extra else "")
    p.texto(x + w - 14, y + 40, detalhe, 11, t["suave"], "ra", negrito=False)
    p.barra(x + 14, y + h - 12, w - 28, 3, total / ATRIBUTO_MAX if ATRIBUTO_MAX else 0, cor)


def cartao_principal(ficha: dict, dono: str, tema: dict | None = None) -> io.BytesIO:
    """!olhar: nivel, Corpo, Mente e os atributos principais."""
    p = Pintor(760, tema=tema)
    y = cabecalho_cartao(p, MARGEM, ficha, dono) + 12
    gap = 12

    vitais = [d for d in calcular_derivados(ficha) if d["sigla"] in VITAIS]
    if vitais:
        w = (p.largura - 2 * MARGEM - gap * (len(vitais) - 1)) / len(vitais)
        for i, d in enumerate(vitais):
            d["exibir"] = f"{vital_atual(ficha, d['sigla'], d['valor'])}/{d['valor']}"
            painel_vital(p, MARGEM + i * (w + gap), y, w, 86, d)
        y += 86 + gap

    w = (p.largura - 2 * MARGEM - 2 * gap) / 3
    linhas = -(-len(ATRIBUTOS) // 3)
    for i, s in enumerate(ATRIBUTOS):
        tile_atributo(p, MARGEM + (i % 3) * (w + gap), y + (i // 3) * (84 + gap), w, 84, s, ficha)
    y += linhas * 84 + (linhas - 1) * gap + gap

    # saldo (dinheiro da ficha)
    t = p.tema
    p.painel(MARGEM, y, p.largura - 2 * MARGEM, 52, t["painel"], raio=10)
    p.painel(MARGEM, y, 3, 52, t["pontos"], raio=1.5)
    p.texto(MARGEM + 16, y + 26, "SALDO", 13, t["suave"], "lm")
    p.texto(p.largura - MARGEM - 16, y + 26, formatar_dinheiro(saldo_de(ficha)), 26, t["texto"], "rm")
    y += 52 + 16

    notas = [limpo(n["nome"]) for n in ficha["notas"].values()]
    y = rodape_cartao(p, y, "Notas: " + (", ".join(notas) if notas else "nenhuma"))
    return p.png(y)


def cartao_vida(ficha: dict, dono: str, tema: dict | None = None) -> io.BytesIO:
    """!vida: Corpo e Mente."""
    p = Pintor(620, tema=tema)
    t = p.tema
    y = cabecalho_cartao(p, MARGEM, ficha, dono) + 14
    vitais = [d for d in calcular_derivados(ficha) if d["sigla"] in VITAIS]
    if not vitais:
        p.texto(MARGEM + 4, y, "Corpo e Mente ainda não têm fórmula (veja DERIVADOS no bot.py).", 14,
                t["suave"], negrito=False)
        y += 30
    else:
        gap, h = 14, 190
        w = (p.largura - 2 * MARGEM - gap * (len(vitais) - 1)) / len(vitais)
        for i, d in enumerate(vitais):
            x = MARGEM + i * (w + gap)
            cor = t["derivados"].get(d["sigla"], t["derivado_padrao"])
            p.painel(x, y, w, h, misturar(t["painel"], cor, 0.16), contorno=misturar(t["painel"], cor, 0.5))
            p.painel(x + 16, y + 20, 5, 36, cor, raio=2.5)
            p.texto(x + 30, y + 18, d["nome"].upper(), 20, cor)
            p.texto(x + 30, y + 46, d["sigla"], 12, t["suave"], negrito=False)
            atual = vital_atual(ficha, d["sigla"], d["valor"])
            p.texto(x + w / 2, y + 100, str(atual), 72, t["texto"], "mm")
            p.texto(x + w / 2, y + 144, f"de {d['valor']}", 16, t["suave"], "mm", negrito=False)
            p.texto(x + w / 2, y + h - 24, p.caber(f"{d['formula']}  →  {d['conta']}", 13, w - 24, False),
                    13, t["suave"], "mm", negrito=False)
        y += h + 16
    y = rodape_cartao(p, y, "Atual e máximo (base + bônus racial; o bônus de equipamento não conta)")
    return p.png(y)


def cartao_atributos(ficha: dict, dono: str, tema: dict | None = None) -> io.BytesIO:
    """!atributos: todos os atributos e os derivados."""
    p = Pintor(760, tema=tema)
    t = p.tema
    x, w, linha = MARGEM, 760 - 2 * MARGEM, 46
    col_base, col_raca, col_bonus, col_total = x + w - 290, x + w - 200, x + w - 112, x + w - 22
    y = cabecalho_cartao(p, MARGEM, ficha, dono) + 20

    def chip(ry, sigla, cor):
        p.painel(x + 14, ry + 10, 56, 26, cor, raio=8)
        p.texto(x + 42, ry + 23, sigla, 14, texto_sobre(cor), "mm")

    p.texto(x + 4, y, "ATRIBUTOS", 12, t["suave"])
    for rotulo, cx in (("BASE", col_base), ("RAÇA", col_raca), ("BÔNUS", col_bonus), ("TOTAL", col_total)):
        p.texto(cx, y, rotulo, 11, t["suave"], "ra")
    y += 22
    p.painel(x, y, w, linha * len(ATRIBUTOS))
    for i, s in enumerate(ATRIBUTOS):
        ry = y + i * linha
        if i:
            p.linha(x + 14, ry, x + w - 14, ry)
        base, racial, extra = ficha["atributos"][s], ficha["bonus"][s], bonus_extra_de(ficha, s)
        cor = t["atributos"][s]
        chip(ry, s, cor)
        p.texto(x + 84, ry + 14, p.caber(NOMES_ATRIBUTOS[s], 16, 142, False), 16, t["texto"], negrito=False)
        p.barra(x + 232, ry + 20, 120, 6, (base + racial + extra) / ATRIBUTO_MAX if ATRIBUTO_MAX else 0, cor)
        p.texto(col_base, ry + 11, str(base), 20, t["texto"], "ra")
        for coluna, valor in ((col_raca, racial), (col_bonus, extra)):
            if valor:
                p.texto(coluna, ry + 11, f"{valor:+d}", 20, t["pontos"] if valor > 0 else t["erro"], "ra")
            else:
                p.texto(coluna, ry + 11, "—", 20, t["suave"], "ra")
        p.texto(col_total, ry + 9, str(base + racial + extra), 24, t["texto"], "ra")
    y += len(ATRIBUTOS) * linha + 16

    derivados = calcular_derivados(ficha)
    if derivados:
        p.texto(x + 4, y, "DERIVADOS", 12, t["suave"])
        p.texto(x + 290, y, "FÓRMULA", 11, t["suave"])
        p.texto(col_total, y, "VALOR", 11, t["suave"], "ra")
        y += 22
        p.painel(x, y, w, linha * len(derivados))
        for i, d in enumerate(derivados):
            ry = y + i * linha
            if i:
                p.linha(x + 14, ry, x + w - 14, ry)
            if d["sigla"] == "—":
                cor_chip = t["derivado_neutro"]
            else:
                cor_chip = t["derivados"].get(d["sigla"], t["derivado_padrao"])
            chip(ry, d["sigla"], cor_chip)
            p.texto(x + 84, ry + 14, p.caber(limpo(d["nome"]), 16, 196, False), 16, t["texto"], negrito=False)
            largura_valor = p.largura_de(str(d["valor"]), 17) if isinstance(d["valor"], str) else 50
            espaco = col_total - largura_valor - 12 - (x + 290)
            p.texto(x + 290, ry + 15, p.caber(d["formula"], 15, espaco, False), 15, t["suave"], negrito=False)
            if isinstance(d["valor"], str):          # Descanso: "3 - CRP ou 3 - MNT"
                p.texto(col_total, ry + 14, d["valor"], 17, t["texto"], "ra")
            else:
                p.texto(col_total, ry + 9, str(d["valor"]), 24, t["texto"], "ra")
        y += linha * len(derivados) + 22

    y = rodape_cartao(p, y - 6, "Corpo e Mente: base + raça. Demais derivados: também o bônus de equipamento.")
    return p.png(y)


# ---- foto / RG

MAX_FOTO_BYTES = 4 * 1024 * 1024   # 4 MB
PADRAO_URL = re.compile(r"^https?://\S+$", re.IGNORECASE)


def baixar_imagem(url: str) -> Image.Image:
    """baixa uma imagem de URL (bloqueante; use com asyncio.to_thread)."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "DiscordBot-Ficha/1.0"},
    )
    try:
        with urllib.request.urlopen(req, timeout=12) as resp:
            tipo = (resp.headers.get("Content-Type") or "").split(";")[0].strip().lower()
            # alguns CDNs mandam octet-stream; a validação de verdade é o PIL abaixo
            if tipo and not (
                tipo.startswith("image/")
                or tipo in ("application/octet-stream", "binary/octet-stream", "application/binary")
            ):
                raise ValueError(f"O link não parece ser uma imagem (Content-Type: `{tipo}`).")
            dados = resp.read(MAX_FOTO_BYTES + 1)
    except urllib.error.HTTPError as e:
        raise ValueError(f"Não consegui baixar a imagem (HTTP {e.code}).") from e
    except urllib.error.URLError as e:
        raise ValueError(f"Não consegui acessar o link: {e.reason}") from e
    except TimeoutError as e:
        raise ValueError("O download da imagem demorou demais.") from e
    if len(dados) > MAX_FOTO_BYTES:
        raise ValueError(f"A imagem é grande demais (máx. {MAX_FOTO_BYTES // (1024 * 1024)} MB).")
    try:
        img = Image.open(io.BytesIO(dados))
        img.load()
    except Exception as e:
        raise ValueError("O arquivo baixado não é uma imagem válida.") from e
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGBA" if "A" in img.getbands() else "RGB")
    return img


def encaixar_foto(foto: Image.Image, largura: int, altura: int) -> Image.Image:
    """corta e redimensiona a foto para caber exatamente no retângulo (cover)."""
    if foto.mode == "RGBA":
        base = Image.new("RGB", foto.size, (220, 220, 220))
        base.paste(foto, mask=foto.split()[3])
        foto = base
    elif foto.mode != "RGB":
        foto = foto.convert("RGB")
    fw, fh = foto.size
    escala = max(largura / fw, altura / fh)
    nw, nh = max(1, int(fw * escala)), max(1, int(fh * escala))
    foto = foto.resize((nw, nh), Image.LANCZOS)
    x0 = (nw - largura) // 2
    y0 = (nh - altura) // 4          # corta mais embaixo que em cima, para não cortar a cabeça
    return foto.crop((x0, y0, x0 + largura, y0 + altura))


def cartao_rg(ficha: dict, dono: str, foto: Image.Image | None = None, tema: dict | None = None) -> io.BytesIO:
    """RG: foto em retrato (3x4), nome, nível, dono e dois títulos.
    as cores vêm do tema recebido (o do DONO da ficha, escolhido em !rg)."""
    t = tema or TEMAS["padrao"]
    W, H = 940, 560
    p = Pintor(W, tema=t, altura_max=H)
    p.painel(0, 0, W, H, t["rg_fundo"], raio=0)

    # faixa superior e cabeçalho
    p.painel(0, 0, W, 6, t["rg_faixa"], raio=0)
    p.texto(28, 20, "REGISTRO DE PERSONAGEM", 20, t["rg_suave"])
    p.texto(W - 28, 16, "RG", 28, t["rg_destaque"], "ra")
    p.linha(28, 54, W - 28, 54, t["rg_linha"])

    # foto em retrato 3x4
    fx, fy, fw, fh = 28, 68, 330, 440
    p.d.rounded_rectangle([(fx - 4) * ESCALA, (fy - 4) * ESCALA, (fx + fw + 4) * ESCALA, (fy + fh + 4) * ESCALA],
                          radius=8 * ESCALA, outline=t["rg_borda"], width=3 * ESCALA)
    if foto is not None:
        try:
            p.img.paste(encaixar_foto(foto, fw * ESCALA, fh * ESCALA), (fx * ESCALA, fy * ESCALA))
        except Exception:
            foto = None
    if foto is None:
        p.painel(fx, fy, fw, fh, t["rg_foto_fundo"], raio=0)
        p.texto(fx + fw / 2, fy + fh / 2 - 14, "SEM FOTO", 26, t["rg_suave"], "mm")
        p.texto(fx + fw / 2, fy + fh / 2 + 22, "!foto Nome url", 17, t["rg_suave"], "mm", negrito=False)

    # campos
    tx = fx + fw + 36
    tw = W - tx - 28

    def campo(y, rotulo, valor, tam):
        p.texto(tx, y, rotulo.upper(), 16, t["rg_suave"])
        p.texto(tx, y + 24, p.caber(limpo(str(valor)), tam, tw), tam, t["rg_texto"])
        linha_y = y + 24 + tam + 14
        p.linha(tx, linha_y, tx + tw, linha_y, t["rg_linha"])
        return linha_y + 16

    y = 70
    y = campo(y, "Nome", ficha["nome"], 40)
    y = campo(y, "Nível", ficha["nivel"], 32)
    y = campo(y, "Dono", dono, 28)

    # títulos
    titulos = list(ficha.get("titulos") or ["", ""])
    while len(titulos) < 2:
        titulos.append("")
    p.texto(tx, y, "TÍTULOS", 16, t["rg_suave"])
    for i, valor in enumerate(titulos[:2]):
        valor = valor if (valor or "").strip() else "—"
        p.texto(tx, y + 28 + i * 40, p.caber(limpo(valor), 26, tw), 26, t["rg_texto"])

    # rodapé
    p.linha(28, H - 36, W - 28, H - 36, t["rg_linha"])
    p.texto(28, H - 18, f"tema {t['titulo']}", 14, t["rg_rodape"], "lm", negrito=False)
    p.texto(W - 28, H - 18, f"nv. {ficha['nivel']}", 15, t["rg_destaque"], "rm")
    return p.png(H)


def ficha_alvo(ctx, raw: str) -> dict:
    """ficha de !olhar, !vida e !atributos: pelo nome (parcial ok) ou, sem nome, a sua unica ficha."""
    if raw.strip():
        ficha = achar_fichas_por_nome(ctx, raw)
        exigir_acesso(ctx, ficha)
        return ficha
    return ficha_principal(ctx)


async def enviar_cartao(ctx, raw: str, desenhar, nome_arquivo: str):
    ficha = ficha_alvo(ctx, raw)
    dono = await nome_do_dono(ctx, ficha["dono"])
    tema = tema_do_usuario(ficha["dono"])
    imagem = await asyncio.to_thread(desenhar, ficha, dono, tema)    # fora do loop, como o campo
    await responder(ctx, arquivo=discord.File(imagem, filename=nome_arquivo), dm=True)


# ---- cartões das respostas (todo comando responde com imagem no tema)

LARGURA_AVISO = 620
ALTURA_PAGINA = 1300
TITULOS_COMANDO = {
    "d": "Dados", "mapa": "Mapa", "x": "Mapa", "adicionar": "Mapa", "mover": "Mapa", "tamanho": "Mapa",
    "renomear": "Mapa", "remover": "Mapa", "marcar": "Marcações", "desmarcar": "Marcações",
    "salvar": "Mapas salvos", "carregar": "Mapas salvos", "desligar": "Mapa", "desfazer": "Mapas salvos",
    "mapas": "Mapas salvos", "criar": "Nova ficha", "transferir": "Fichas", "fichas": "Fichas", "rg": "RG",
    "titulo": "RG", "foto": "RG", "tema": "Temas", "mudar": "Atributos", "bônus": "Bônus",
    "bônusracial": "Bônus racial", "renomearficha": "Fichas", "apagarficha": "Apagar ficha",
    "ordem": "Ordem das fichas", "saldo": "Saldo", "pix": "Pix", "depositar": "Depósito",
    "dano": "Dano", "curar": "Cura", "anotar": "Notas", "reescrever": "Notas", "rasgar": "Notas",
    "renomearnota": "Notas", "ler": "Nota", "notas": "Notas", "caderno": "Caderno", "ajuda": "Ajuda",
}
PADRAO_TRECHO = re.compile(r"(`[^`]*`|\*\*.+?\*\*)")
PADRAO_ERRO = re.compile(r"^(Não|Já existe|O .+ (precisa|pode|aceita)|A .+ (precisa|são)|Só |Diga|Mencione|"
                         r"Tema desconhecido|Há várias|Pontos insuficientes|Saldo insuficiente|Esse|Depois)")


def sem_simbolos(texto: str) -> str:
    """como limpo(), mas mantém os espaços (para juntar trechos na mesma linha)."""
    return "".join(c for c in str(texto)
                   if ord(c) <= 0xFFFF and not 0xFE00 <= ord(c) <= 0xFE0F
                   and unicodedata.category(c) not in ("So", "Cs", "Cc", "Cf"))


def quebrar_linha(p: Pintor, linha: str, tam: int, largura: float, markdown: bool) -> list[list]:
    """quebra uma linha em várias; cada uma é uma lista de (palavra, estilo)."""
    pedacos = []
    if markdown:
        if len(linha) > 2 and linha.startswith("_") and linha.endswith("_"):
            linha = linha[1:-1]
        for parte in PADRAO_TRECHO.split(linha):
            if parte.startswith("**") and parte.endswith("**") and len(parte) > 4:
                pedacos.append((parte[2:-2].replace("`", ""), "negrito"))
            elif parte.startswith("`") and parte.endswith("`") and len(parte) > 1:
                pedacos.append((parte[1:-1], "codigo"))
            else:
                pedacos.append((parte, "normal"))
    else:
        pedacos.append((linha, "normal"))

    saida, atual, usado = [], [], 0.0
    for texto, estilo in pedacos:
        negrito = estilo != "normal"
        for palavra in re.findall(r"\S+|\s+", sem_simbolos(texto)):
            if palavra.isspace():
                palavra = " "
                if not atual:
                    continue
            w = p.largura_de(palavra, tam, negrito)
            if usado + w > largura and atual:
                saida.append(atual)
                atual, usado = [], 0.0
                if palavra == " ":
                    continue
            while w > largura and len(palavra) > 1:        # palavra enorme (link): corta
                n = len(palavra)
                while n > 1 and p.largura_de(palavra[:n], tam, negrito) > largura:
                    n -= 1
                saida.append([(palavra[:n], estilo)])
                palavra = palavra[n:]
                w = p.largura_de(palavra, tam, negrito)
            atual.append((palavra, estilo))
            usado += w
    saida.append(atual)
    return saida


def cartoes_texto(titulo: str, texto: str, tema: dict, tom: str = "info", markdown: bool = True,
                  largura: int = LARGURA_AVISO) -> list[io.BytesIO]:
    """cartão(ões) de uma resposta em texto; textos longos viram várias páginas."""
    tam, passo = 17, 29
    medidor = Pintor(10, tema=tema, altura_max=10)
    util = largura - 2 * MARGEM - 32
    linhas = []
    for bruta in str(texto).strip("\n").split("\n"):
        linhas += quebrar_linha(medidor, bruta, tam, util, markdown)
    por_pagina = (ALTURA_PAGINA - 120) // passo
    paginas = [linhas[i:i + por_pagina] for i in range(0, len(linhas), por_pagina)]

    saidas = []
    for n, pagina in enumerate(paginas, 1):
        altura = MARGEM * 2 + 56 + len(pagina) * passo + 28
        p = Pintor(largura, tema=tema, altura_max=altura)
        t = p.tema
        cor = {"ok": t["pontos"], "erro": t["erro"], "alerta": t["derivado_padrao"]}.get(tom, t["nivel"])
        p.painel(MARGEM, MARGEM, 4, 38, cor, raio=2)
        p.texto(MARGEM + 18, MARGEM + 19, p.caber(limpo(titulo), 24, largura - 160), 24, ancora="lm")
        if len(paginas) > 1:
            p.texto(largura - MARGEM, MARGEM + 19, f"{n}/{len(paginas)}", 14, t["suave"], "rm", negrito=False)
        y = MARGEM + 52
        p.painel(MARGEM, y, largura - 2 * MARGEM, len(pagina) * passo + 24, t["painel"], raio=12)
        y += 14
        for linha in pagina:
            x = MARGEM + 16
            for palavra, estilo in linha:
                negrito = estilo != "normal"
                w = p.largura_de(palavra, tam, negrito)
                if estilo == "codigo" and palavra != " ":
                    p.painel(x - 2, y - 2, w + 4, 26, t["linha"], raio=5)
                p.texto(x, y + 11, palavra, tam, t["texto"], "lm", negrito=negrito)
                x += w
            y += passo
        saidas.append(p.png(altura))
    return saidas


async def trocar_mencoes(ctx, texto: str) -> str:
    """<@id> não vira nome dentro de uma imagem: troca pelo nome de exibição."""
    for bruto in set(PADRAO_MENCAO.findall(texto)):
        ident = int(re.sub(r"\D", "", bruto))
        nome = await nome_do_dono(ctx, ident) if ctx.guild else f"usuário {ident}"
        texto = texto.replace(bruto, f"@{nome}")
    return texto


async def enviar_imagens(destino, imagens: list, nome: str, texto_reserva: str, conteudo: str = ""):
    """manda até 10 imagens por mensagem; sem permissão de anexar, manda o texto."""
    try:
        for i in range(0, len(imagens), 10):
            arquivos = [discord.File(img, filename=f"{nome}{i + n}.png") for n, img in enumerate(imagens[i:i + 10])]
            await destino.send((conteudo or None) if i == 0 else None, files=arquivos,
                               allowed_mentions=SEM_MENCOES)
    except discord.Forbidden:
        await destino.send(texto_reserva[:LIMITE_BLOCO], allowed_mentions=SEM_MENCOES)


async def avisar(ctx, texto: str, tom: str | None = None, titulo: str | None = None,
                 destino=None, markdown: bool = True):
    """responde com cartão no tema de quem usou o comando."""
    texto = await trocar_mencoes(ctx, str(texto))
    comando = ctx.command.name if ctx.command else ""
    if tom is None:
        if texto.startswith(("✅", "💾", "📜", "🔁", "🏷", "🖼", "✏", "🗑", "📝", "🔌", "🎨 Tema")):
            tom = "ok"
        elif texto.startswith(("⚠", "Uso", "Tempo esgotado")):
            tom = "alerta"
        elif PADRAO_ERRO.match(texto):
            tom = "erro"
        else:
            tom = "info"
    titulo = titulo or TITULOS_COMANDO.get(comando, "Aviso")
    imagens = await asyncio.to_thread(cartoes_texto, titulo, texto, tema_do_usuario(ctx.author.id), tom, markdown)
    await enviar_imagens(destino or ctx, imagens, "cartao", texto)


def cartao_dado(nome: str, lados: int, rolagem: int, conta: str, total: str, tema: dict) -> io.BytesIO:
    p = Pintor(520, tema=tema, altura_max=330)
    t = p.tema
    critico = lados > 1 and rolagem == lados
    falha = lados > 1 and rolagem == 1
    cor = t["pontos"] if critico else t["erro"] if falha else t["nivel"]
    p.painel(MARGEM, MARGEM, 4, 44, cor, raio=2)
    p.texto(MARGEM + 18, MARGEM + 2, p.caber(limpo(nome), 22, 350), 22)
    p.texto(MARGEM + 18, MARGEM + 30, f"girou um d{lados}", 14, t["suave"], negrito=False)
    if critico or falha:
        p.texto(520 - MARGEM, MARGEM + 22, "MÁXIMO!" if critico else "MÍNIMO", 18, cor, "rm")
    p.painel(MARGEM, 80, 480, 210, misturar(t["painel"], cor, 0.16), contorno=misturar(t["painel"], cor, 0.5))
    p.texto(260, 165 if conta else 185, total, 96 if len(total) <= 8 else 52, t["texto"], "mm")
    if conta:
        p.texto(260, 256, p.caber(conta, 20, 450, False), 20, t["suave"], "mm", negrito=False)
    return p.png(310)


def cartao_dano(ficha: dict, dono: str, tema: dict, sigla: str, nome: str, antes: int, depois: int,
                maximo: int, comando: str) -> io.BytesIO:
    p = Pintor(620, tema=tema, altura_max=420)
    t = p.tema
    y = cabecalho_cartao(p, MARGEM, ficha, dono) + 14
    cor = t["derivados"].get(sigla, t["derivado_padrao"])
    efeito = t["erro"] if comando == "dano" else t["pontos"]
    p.painel(MARGEM, y, 580, 170, misturar(t["painel"], cor, 0.16), contorno=misturar(t["painel"], cor, 0.5))
    p.texto(MARGEM + 18, y + 16, nome.upper(), 20, cor)
    p.texto(600 - 18, y + 16, f"{'DANO' if comando == 'dano' else 'CURA'}  {depois - antes:+d}", 22, efeito, "ra")
    p.texto(310, y + 82, f"{depois} / {maximo}", 56, t["texto"], "mm")
    # barra: o trecho perdido/recuperado fica na cor do efeito
    x, w = MARGEM + 18, 544
    fim = maximo or 1
    trecho = misturar(t["linha"], efeito, 0.35) if comando == "dano" else efeito   # perdido fica apagado
    p.barra(x, y + 128, w, 18, max(antes, depois) / fim, trecho)
    if min(antes, depois) > 0:
        p.painel(x, y + 128, max(18, w * min(antes, depois) / fim), 18, cor, raio=9)
    y += 186
    estado = f"{nome} chegou a 0" if depois == 0 else f"{nome} no máximo" if depois == maximo else f"antes: {antes}"
    return p.png(rodape_cartao(p, y, estado))


def cartao_dinheiro(titulo: str, rotulo: str, valor: str, detalhes: list, tema: dict) -> io.BytesIO:
    altura = 250 + 30 * len(detalhes)
    p = Pintor(620, tema=tema, altura_max=altura)
    t = p.tema
    p.painel(MARGEM, MARGEM, 4, 38, t["pontos"], raio=2)
    p.texto(MARGEM + 18, MARGEM + 19, p.caber(limpo(titulo), 24, 550), 24, ancora="lm")
    p.painel(MARGEM, 72, 580, 130, t["painel"], raio=12)
    p.texto(310, 98, rotulo.upper(), 14, t["suave"], "mm")
    p.texto(310, 154, valor, 56 if len(valor) <= 14 else 36, t["texto"], "mm")
    y = 218
    for linha in detalhes:
        p.texto(MARGEM + 4, y, p.caber(limpo(linha), 17, 570, False), 17, t["suave"], negrito=False)
        y += 30
    return p.png(y + 12)


async def enviar_dinheiro(ctx, ficha: dict, titulo: str, rotulo: str, valor: int, detalhes: list, dm=False):
    """cartão de saldo/pix/depósito no tema do dono da ficha."""
    texto_valor = formatar_dinheiro(valor)
    detalhes = [await trocar_mencoes(ctx, d) for d in detalhes]
    imagem = await asyncio.to_thread(cartao_dinheiro, titulo, rotulo, texto_valor, detalhes,
                                     tema_do_usuario(ficha["dono"]))
    if dm:
        await responder(ctx, arquivo=discord.File(imagem, filename="dinheiro.png"), dm=True)
    else:
        await enviar_imagens(ctx, [imagem], "dinheiro", f"{titulo} · {rotulo}: {texto_valor}")


def cartao_temas(atual: str, tema: dict) -> io.BytesIO:
    """lista de temas, cada linha pintada com as cores do próprio tema."""
    altura = 130 + 74 * len(TEMAS)
    p = Pintor(620, tema=tema, altura_max=altura)
    p.painel(MARGEM, MARGEM, 4, 38, p.tema["nivel"], raio=2)
    p.texto(MARGEM + 18, MARGEM + 19, "Temas  (!tema nome)", 24, ancora="lm")
    y = 74
    for chave_t, t in TEMAS.items():
        p.tema = t
        p.painel(MARGEM, y, 580, 64, t["painel"], raio=12, contorno=t["nivel"] if chave_t == atual else t["linha"])
        p.texto(MARGEM + 18, y + 10, t["titulo"], 22)
        p.texto(MARGEM + 18, y + 40, chave_t + ("  ·  seu tema" if chave_t == atual else ""), 14,
                t["nivel"], negrito=False)
        for i, cor in enumerate([t["fundo"], t["nivel"], t["pontos"], t["derivados"]["CRP"], t["derivados"]["MNT"]]):
            p.circulo(430 + i * 34, y + 32, 13, cor)
        y += 74
    p.tema = tema
    p.texto(MARGEM + 4, y + 8, "O tema é por usuário. Adm: !tema nome @usuario", 14, p.tema["suave"], negrito=False)
    return p.png(y + 46)


# ---- comandos: fichas

@bot.command(name="criar")
@commands.guild_only()
@ficha_cmd
async def criar(ctx, *, raw: str = ""):
    """!criar Nome [@dono]  (só adm define o dono)"""
    mencoes = ctx.message.mentions
    nome = PADRAO_MENCAO.sub("", raw).strip()
    validar_nome_ficha(nome)
    dono = ctx.author
    if mencoes:
        if len(mencoes) > 1:
            raise ValueError("Mencione só uma pessoa como dono.")
        if mencoes[0].id != ctx.author.id and not eh_admin(ctx):
            raise ValueError("Só um adm pode criar uma ficha para outra pessoa.")
        dono = mencoes[0]
    fichas = fichas_do_servidor(ctx)
    if chave(nome) in fichas:
        raise ValueError(f"Já existe uma ficha chamada **{fichas[chave(nome)]['nome']}**.")
    fichas[chave(nome)] = nova_ficha(nome, dono.id)
    renumerar_ordem(ctx, dono.id)
    salvar_fichas()
    await responder(ctx, f"📜 Ficha **{nome}** criada para <@{dono.id}>. "
                     f"Nível 1, com **{pontos_totais(1)}** pontos para distribuir (`!mudar`).")


@bot.command(name="transferir")
@commands.guild_only()
@ficha_cmd
async def transferir(ctx, *, raw: str = ""):
    """!transferir Nome @novodono  (só adm)"""
    if not eh_admin(ctx):
        raise ValueError("Só um adm pode transferir fichas.")
    if len(ctx.message.mentions) != 1:
        raise ValueError("Uso: `!transferir NomeDaFicha @novodono`")
    ficha = achar_ficha_exata(ctx, PADRAO_MENCAO.sub("", raw))
    novo = ctx.message.mentions[0]
    antigo_dono = ficha["dono"]
    ficha["dono"] = novo.id
    ficha.pop("ordem", None)                  # entra por último na ordem do novo dono
    renumerar_ordem(ctx, antigo_dono)
    renumerar_ordem(ctx, novo.id)
    salvar_fichas()
    await responder(ctx, f"🔁 Ficha **{ficha['nome']}** agora é de <@{novo.id}>.")


@bot.command(name="olhar")
@commands.guild_only()
@ficha_cmd
async def olhar(ctx, *, raw: str = ""):
    """!olhar [Ficha]  -> cartao com os principais: nivel, Corpo, Mente e atributos (DM)"""
    await enviar_cartao(ctx, raw, cartao_principal, "ficha.png")


@bot.command(name="vida")
@commands.guild_only()
@ficha_cmd
async def vida(ctx, *, raw: str = ""):
    """!vida [Ficha]  -> cartao com Corpo e Mente (DM)"""
    await enviar_cartao(ctx, raw, cartao_vida, "vida.png")


@bot.command(name="atributos")
@commands.guild_only()
@ficha_cmd
async def atributos_cmd(ctx, *, raw: str = ""):
    """!atributos [Ficha]  -> cartao com todos os atributos e os derivados (DM)"""
    await enviar_cartao(ctx, raw, cartao_atributos, "atributos.png")


@bot.command(name="fichas")
@commands.guild_only()
@ficha_cmd
async def fichas_cmd(ctx):
    """!fichas -> todas as fichas do servidor e seus donos"""
    fichas = sorted(fichas_do_servidor(ctx).values(), key=lambda f: f["nome"].lower())
    if not fichas:
        await responder(ctx, "_Ainda não existe nenhuma ficha. Use `!criar Nome`._")
        return
    linhas = [f"📚 **{len(fichas)} ficha(s)**"]
    for f in fichas:
        linhas.append(f"**{f['nome']}** — <@{f['dono']}> · nível {f['nivel']}")
    await responder(ctx, "\n".join(linhas))


@bot.command(name="rg")
@commands.guild_only()
async def rg(ctx, *, raw: str = ""):
    """!rg [Ficha]  -> cartão estilo RG no canal (usa o tema do DONO da ficha, não de quem digitou)"""
    try:
        if raw.strip():
            ficha = achar_fichas_por_nome(ctx, raw)
        else:
            ficha = ficha_principal(ctx)

        dono_id = int(ficha["dono"])                    # dono da FICHA (não ctx.author)
        dono = await nome_do_dono(ctx, dono_id)
        foto = None
        url = ficha.get("foto")
        if url:
            try:
                foto = await asyncio.to_thread(baixar_imagem, url)
            except ValueError:
                foto = None                              # link quebrado: RG sem foto

        tema = tema_do_usuario(dono_id)                  # tema do dono da ficha
        imagem = await asyncio.to_thread(cartao_rg, ficha, dono, foto, tema)
        await ctx.send(file=discord.File(imagem, filename="rg.png"), allowed_mentions=SEM_MENCOES)
    except ValueError as erro:
        await avisar(ctx, str(erro), tom="erro")


def ler_titulos_aspas(texto: str) -> list[str]:
    """extrai até 2 títulos de: "A" "B"  |  A | B  |  A B."""
    texto = texto.strip()
    if not texto:
        return []
    # aspas duplas ou simples
    citados = re.findall(r'"([^"]*)"|\'([^\']*)\'', texto)
    if citados:
        return [(a or b).strip() for a, b in citados][:2]
    if "|" in texto:
        return [p.strip() for p in texto.split("|", 1)]
    # sem aspas: primeira palavra + resto
    partes = texto.split(None, 1)
    return [p.strip() for p in partes]


@bot.command(name="titulo", aliases=["título", "titulos", "títulos"])
@commands.guild_only()
@ficha_cmd
async def titulo_cmd(ctx, *, raw: str = ""):
    """!titulo [Ficha] "Título Um" "Título Dois"
    também aceita: Título Um | Título Dois
    sem argumentos: limpa os títulos."""
    uso = (
        "Uso: `!titulo Nome \"Especialista de Arma\" \"Manipulador de maldições\"`\n"
        "Ou: `!titulo Nome Título Um | Título Dois`\n"
        "`!titulo Nome` remove os títulos."
    )
    ficha, resto = resolver_ficha(ctx, raw)
    resto = resto.strip()
    if not resto:
        ficha["titulos"] = ["", ""]
        salvar_fichas()
        await responder(ctx, f"🏷️ Títulos de **{ficha['nome']}** removidos.")
        return

    partes = ler_titulos_aspas(resto)
    t1 = (partes[0] if partes else "").strip()
    t2 = (partes[1] if len(partes) > 1 else "").strip()
    if not t1 and not t2:
        raise ValueError(uso)
    for i, t in enumerate((t1, t2), 1):
        if len(t) > 48:
            raise ValueError(f"O título {i} pode ter no máximo 48 caracteres.")
    ficha["titulos"] = [t1, t2]
    salvar_fichas()
    mostra = " · ".join(t for t in (t1, t2) if t) or "—"
    await responder(ctx, f"🏷️ Títulos de **{ficha['nome']}**: **{mostra}**\nVeja com `!rg {ficha['nome']}`.")


@bot.command(name="tema")
async def tema_cmd(ctx, *, raw: str = ""):
    """!tema [nome]              -> define o seu tema
    !tema [nome] @usuario       -> adm define o tema de outro usuário
    !tema                       -> lista os temas"""
    raw = raw.strip()
    mencoes = list(ctx.message.mentions)

    if not raw and not mencoes:
        atual = TEMAS_USUARIO.get(str(ctx.author.id), "padrao")
        imagem = await asyncio.to_thread(cartao_temas, atual, tema_do_usuario(ctx.author.id))
        await enviar_imagens(ctx, [imagem], "temas", "Temas: " + ", ".join(f"`{k}`" for k in TEMAS))
        return

    # remove menções do texto para sobrar só o nome do tema
    texto_tema = PADRAO_MENCAO.sub("", raw).strip()
    alvo = ctx.author
    if mencoes:
        if len(mencoes) > 1:
            await avisar(ctx, "Mencione só uma pessoa.")
            return
        if mencoes[0].id != ctx.author.id and not eh_admin(ctx):
            await avisar(ctx, "Só um adm pode mudar o tema de outra pessoa.")
            return
        alvo = mencoes[0]

    if not texto_tema:
        await avisar(ctx, "Diga o nome do tema. Use `!tema` para listar.")
        return

    chave = resolver_chave_tema(texto_tema)
    if chave is None:
        nomes = ", ".join(f"`{k}`" for k in TEMAS)
        await avisar(ctx, f"Tema desconhecido. Opções: {nomes}")
        return

    TEMAS_USUARIO[str(alvo.id)] = chave
    salvar_temas_usuario()
    if alvo.id == ctx.author.id:
        msg = (f"🎨 Tema **{TEMAS[chave]['titulo']}** (`{chave}`) ativado para você.\n"
               f"Vale em todos os cartões.")
    else:
        msg = (f"🎨 Tema **{TEMAS[chave]['titulo']}** (`{chave}`) definido para "
               f"**{alvo.display_name}**.")
    await avisar(ctx, msg)


@bot.command(name="foto")
@commands.guild_only()
@ficha_cmd
async def foto_cmd(ctx, *, raw: str = ""):
    """!foto [Ficha] url  -> define a foto da ficha (link); !foto [Ficha]  -> remove"""
    uso = "Uso: `!foto NomeDaFicha https://...` (ou `!foto NomeDaFicha` para remover a foto)"
    ficha, resto = resolver_ficha(ctx, raw)
    resto = resto.strip()

    if not resto:
        if not ficha.get("foto"):
            await responder(ctx, f"A ficha **{ficha['nome']}** já está sem foto.")
            return
        ficha["foto"] = None
        salvar_fichas()
        await responder(ctx, f"🖼️ Foto removida da ficha **{ficha['nome']}**.")
        return

    # se colaram a URL entre <> (Discord esconde preview), limpa
    url = resto.strip("<> \t")
    if not PADRAO_URL.match(url):
        raise ValueError(uso + "\nO link precisa começar com `http://` ou `https://`.")

    # valida baixando (falha cedo se o link for inválido)
    await asyncio.to_thread(baixar_imagem, url)
    ficha["foto"] = url
    salvar_fichas()
    await responder(ctx, f"🖼️ Foto definida na ficha **{ficha['nome']}**.\nUse `!rg {ficha['nome']}` para ver o cartão.")


@bot.command(name="mudar")
@commands.guild_only()
@ficha_cmd
async def mudar(ctx, *, raw: str = ""):
    """!mudar [Ficha] FOR, AGI 5, 3  -> define o valor  |  FOR, AGI +2, -1  -> soma ou tira pontos"""
    uso = ("Uso: `!mudar [Ficha] FOR, AGI 5, 3` (define o valor) ou `!mudar [Ficha] FOR, AGI +2, -1` "
           "(soma ou tira). Sem o nome da ficha, vale a sua ficha de ordem 1 (`!ordem`).")
    ficha, resto = resolver_ficha(ctx, raw)
    admin = eh_admin(ctx)

    antigos = ficha["atributos"]
    novos = dict(antigos)
    nivel = ficha["nivel"]
    for sigla, valor, relativo in ler_pares(resto, uso, permitir_nivel=True):
        if sigla == "NIVEL":
            if not admin:
                raise ValueError("Só um adm pode mudar o nível (o mestre decide o XP).")
            nivel = nivel + valor if relativo else valor
            if not 1 <= nivel <= NIVEL_MAX:
                raise ValueError(f"O nível vai de 1 a {NIVEL_MAX}.")
        else:
            novos[sigla] = novos[sigla] + valor if relativo else valor

    for sigla in ATRIBUTOS:
        if novos[sigla] < antigos[sigla] and nivel > 1 and not admin:
            raise ValueError(
                "Depois do nível 1 os pontos já investidos não podem ser retirados. "
                "Só no nível 1 dá para tirar de um atributo e pôr em outro (ou peça a um adm)."
            )
        if not ATRIBUTO_MIN <= novos[sigla] <= ATRIBUTO_MAX:
            raise ValueError(
                f"**{sigla}** ficaria {novos[sigla]}, mas o limite é de {ATRIBUTO_MIN} a {ATRIBUTO_MAX} "
                "(sem contar bônus)."
            )

    extra = pontos_gastos(novos) - pontos_gastos(antigos)
    livres_antes = pontos_totais(nivel) - pontos_gastos(antigos)
    if extra > 0 and extra > livres_antes:
        raise ValueError(
            f"Pontos insuficientes: **{ficha['nome']}** tem **{max(livres_antes, 0)}** livre(s) no nível {nivel} "
            f"e essa mudança gasta **{extra}**."
        )

    partes = []
    if nivel != ficha["nivel"]:
        partes.append(f"nível {ficha['nivel']}→{nivel}")
    partes += [f"{s} {antigos[s]}→{novos[s]}" for s in ATRIBUTOS if novos[s] != antigos[s]]
    if not partes:
        await responder(ctx, f"Nada mudou na ficha **{ficha['nome']}**.")
        return

    ficha["nivel"] = nivel
    ficha["atributos"] = novos
    salvar_fichas()
    total = pontos_totais(nivel)
    await responder(ctx, f"✅ **{ficha['nome']}**: {', '.join(partes)}.\n"
                     f"Nível {nivel} · pontos livres: {total - pontos_gastos(novos)}/{total}")


async def definir_bonus(ctx, raw: str, campo: str, comando: str, rotulo: str, nota: str, permitir_vitais: bool = False):
    """base de !bônus e !bônusracial: sem sinal define o valor, com sinal soma ou tira.
    Com permitir_vitais=True (!bonusracial) também aceita CRP e MNT como bônus racial flat."""
    uso = (f"Uso: `!{comando} [Ficha] FOR, RES 2, 1` (define o bônus; `0` remove) ou "
           f"`!{comando} [Ficha] FOR, RES +1, -2` (soma ou tira). "
           f"{'Também aceita CRP e MNT (bônus flat de Corpo/Mente). ' if permitir_vitais else ''}"
           "Sem o nome da ficha, vale a sua ficha de ordem 1 (`!ordem`).")
    ficha, resto = resolver_ficha(ctx, raw)
    # atributos base + (opcionalmente) vitais no mesmo dict de bônus racial
    chaves = list(ATRIBUTOS) + (list(VITAIS) if permitir_vitais else [])
    atuais = {a: int(ficha.get(campo, {}).get(a, 0)) for a in chaves}
    novos = dict(atuais)
    for sigla, valor, relativo in ler_pares(resto, uso, permitir_vitais=permitir_vitais):
        if sigla not in novos:
            novos[sigla] = 0
            atuais[sigla] = 0
        novos[sigla] = novos[sigla] + valor if relativo else valor
        if abs(novos[sigla]) > BONUS_MAX:
            raise ValueError(f"O bônus vai de -{BONUS_MAX} a {BONUS_MAX}.")
    partes = [f"{s} {atuais.get(s, 0):+d}→{novos[s]:+d}" for s in chaves if novos.get(s, 0) != atuais.get(s, 0)]
    for s in novos:
        if s not in chaves and novos[s] != atuais.get(s, 0):
            partes.append(f"{s} {atuais.get(s, 0):+d}→{novos[s]:+d}")
    if not partes:
        await responder(ctx, f"Nada mudou em {rotulo.lower()} de **{ficha['nome']}**.")
        return
    # atributos base sempre gravados; vitais só se != 0
    gravar = {a: novos.get(a, 0) for a in ATRIBUTOS}
    if permitir_vitais:
        for v in VITAIS:
            if novos.get(v, 0):
                gravar[v] = novos[v]
    ficha[campo] = gravar
    salvar_fichas()
    await responder(ctx, f"✅ {rotulo} de **{ficha['nome']}**: {', '.join(partes)}.\n{nota}")


@bot.command(name="bônusracial", aliases=["bonusracial"])
@commands.guild_only()
@ficha_cmd
async def bonusracial_cmd(ctx, *, raw: str = ""):
    """!bônusracial [Ficha] FOR, RES 2, 1  -> bônus de raça (afeta Corpo e Mente); com sinal soma ou tira
    Também aceita CRP e MNT: bônus flat somado depois da fórmula de Corpo/Mente."""
    await definir_bonus(ctx, raw, "bonus", "bônusracial", "Bônus racial",
                        "Afeta os atributos, o Corpo, a Mente e os demais derivados. "
                        "CRP/MNT são bônus flat (depois da fórmula).",
                        permitir_vitais=True)


@bot.command(name="bônus", aliases=["bonus"])
@commands.guild_only()
@ficha_cmd
async def bonus_cmd(ctx, *, raw: str = ""):
    """!bônus [Ficha] FOR, RES 2, 1  -> bônus de armas/equipamento (não afeta Corpo e Mente); com sinal soma ou tira"""
    await definir_bonus(ctx, raw, "bonus_extra", "bônus", "Bônus",
                        "Afeta os atributos e os derivados, mas não o Corpo nem a Mente.")


@bot.command(name="renomearficha", aliases=["renomear_ficha"])
@commands.guild_only()
@ficha_cmd
async def renomearficha(ctx, *, raw: str = ""):
    """!renomearficha Ficha NovoNome  (o !renomear e so dos players do campo)"""
    uso = "Uso: `!renomearficha NomeDaFicha NovoNome`"
    if not raw.strip():
        raise ValueError(uso)
    ficha, resto = resolver_ficha(ctx, raw, implicita=False)
    novo = resto.strip()
    if not novo:
        raise ValueError(uso)
    validar_nome_ficha(novo)
    fichas = fichas_do_servidor(ctx)
    if chave(novo) != chave(ficha["nome"]) and chave(novo) in fichas:
        raise ValueError(f"Já existe uma ficha chamada **{fichas[chave(novo)]['nome']}**.")
    velho = ficha["nome"]
    renumerar_ordem(ctx, ficha["dono"])       # congela a ordem (renomear muda a posição no dicionário)
    del fichas[chave(velho)]
    ficha["nome"] = novo
    fichas[chave(novo)] = ficha
    salvar_fichas()
    await responder(ctx, f"✏️ Ficha **{velho}** agora se chama **{novo}**.")


# ---- comandos: apagar ficha, ordem e dinheiro

@bot.command(name="apagarficha", aliases=["apagar_ficha"])
@commands.guild_only()
@ficha_cmd
async def apagarficha(ctx, *, raw: str = ""):
    """!apagarficha Nome  -> apaga a ficha (pede confirmação)"""
    if not raw.strip():
        raise ValueError("Uso: `!apagarficha NomeDaFicha`")
    ficha = achar_fichas_por_nome(ctx, raw)
    exigir_acesso(ctx, ficha)
    nome = ficha["nome"]
    await avisar(ctx, f"⚠️ Apagar a ficha **{nome}** (atributos, notas e saldo)? Não dá para desfazer.\n"
                   "Responda `sim` em 30 segundos para confirmar.")

    def confere(m):
        return m.author.id == ctx.author.id and m.channel.id == ctx.channel.id

    try:
        resposta = await bot.wait_for("message", check=confere, timeout=30)
    except asyncio.TimeoutError:
        await avisar(ctx, "Tempo esgotado. A ficha não foi apagada.")
        return
    if sem_acento(resposta.content.strip().lower()) not in ("sim", "s"):
        await avisar(ctx, "Certo, a ficha **" + nome + "** não foi apagada.")
        return

    fichas = fichas_do_servidor(ctx)
    if fichas.get(chave(nome)) is not ficha:
        raise ValueError("A ficha mudou enquanto eu esperava. Use `!apagarficha` de novo.")
    del fichas[chave(nome)]
    renumerar_ordem(ctx, ficha["dono"])
    salvar_fichas()
    await responder(ctx, f"🗑️ Ficha **{nome}** apagada.")


@bot.command(name="ordem")
@commands.guild_only()
@ficha_cmd
async def ordem_cmd(ctx, *, raw: str = ""):
    """!ordem  -> mostra a ordem das suas fichas  |  !ordem 1 2  -> troca a ficha 1 com a 2"""
    uso = "Uso: `!ordem` (mostra) ou `!ordem 1 2` (troca a ficha 1 de lugar com a 2)."
    minhas = fichas_do_dono(ctx)
    if not minhas:
        raise ValueError("Você não tem fichas. Use `!criar Nome`.")

    aviso = ""
    numeros = raw.replace(",", " ").split()
    if numeros:
        if len(numeros) != 2 or not all(n.isdigit() for n in numeros):
            raise ValueError(uso)
        a, b = int(numeros[0]), int(numeros[1])
        if not (1 <= a <= len(minhas) and 1 <= b <= len(minhas)):
            raise ValueError(f"Você tem {len(minhas)} ficha(s); use números de 1 a {len(minhas)}.")
        if a == b:
            raise ValueError("Escolha duas posições diferentes.")
        minhas[a - 1], minhas[b - 1] = minhas[b - 1], minhas[a - 1]
        aviso = f"🔀 **{minhas[b - 1]['nome']}** e **{minhas[a - 1]['nome']}** trocaram de lugar.\n"
    for i, f in enumerate(minhas, 1):
        f["ordem"] = i
    if numeros:
        salvar_fichas()

    linhas = [f"{i}. **{f['nome']}** — nível {f['nivel']}" for i, f in enumerate(minhas, 1)]
    await responder(ctx, aviso + "📑 **Suas fichas** (a de ordem 1 vale quando você não diz o nome):\n"
                    + "\n".join(linhas))


@bot.command(name="saldo")
@commands.guild_only()
@ficha_cmd
async def saldo_cmd(ctx, *, raw: str = ""):
    """!saldo [Ficha]  -> vê o dinheiro da ficha (DM)"""
    ficha = ficha_alvo(ctx, raw)
    await enviar_dinheiro(ctx, ficha, ficha["nome"], "Saldo", saldo_de(ficha), [], dm=True)


@bot.command(name="pix")
@commands.guild_only()
@ficha_cmd
async def pix_cmd(ctx, *, raw: str = ""):
    """!pix [Ficha] quantidade FichaDestino  -> manda dinheiro (sem a ficha de origem, sai da sua de ordem 1)"""
    uso = ("Uso: `!pix [FichaOrigem] quantidade FichaDestino`, ex.: `!pix 100 Rukia` "
           "(sem a ficha de origem, o dinheiro sai da sua ficha de ordem 1).")
    if not raw.strip():
        raise ValueError(uso)
    origem, resto = resolver_ficha(ctx, raw)
    partes = resto.split(maxsplit=1)
    if len(partes) != 2:
        raise ValueError(uso)
    quantidade = ler_quantidade(partes[0], uso)
    destino = achar_fichas_por_nome(ctx, partes[1])
    if destino is origem:
        raise ValueError("A ficha de origem e a de destino são a mesma.")
    if saldo_de(origem) < quantidade:
        raise ValueError(f"Saldo insuficiente: **{origem['nome']}** tem **{formatar_dinheiro(saldo_de(origem))}** "
                         f"e você quer enviar **{formatar_dinheiro(quantidade)}**.")
    if saldo_de(destino) + quantidade > SALDO_MAX:
        raise ValueError(f"O saldo de **{destino['nome']}** passaria do limite de {formatar_dinheiro(SALDO_MAX)}.")
    origem["saldo"] = saldo_de(origem) - quantidade
    destino["saldo"] = saldo_de(destino) + quantidade
    salvar_fichas()
    await enviar_dinheiro(ctx, origem, "Pix enviado", "Valor", quantidade,
                          [f"De: {origem['nome']}", f"Para: {destino['nome']}  (<@{destino['dono']}>)"])


@bot.command(name="depositar")
@commands.guild_only()
@ficha_cmd
async def depositar(ctx, *, raw: str = ""):
    """!depositar quantidade FichaDestino  -> só adm: coloca dinheiro na ficha"""
    uso = "Uso: `!depositar quantidade FichaDestino`, ex.: `!depositar 500 Rukia`"
    if not eh_admin(ctx):
        raise ValueError("Só um adm pode depositar dinheiro.")
    partes = raw.strip().split(maxsplit=1)
    if len(partes) != 2:
        raise ValueError(uso)
    quantidade = ler_quantidade(partes[0], uso)
    destino = achar_fichas_por_nome(ctx, partes[1])
    if saldo_de(destino) + quantidade > SALDO_MAX:
        raise ValueError(f"O saldo de **{destino['nome']}** passaria do limite de {formatar_dinheiro(SALDO_MAX)}.")
    destino["saldo"] = saldo_de(destino) + quantidade
    salvar_fichas()
    await enviar_dinheiro(ctx, destino, "Depósito", "Valor", quantidade,
                          [f"Para: {destino['nome']}  (<@{destino['dono']}>)",
                           f"Novo saldo: {formatar_dinheiro(saldo_de(destino))}"])


# ---- comandos: dano e cura

async def mudar_vital(ctx, raw: str, comando: str):
    """base de !dano e !curar: '[Ficha] quantidade crp|mnt' (a ordem dos dois ultimos tanto faz)."""
    uso = (f"Uso: `!{comando} [Ficha] quantidade crp|mnt`, ex.: `!{comando} Rukia 10 crp`. "
           "Sem o nome da ficha, vale a sua ficha de ordem 1 (`!ordem`).")
    if not raw.strip():
        raise ValueError(uso)
    ficha, resto = resolver_ficha(ctx, raw)
    partes = resto.split()
    if len(partes) != 2:
        raise ValueError(uso)
    if sem_acento(partes[0]).lower() in ALIAS_VITAIS:
        partes.reverse()
    sigla = ALIAS_VITAIS.get(sem_acento(partes[1]).lower())
    if sigla is None:
        raise ValueError(uso)
    quantidade = ler_quantidade(partes[0], uso)

    derivado = next(d for d in calcular_derivados(ficha) if d["sigla"] == sigla)
    maximo = max(0, derivado["valor"])
    antes = vital_atual(ficha, sigla, maximo)
    depois = antes - quantidade if comando == "dano" else antes + quantidade
    depois = max(0, min(depois, maximo))
    ficha.setdefault("dano", {})[sigla] = maximo - depois
    salvar_fichas()

    imagem = await asyncio.to_thread(
        cartao_dano, ficha, await nome_do_dono(ctx, ficha["dono"]), tema_do_usuario(ficha["dono"]),
        sigla, derivado["nome"], antes, depois, maximo, comando)
    await enviar_imagens(ctx, [imagem], comando,
                         f"**{ficha['nome']}** {derivado['nome']}: {antes} → **{depois}**/{maximo}")


@bot.command(name="dano")
@commands.guild_only()
@ficha_cmd
async def dano_cmd(ctx, *, raw: str = ""):
    """!dano [Ficha] quantidade crp|mnt  -> tira Corpo ou Mente (mínimo 0)"""
    await mudar_vital(ctx, raw, "dano")


@bot.command(name="curar", aliases=["cura"])
@commands.guild_only()
@ficha_cmd
async def curar_cmd(ctx, *, raw: str = ""):
    """!curar [Ficha] quantidade crp|mnt  -> recupera Corpo ou Mente (até o máximo)"""
    await mudar_vital(ctx, raw, "curar")


# ---- comandos: notas (cada nota pertence a uma ficha)

@bot.command(name="anotar")
@commands.guild_only()
@ficha_cmd
async def anotar(ctx, *, raw: str = ""):
    """!anotar [Ficha] nota texto  -> cria uma nota"""
    uso = "Uso: `!anotar Ficha nomedanota texto da nota` (o nome da nota é uma palavra só)"
    ficha, resto = resolver_ficha(ctx, raw)
    m = re.match(r"(\S+)\s+(.+)", resto, re.DOTALL)
    if not m:
        raise ValueError(uso)
    nome, valor = m.group(1), m.group(2).strip()
    if len(nome) > MAX_NOTA_NOME:
        raise ValueError(f"O nome da nota pode ter no máximo {MAX_NOTA_NOME} caracteres.")
    if len(valor) > MAX_NOTA_TEXTO:
        raise ValueError(f"A nota pode ter no máximo {MAX_NOTA_TEXTO} caracteres (a sua tem {len(valor)}).")
    if nome.lower() in ficha["notas"]:
        raise ValueError(f"A ficha **{ficha['nome']}** já tem a nota `{nome}`. Use `!reescrever` para trocar o texto.")
    if len(ficha["notas"]) >= MAX_NOTAS:
        raise ValueError(f"Cada ficha aceita no máximo {MAX_NOTAS} notas.")
    ficha["notas"][nome.lower()] = {"nome": nome, "valor": valor}
    salvar_fichas()
    await responder(ctx, f"📝 Nota `{nome}` criada na ficha **{ficha['nome']}**.")


@bot.command(name="reescrever")
@commands.guild_only()
@ficha_cmd
async def reescrever(ctx, *, raw: str = ""):
    """!reescrever [Ficha] nota novotexto"""
    ficha, k, valor = resolver_nota(ctx, raw)
    valor = valor.strip()
    if not valor:
        raise ValueError("Uso: `!reescrever Ficha nomedanota novo texto`")
    if len(valor) > MAX_NOTA_TEXTO:
        raise ValueError(f"A nota pode ter no máximo {MAX_NOTA_TEXTO} caracteres (a sua tem {len(valor)}).")
    ficha["notas"][k]["valor"] = valor
    salvar_fichas()
    await responder(ctx, f"✏️ Nota `{ficha['notas'][k]['nome']}` reescrita na ficha **{ficha['nome']}**.")


@bot.command(name="rasgar")
@commands.guild_only()
@ficha_cmd
async def rasgar(ctx, *, raw: str = ""):
    """!rasgar [Ficha] nota  -> apaga a nota"""
    ficha, k, _ = resolver_nota(ctx, raw)
    nome = ficha["notas"].pop(k)["nome"]
    salvar_fichas()
    await responder(ctx, f"🗑️ Nota `{nome}` rasgada da ficha **{ficha['nome']}**.")


@bot.command(name="renomearnota", aliases=["renomear_nota"])
@commands.guild_only()
@ficha_cmd
async def renomearnota(ctx, *, raw: str = ""):
    """!renomearnota [Ficha] nota novonome"""
    ficha, k, sobra = resolver_nota(ctx, raw)
    partes = sobra.split()
    if len(partes) != 1:
        raise ValueError("Uso: `!renomearnota Ficha nomedanota novonome` (o nome da nota é uma palavra só)")
    novo = partes[0]
    if len(novo) > MAX_NOTA_NOME:
        raise ValueError(f"O nome da nota pode ter no máximo {MAX_NOTA_NOME} caracteres.")
    if novo.lower() != k and novo.lower() in ficha["notas"]:
        raise ValueError(f"A ficha **{ficha['nome']}** já tem uma nota `{novo}`.")
    nota = ficha["notas"].pop(k)
    velho, nota["nome"] = nota["nome"], novo
    ficha["notas"][novo.lower()] = nota
    salvar_fichas()
    await responder(ctx, f"✏️ Nota `{velho}` agora se chama `{novo}`.")


@bot.command(name="ler")
@commands.guild_only()
@ficha_cmd
async def ler(ctx, *, raw: str = ""):
    """!ler [Ficha] nota  -> manda a nota na DM"""
    ficha, k, _ = resolver_nota(ctx, raw)
    nota = ficha["notas"][k]
    try:
        await avisar(ctx, nota["valor"], tom="info", titulo=f"{nota['nome']} · {ficha['nome']}",
                     destino=ctx.author, markdown=False)
        links = re.findall(r"https?://\S+", nota["valor"])
        if links:
            await ctx.author.send("\n".join(links)[:LIMITE_BLOCO])
    except discord.Forbidden:
        await avisar(ctx, "⚠️ Não consegui te mandar DM. Ative as mensagens diretas e tente de novo.", tom="erro")
        return
    await avisar_canal(ctx)


@bot.command(name="notas")
@commands.guild_only()
@ficha_cmd
async def notas_cmd(ctx, *, raw: str = ""):
    """!notas [Ficha]  -> manda na DM as notas da ficha (sem nome: de todas as suas)"""
    if raw.strip():
        ficha = achar_ficha_exata(ctx, raw)
        exigir_acesso(ctx, ficha)
        fichas = [ficha]
    else:
        fichas = [f for f in fichas_do_servidor(ctx).values() if f["dono"] == ctx.author.id]
        if not fichas:
            raise ValueError("Você não tem fichas. Use `!criar Nome`.")
    linhas = []
    for f in sorted(fichas, key=lambda f: f["nome"].lower()):
        linhas.append(f"📓 **{f['nome']}** — {len(f['notas'])} nota(s)")
        for nota in f["notas"].values():
            primeira = nota["valor"].split("\n", 1)[0]
            previa = primeira if len(primeira) <= 60 else primeira[:57] + "..."
            linhas.append(f"• `{nota['nome']}` — {previa}")
    await responder(ctx, "\n".join(linhas), dm=True)


@bot.command(name="caderno")
@commands.guild_only()
@ficha_cmd
async def caderno(ctx, *, raw: str = ""):
    """!caderno [@dono]  -> só os nomes das notas de todas as fichas dessa pessoa (DM)"""
    if len(ctx.message.mentions) > 1:
        raise ValueError("Mencione só uma pessoa.")
    alvo = ctx.message.mentions[0] if ctx.message.mentions else ctx.author
    fichas = sorted((f for f in fichas_do_servidor(ctx).values() if f["dono"] == alvo.id),
                    key=lambda f: f["nome"].lower())
    if not fichas:
        raise ValueError(f"<@{alvo.id}> não tem fichas.")
    linhas = [f"📓 Caderno de <@{alvo.id}>"]
    for f in fichas:
        nomes = ", ".join(f"`{n['nome']}`" for n in f["notas"].values()) or "_sem notas_"
        linhas.append(f"**{f['nome']}**: {nomes}")
    await responder(ctx, "\n".join(linhas), dm=True)


@bot.event
async def on_command_error(ctx, erro):
    if isinstance(erro, commands.CommandNotFound):
        return
    if isinstance(erro, commands.NoPrivateMessage):
        await avisar(ctx, "Esse comando só funciona em um servidor, não na DM.")
        return
    traceback.print_exception(type(erro), erro, erro.__traceback__)


# ---------------------------------------------------------------- ajuda

AJUDA = {
    "dado": (
        "🎲 Dados",
        "`!d 20` — gira um d20 (também aceita `!dado`)\n"
        "`!d 20 +5` — gira e soma 5\n"
        "`!d 20 -2` — gira e subtrai 2\n"
        "`!d 20 *2` — gira e multiplica por 2\n"
        "`!d 6 /2` — gira e divide por 2\n"
        "Funciona com qualquer dado: `!d 4`, `!d 100`…",
    ),
    "campo": (
        "🗺️ Mapa",
        "`!mapa` — mostra o mapa do canal (cria um 10x10 se não existir; também aceita `!campo`)\n"
        "`!mapa 15` — cria um mapa novo 15x15\n"
        "`!mapa 20 12` — cria um mapa com 20 colunas e 12 linhas\n"
        "`!x` — manda o mapa de novo (se ele ficou para trás no chat)\n"
        "Colunas são letras (A–Z) e linhas são números (1–50). `E7` = coluna E, linha 7.\n"
        "`!salvar nome` — guarda o mapa (tamanho e marcações, sem players)\n"
        "`!carregar nome` — troca o mapa do canal pelo salvo\n"
        "`!desligar` — desfaz o mapa atual do canal\n"
        "`!desfazer nome` — apaga um mapa salvo · `!mapas` lista os salvos\n"
        "⚠️ Criar ou carregar um mapa apaga os players e as marcações atuais.",
    ),
    "players": (
        "🧍 Players",
        "`!adicionar E7` — entra como Player 1, Player 2…\n"
        "`!adicionar E7 Player A` — com nome; na malha aparece **A**\n"
        "`!adicionar E7 Goblin` — nome livre (na malha aparece **Gob**)\n"
        "`!adicionar E7 Dragão 3x3` — com tamanho (largura x altura, em casas)\n"
        "`!adicionar E7 Ogro 1x2` — retangular: 1 coluna de largura e 2 linhas de altura\n"
        "`!adicionar E7 3x2` — tamanho sem nome\n"
        "`!mover Player A E7` — move (também aceita `A E7`, `P1 E7` ou `1 E7`)\n"
        "`!tamanho Player A 2` — muda o tamanho depois (2 = 2x2; também aceita 1x2, 3x1…)\n"
        "`!renomear P1 Player A` — renomeia um player do mapa (também aceita `P1 > Player A`)\n"
        "`!remover Player A` — tira o player do mapa\n"
        "Tamanhos vão de 1 a 6 em cada lado.",
    ),
    "marcar": (
        "🎨 Marcações",
        "`!marcar vermelho E1 E2 E3` — pinta casas (cores em português, inglês ou `#ff8800`)\n"
        "`!marcar azul A1:C3` — pinta um retângulo inteiro\n"
        "`!desmarcar E1 E2` — apaga marcas dessas casas (também aceita `A1:C3`)\n"
        "`!desmarcar vermelho` — apaga todas as marcas vermelhas\n"
        "`!desmarcar` — apaga todas as marcas",
    ),
    "fichas": (
        "📇 Fichas",
        "As fichas só guardam dados (não têm ligação com o `!d`). Nomes aceitam parcial e sem acento. "
        "**Sem o nome da ficha, vale a sua ficha de ordem 1** (mesmo que você tenha várias).\n"
        "`!criar Nome` — cria uma ficha sua (adm: `!criar Nome @dono`)\n"
        "`!apagarficha Nome` — apaga a ficha (pede confirmação com `sim`)\n"
        "`!transferir Nome @novodono` — troca o dono (só adm)\n"
        "`!ordem` — mostra a ordem das suas fichas · `!ordem 1 2` troca a 1 de lugar com a 2\n"
        "`!fichas` — lista todas as fichas e donos\n"
        "`!renomearficha Nome NovoNome` — renomeia a ficha\n"
        "`!mudar [Nome] FOR, AGI 5, 3` — define o valor dos atributos (3 pontos por nível; -5 a 20)\n"
        "`!mudar [Nome] FOR, AGI +2, -1` — soma ou tira (com sinal = relativo; sem sinal = valor fixo)\n"
        "`!bônusracial [Nome] FOR, RES 2, 1` — bônus de **raça** (afeta Corpo e Mente; não gasta pontos)\n"
        "`!bônusracial [Nome] MNT 5` — bônus flat de Mente (também aceita CRP; depois da fórmula)\n"
        "`!bônus [Nome] FOR, RES 2, 1` — bônus de **armas/equipamento** (não afeta Corpo e Mente)\n"
        "Nos dois, número com sinal soma ou tira (`+1, -2`) e sem sinal define o valor.\n"
        "`!dano [Nome] 10 crp` — tira Corpo (ou `mnt` para Mente); não passa de 0\n"
        "`!curar [Nome] 10 mnt` — recupera Mente (ou `crp`); não passa do máximo\n"
        "`!olhar [Nome]` — cartão principal, com o saldo (DM) · `!vida` Corpo e Mente (DM) · "
        "`!atributos` atributos e derivados (DM)",
    ),
    "rg": (
        "🪪 RG, foto e tema",
        "`!rg [Nome]` — cartão estilo RG no canal, com o tema do dono da ficha\n"
        "`!titulo [Nome] A | B` — define os dois títulos do RG (sem texto: limpa)\n"
        "`!foto [Nome] url` — define a foto da ficha (sem url: remove)\n"
        "`!tema` — lista os temas · `!tema nome` muda o seu · `!tema nome @usuario` (adm)",
    ),
    "dinheiro": (
        "💰 Dinheiro",
        "Cada ficha tem um saldo, que também aparece no `!olhar`.\n"
        "`!saldo [Nome]` — vê o saldo da ficha (DM)\n"
        "`!pix [Nome] quantidade Destino` — manda dinheiro da sua ficha para outra "
        "(sem o nome de origem, sai da sua ficha de ordem 1). Ex.: `!pix 100 Rukia`\n"
        "`!depositar quantidade Destino` — só adm: coloca dinheiro na ficha. Ex.: `!depositar 500 Rukia`",
    ),
    "notas": (
        "📝 Notas",
        "`!anotar [Nome] nota texto` — cria uma nota na ficha\n"
        "`!reescrever [Nome] nota texto` — troca o texto da nota\n"
        "`!rasgar [Nome] nota` — apaga a nota\n"
        "`!renomearnota [Nome] nota novo` — renomeia a nota\n"
        "`!notas [Nome]` — notas da ficha (sem nome: de todas as suas)\n"
        "`!caderno @dono` — só os nomes das notas de alguém (sem menção: as suas)\n"
        "`!ler [Nome] nota` — manda a nota\n"
        "O nome da ficha é opcional (vale a ficha de ordem 1; ou a nota é só sua).",
    ),
}

AJUDA_ALIAS = {
    "dados": "dado", "d": "dado",
    "campos": "campo", "mapa": "campo", "mapas": "campo",
    "player": "players", "jogadores": "players", "jogador": "players",
    "marca": "marcar", "marcacao": "marcar", "marcacoes": "marcar", "desmarcar": "marcar",
    "ficha": "fichas", "dano": "fichas", "curar": "fichas", "ordem": "fichas", "mudar": "fichas", "bonus": "fichas", "bonusracial": "fichas", "racial": "fichas",
    "foto": "rg", "titulo": "rg", "titulos": "rg", "tema": "rg", "temas": "rg",
    "saldo": "dinheiro", "pix": "dinheiro", "depositar": "dinheiro", "banco": "dinheiro", "grana": "dinheiro",
    "nota": "notas", "caderno": "notas",
}


@bot.command(name="ajuda", aliases=["help", "comandos"])
async def ajuda(ctx, *, parte: str = ""):
    """!ajuda [parte]  -> lista os comandos (dado, campo, players, marcar, fichas, rg, dinheiro, notas)"""
    chave = sem_acento(parte.strip().lower())
    if chave:
        chave = AJUDA_ALIAS.get(chave, chave)
        if chave not in AJUDA:
            opcoes = ", ".join(f"`{k}`" for k in AJUDA)
            await avisar(ctx, f"Não conheço essa parte. Use `!ajuda` ou `!ajuda` + {opcoes}.")
            return
        partes = [chave]
    else:
        partes = list(AJUDA)
    tema = tema_do_usuario(ctx.author.id)

    def desenhar_ajuda():
        return [img for k in partes for img in cartoes_texto(AJUDA[k][0], AJUDA[k][1], tema, largura=760)]

    imagens = await asyncio.to_thread(desenhar_ajuda)
    await enviar_imagens(ctx, imagens, "ajuda", "Preciso da permissão **Anexar arquivos** para mostrar a ajuda.")


# ---------------------------------------------------------------- iniciar

def ler_token() -> str:
    token = os.environ.get("DISCORD_TOKEN", "").strip()
    if not token:
        arquivo = os.path.join(PASTA, "token.txt")
        if os.path.exists(arquivo):
            with open(arquivo, encoding="utf-8") as arq:
                token = arq.read().strip()
    return token


if __name__ == "__main__":
    token = ler_token()
    if not token:
        raise SystemExit(
            "Sem token. Defina DISCORD_TOKEN ou crie um token.txt ao lado do bot.py."
        )
    bot.run(token)
