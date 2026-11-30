import pygame

import config
from jogo import Jogo


def main():
    pygame.init()
    try:
        modo = pygame.FULLSCREEN | pygame.SCALED if config.TELA_CHEIA else 0
        tela = pygame.display.set_mode((config.LARGURA, config.ALTURA), modo)
        pygame.display.set_caption("Cocal")
        relogio = pygame.time.Clock()
        jogo = Jogo(tela, pygame.time.get_ticks() / 1000)

        while jogo.rodando:
            agora = pygame.time.get_ticks() / 1000
            for evento in pygame.event.get():
                jogo.tratar_evento(evento, agora)
                if not jogo.rodando:
                    break
            if jogo.rodando:
                jogo.atualizar(agora)
                jogo.desenhar(agora)
                pygame.display.flip()
                relogio.tick(config.FPS)
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
