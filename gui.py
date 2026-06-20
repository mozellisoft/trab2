import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pygame

from jogo_da_velha import criar_board, faz_movimento, get_input_valido, \
    print_board, verifica_ganhador, verica_movimento

from minimax import movimento_ia, movimento_ia_facil, movimento_ia_medio

pygame.mixer.init()
try:
    pygame.mixer.music.load('musica.mp3')
    pygame.mixer.music.play()
except pygame.error:
    pass

pygame.font.init()

TAMANHO_JANELA = 600
TAMANHO_CELULA = TAMANHO_JANELA / 3
COR_FUNDO = (25, 45, 85)

DIFICULDADES = {
    'facil': 'Fácil',
    'medio': 'Médio',
    'dificil': 'Difícil',
}


def draw_board(win, board):
    for i in range(1, 3):
        pygame.draw.line(win, (0, 0, 0), (0, i * TAMANHO_CELULA),
                         (TAMANHO_JANELA, i * TAMANHO_CELULA), 3)
        pygame.draw.line(win, (0, 0, 0), (i * TAMANHO_CELULA, 0),
                         (i * TAMANHO_CELULA, TAMANHO_JANELA), 3)

    font = pygame.font.SysFont('comicsans', 100)
    for i in range(3):
        for j in range(3):
            if board[i][j] != " ":
                x = j * TAMANHO_CELULA + TAMANHO_CELULA / 2
                y = i * TAMANHO_CELULA + TAMANHO_CELULA / 2
                text = font.render(board[i][j], 1, (0, 0, 0))
                text_rect = text.get_rect(center=(x, y))
                win.blit(text, text_rect)


def redraw_window(win, board, dificuldade=None):
    win.fill(COR_FUNDO)
    draw_board(win, board)

    if dificuldade is not None:
        font = pygame.font.SysFont('comicsans', 28)
        label = f"Dificuldade: {DIFICULDADES[dificuldade]}"
        text = font.render(label, 1, (255, 255, 255))
        win.blit(text, (15, 10))


def selecionar_dificuldade(win):
    font_titulo = pygame.font.SysFont('comicsans', 36)
    font_info = pygame.font.SysFont('comicsans', 28)
    dificuldade = None

    while dificuldade is None:
        win.fill(COR_FUNDO)
        titulo = font_titulo.render("Jogo da Velha", 1, (255, 255, 255))
        win.blit(titulo, (TAMANHO_JANELA // 2 - titulo.get_width() // 2, 180))

        opcoes = [
            "1 - Fácil",
            "2 - Médio",
            "3 - Difícil",
        ]
        for idx, opcao in enumerate(opcoes):
            text = font_info.render(opcao, 1, (255, 255, 255))
            win.blit(text, (TAMANHO_JANELA // 2 - text.get_width() // 2, 280 + idx * 45))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    dificuldade = 'facil'
                elif event.key == pygame.K_2:
                    dificuldade = 'medio'
                elif event.key == pygame.K_3:
                    dificuldade = 'dificil'

    return dificuldade


def movimento_ia_por_dificuldade(board, jogador, dificuldade):
    if dificuldade == 'facil':
        return movimento_ia_facil(board, jogador)
    if dificuldade == 'medio':
        return movimento_ia_medio(board, jogador)
    return movimento_ia(board, jogador)


def main():
    win = pygame.display.set_mode((TAMANHO_JANELA, TAMANHO_JANELA))
    pygame.display.set_caption("Jogo da Velha")

    dificuldade = selecionar_dificuldade(win)
    if dificuldade is None:
        return

    board = criar_board()

    redraw_window(win, board, dificuldade)
    pygame.display.update()

    jogador = 0
    ganhador = verifica_ganhador(board)

    while not ganhador:
        i = None
        j = None
        print_board(board)

        if jogador == 0:
            jogou = False

            while not jogou:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        return
                    elif event.type == pygame.MOUSEBUTTONUP:
                        pos = pygame.mouse.get_pos()
                        i = min(int(pos[1] / TAMANHO_CELULA), 2)
                        j = min(int(pos[0] / TAMANHO_CELULA), 2)
                        if verica_movimento(board, i, j):
                            jogou = True
        else:
            i, j = movimento_ia_por_dificuldade(board, jogador, dificuldade)

        if i is not None and j is not None and verica_movimento(board, i, j):
            faz_movimento(board, i, j, jogador)
            jogador = (jogador + 1) % 2

        ganhador = verifica_ganhador(board)
        redraw_window(win, board, dificuldade)
        pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


main()
