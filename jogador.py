import math

import pygame

import config as cfg
from mapas import bloco_da_posicao


class Jogador:
    def __init__(self, centro, origem_bicicleta, sons):
        self.x = centro[0] - cfg.TAMANHO_JOGADOR // 2
        self.y = centro[1] - cfg.TAMANHO_JOGADOR // 2
        self.parar()
        self.direcao = cfg.BAIXO
        self.quadro = 0
        self.quadros_andando = 0
        self.sons = sons

        self.origem_bicicleta = origem_bicicleta
        self.bicicleta = origem_bicicleta
        self.montado = False
        self.peso = 0
        self.peso_maximo = 0
        self.homem_ativo = True

    @property
    def centro(self):
        meio = cfg.TAMANHO_JOGADOR // 2
        return self.x + meio, self.y + meio

    @property
    def velocidade(self):
        return math.hypot(self.vel_x, self.vel_y)

    def parar(self):
        self.vel_x = 0
        self.vel_y = 0

    def perto_da_bicicleta(self):
        return self.bicicleta is not None and math.dist(self.centro, self.bicicleta) < cfg.DIST_PEGAR

    def usar_bicicleta(self):
        if self.montado:
            self.montado = False
            self.bicicleta = self.centro
            perto_da_origem = math.dist(self.bicicleta, self.origem_bicicleta) < cfg.DIST_DEVOLVER
            if perto_da_origem and self.peso_maximo >= cfg.PESO_FANTASMA and self.homem_ativo:
                self.homem_ativo = False
                self.parar()
                self.sons.rangido.set_volume(0)
                self.sons.grito_homem.play()
                return True
        elif self.perto_da_bicicleta():
            self.montado = True
        return False

    def andar(self, teclas, mapa):
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.vel_x -= cfg.ACELERACAO
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.vel_x += cfg.ACELERACAO
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            self.vel_y -= cfg.ACELERACAO
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            self.vel_y += cfg.ACELERACAO

        limite = cfg.VELOCIDADE_MAX
        if self.montado:
            longe = math.dist(self.centro, self.origem_bicicleta)
            self.peso = min(longe / cfg.DIST_PESO_MAX, 1)
            self.peso_maximo = max(self.peso_maximo, self.peso)
            queda_de_velocidade = cfg.VELOCIDADE_BICICLETA - cfg.VELOCIDADE_PESADA
            limite = cfg.VELOCIDADE_BICICLETA - queda_de_velocidade * self.peso
        linha, coluna = bloco_da_posicao(*self.centro)
        if mapa[linha][coluna] == "C":
            limite = min(limite, cfg.VELOCIDADE_LAMA)

        self.vel_x = max(-limite, min(self.vel_x * cfg.ATRITO, limite))
        self.vel_y = max(-limite, min(self.vel_y * cfg.ATRITO, limite))
        if colide(mapa, self.x + self.vel_x, self.y):
            self.vel_x = 0
        self.x += self.vel_x
        # A colisão vertical usa a posição horizontal já atualizada.
        if colide(mapa, self.x, self.y + self.vel_y):
            self.vel_y = 0
        self.y += self.vel_y
        self.animar()
        volume = cfg.VOLUME_RANGIDO * self.peso if self.montado else 0
        self.sons.rangido.set_volume(volume)

    def animar(self):
        andando = max(abs(self.vel_x), abs(self.vel_y)) > cfg.VEL_MIN_ANIMACAO
        if andando:
            if abs(self.vel_x) > abs(self.vel_y):
                self.direcao = cfg.DIREITA if self.vel_x > 0 else cfg.ESQUERDA
            else:
                self.direcao = cfg.BAIXO if self.vel_y > 0 else cfg.CIMA

            self.quadros_andando += 1
            if self.quadros_andando >= cfg.QUADROS_POR_PASSO and not self.montado:
                self.quadros_andando = 0
                self.quadro = 1 - self.quadro
                self.sons.passo.play()
        if not andando or self.montado:
            self.quadro = 0


def colide(mapa, x, y):
    fim_x = x + cfg.TAMANHO_JOGADOR - 1
    fim_y = y + cfg.TAMANHO_JOGADOR - 1
    for canto_x, canto_y in ((x, y), (fim_x, y), (x, fim_y), (fim_x, fim_y)):
        linha, coluna = bloco_da_posicao(canto_x, canto_y)
        if mapa[linha][coluna] in cfg.BLOCOS_SOLIDOS:
            return True
    return False
