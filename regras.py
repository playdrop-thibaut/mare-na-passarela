"""Movimento e marés, sem dependência da janela do jogo."""
from dataclasses import dataclass

MAPA = (
    "#########",
    "#B..=..F#",
    "#.###.#.#",
    "#C...~..#",
    "#########",
)
LIMITE = 11


@dataclass(frozen=True)
class Estado:
    linha: int = 1
    coluna: int = 1
    turno: int = 0
    carga: bool = False

    @property
    def terminou(self):
        return self.venceu or self.turno == LIMITE

    @property
    def venceu(self):
        return self.carga and MAPA[self.linha][self.coluna] == "F"


def mare_alta(turno):
    return turno % 2 == 1


def avancar(estado, deslocamento):
    """A maré do novo turno vale para a entrada na passarela."""
    if estado.terminou:
        return estado, "Aperte R para recomeçar."

    linha = estado.linha + deslocamento[0]
    coluna = estado.coluna + deslocamento[1]
    piso = MAPA[linha][coluna]
    espera = deslocamento == (0, 0)
    turno = estado.turno + 1
    alta = mare_alta(turno)

    if piso == "#":
        return estado, "O quebra-mar fecha esse caminho."
    if piso == "F" and not estado.carga:
        return estado, "Pegue a carga no cais antes de ir ao farol."
    if not espera and ((piso == "~" and not alta) or (piso == "=" and alta)):
        return estado, "Passarela fechada nesse turno. Tente esperar."

    novo = Estado(linha, coluna, turno, estado.carga or piso == "C")
    if novo.venceu:
        return novo, "Carga entregue! Aperte R para tentar outra rota."
    if novo.terminou:
        return novo, "Os 11 turnos acabaram. Aperte R para tentar de novo."
    if piso == "C" and not estado.carga:
        return novo, "Carga a bordo. Agora siga até o farol."
    if espera:
        return novo, "Você esperou um turno e a maré virou."
    return novo, "A maré alterna a cada turno válido."
