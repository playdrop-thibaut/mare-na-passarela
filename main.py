"""Maré na Passarela, um jogo da Equipe PlayDrop feito com Power PPlay."""
import pygame
from PPlay.window import Window
from regras import Estado, LIMITE, MAPA, avancar, mare_alta

LARGURA, ALTURA = 960, 600
X, Y, TAMANHO = 48, 184, 56
MAR = (13, 38, 51)
FUNDO = (19, 53, 67)
BORDA = (64, 111, 123)
CLARO = (242, 250, 239)
SUAVE = (179, 218, 216)
ALTA = (92, 223, 224)
BAIXA = (251, 200, 116)
BARCO = (249, 147, 109)
INICIO = "Busque a carga no cais e entregue ao farol."

TECLAS = {
    pygame.K_UP: (-1, 0), pygame.K_w: (-1, 0),
    pygame.K_DOWN: (1, 0), pygame.K_s: (1, 0),
    pygame.K_LEFT: (0, -1), pygame.K_a: (0, -1),
    pygame.K_RIGHT: (0, 1), pygame.K_d: (0, 1),
    pygame.K_SPACE: (0, 0),
}


def texto(janela, valor, x, y, tamanho=22, cor=CLARO):
    janela.draw_text(valor, x, y, tamanho, cor)


def desenhar_piso(janela, linha, coluna, piso, estado):
    tela = janela.screen
    x, y = X + coluna * TAMANHO, Y + linha * TAMANHO
    caixa = pygame.Rect(x + 3, y + 3, TAMANHO - 6, TAMANHO - 6)
    pygame.draw.rect(tela, FUNDO, caixa, border_radius=8)
    pygame.draw.rect(tela, BORDA, caixa, width=1, border_radius=8)
    centro = caixa.center

    if piso == "#":
        pygame.draw.rect(tela, (41, 65, 73), caixa, border_radius=8)
        for deslocar in (13, 25, 37):
            pygame.draw.line(tela, (75, 99, 104), (x + 10, y + deslocar), (x + 45, y + deslocar + 4), 2)
    elif piso in "=~":
        cor = ALTA if piso == "~" else BAIXA
        aberta = mare_alta(estado.turno + 1) == (piso == "~")
        pygame.draw.rect(tela, cor, caixa, width=3, border_radius=8)
        texto(janela, "A" if piso == "~" else "B", x + 21, y + 10, 18, cor)
        if aberta:
            pygame.draw.circle(tela, cor, (centro[0], y + 39), 5)
        else:
            pygame.draw.line(tela, cor, (x + 20, y + 34), (x + 35, y + 43), 2)
            pygame.draw.line(tela, cor, (x + 35, y + 34), (x + 20, y + 43), 2)
    elif piso == "C" and not estado.carga:
        pygame.draw.rect(tela, BAIXA, pygame.Rect(x + 17, y + 17, 23, 23), border_radius=3)
        pygame.draw.line(tela, MAR, (x + 18, y + 21), (x + 39, y + 36), 2)
    elif piso == "F":
        pygame.draw.polygon(tela, CLARO, [(x + 19, y + 44), (x + 23, y + 18), (x + 35, y + 18), (x + 39, y + 44)])
        pygame.draw.circle(tela, BAIXA, (x + 29, y + 15), 7)
    elif piso == "B":
        pygame.draw.circle(tela, SUAVE, centro, 13, 2)
    else:
        pygame.draw.line(tela, BORDA, (x + 18, y + 28), (x + 38, y + 28), 2)


def desenhar(janela, estado, aviso):
    tela = janela.screen
    tela.fill(MAR)
    texto(janela, "Maré na Passarela", 48, 39, 48)
    texto(janela, "Um quebra-cabeça de turnos feito com Power PPlay", 50, 105, 23, SUAVE)
    texto(janela, "CAIS DE TESTE", X + 2, 151, 20, ALTA)
    for linha, faixa in enumerate(MAPA):
        for coluna, piso in enumerate(faixa):
            desenhar_piso(janela, linha, coluna, piso, estado)

    x = X + estado.coluna * TAMANHO
    y = Y + estado.linha * TAMANHO
    pygame.draw.polygon(tela, BARCO, [(x + 28, y + 10), (x + 47, y + 37), (x + 31, y + 45), (x + 12, y + 38)])
    if estado.carga:
        pygame.draw.rect(tela, MAR, pygame.Rect(x + 23, y + 28, 12, 10), border_radius=3)

    pygame.draw.rect(tela, FUNDO, pygame.Rect(594, 181, 323, 300), border_radius=16)
    texto(janela, f"Turnos usados: {estado.turno}/{LIMITE}", 617, 203, 29)
    proxima_alta = mare_alta(estado.turno + 1)
    mare = "ALTA" if proxima_alta else "BAIXA"
    texto(janela, f"No próximo turno: {mare}", 618, 256, 22, ALTA if proxima_alta else BAIXA)
    texto(janela, "A  abre na maré alta", 618, 300, 21, ALTA)
    texto(janela, "B  abre na maré baixa", 618, 330, 21, BAIXA)
    carga = "a bordo" if estado.carga else "no cais"
    texto(janela, f"Carga: {carga}", 618, 375, 21)
    texto(janela, "Setas ou WASD    mover", 618, 411, 19, SUAVE)
    texto(janela, "Espaço    esperar     R    reiniciar", 618, 440, 19, SUAVE)

    pygame.draw.rect(tela, FUNDO, pygame.Rect(48, 502, 869, 52), border_radius=11)
    texto(janela, aviso, 62, 518, 22, ALTA if estado.venceu else CLARO)
    texto(janela, "Equipe PlayDrop · projeto independente", 48, 569, 18, SUAVE)


def executar():
    janela = Window(LARGURA, ALTURA, "Maré na Passarela", pixel_art=False, fps=45, intro=False)
    estado, aviso = Estado(), INICIO
    try:
        while True:
            desenhar(janela, estado, aviso)
            janela.update()
            for evento in janela.eventos:
                if evento.type != pygame.KEYDOWN:
                    continue
                if evento.key == pygame.K_ESCAPE:
                    return
                if evento.key == pygame.K_r:
                    estado, aviso = Estado(), INICIO
                elif evento.key in TECLAS:
                    estado, aviso = avancar(estado, TECLAS[evento.key])
    except KeyboardInterrupt:
        return
    finally:
        pygame.quit()


if __name__ == "__main__":
    executar()
