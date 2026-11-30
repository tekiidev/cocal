import math

import config as cfg
from mapas import bloco_da_posicao, centro_do_bloco


def andar_ate(posicao, alvo, passo):
    falta = math.dist(posicao, alvo)
    if falta <= passo:
        return alvo
    x, y = posicao
    alvo_x, alvo_y = alvo
    return x + (alvo_x - x) / falta * passo, y + (alvo_y - y) / falta * passo


class Cascavel:
    def __init__(self, casa, sons):
        self.casa = casa
        self.x, self.y = casa
        self.sons = sons
        self.estado = cfg.ESCONDIDA
        self.corpo = []
        self.inicio_atenta = 0
        self.angulo = 0
        self.dir_x = 0
        self.dir_y = 0
        self.fim_veneno = 0
        self.inicio_mordida = -cfg.DURACAO_FLASH_MORDIDA

    def atualizar(self, agora, jogador, seguro):
        distancia = math.dist(jogador.centro, (self.x, self.y))
        morreu = False
        if self.estado == cfg.ESCONDIDA:
            if distancia < cfg.DIST_ATENTA:
                self.estado = cfg.ATENTA
                self.inicio_atenta = agora
        elif self.estado == cfg.ATENTA:
            if distancia > cfg.DIST_ATENTA:
                self.estado = cfg.ESCONDIDA
            elif (0 < distancia < cfg.DIST_BOTE
                  and jogador.velocidade > cfg.VELOCIDADE_SEGURA
                  and agora - self.inicio_atenta > cfg.TEMPO_AVISO and not seguro):
                jogador_x, jogador_y = jogador.centro
                self.estado = cfg.BOTE
                self.dir_x = (jogador_x - self.x) / distancia
                self.dir_y = (jogador_y - self.y) / distancia
                self.angulo = math.degrees(math.atan2(self.dir_x, self.dir_y))
                self.sons.bote.play()
        elif self.estado == cfg.BOTE:
            self.corpo.insert(0, (self.x, self.y))
            self.x += self.dir_x * cfg.VELOCIDADE_BOTE
            self.y += self.dir_y * cfg.VELOCIDADE_BOTE
            if math.dist(jogador.centro, (self.x, self.y)) < cfg.DIST_MORDIDA and not seguro:
                if agora < self.fim_veneno:
                    morreu = True
                else:
                    self.fim_veneno = agora + cfg.TEMPO_VENENO
                    self.inicio_mordida = agora
                    self.estado = cfg.RECUA
                    self.sons.mordida.play()
            elif len(self.corpo) * cfg.VELOCIDADE_BOTE >= cfg.ALCANCE_BOTE:
                self.estado = cfg.RECUA
        elif self.corpo:
            self.x, self.y = self.corpo.pop(0)
        else:
            self.estado = cfg.ESCONDIDA

        volume = 0
        if self.estado == cfg.ATENTA:
            volume = cfg.VOLUME_CHOCALHO * (1 - distancia / cfg.DIST_ATENTA)
        self.sons.chocalho.set_volume(volume)
        return distancia, morreu


class Caninana:
    def __init__(self, rota, velocidade, sons):
        self.rota = [centro_do_bloco(*ponto) for ponto in rota]
        self.x, self.y = self.rota[0]
        self.velocidade = velocidade
        self.sons = sons
        self.estado = cfg.PATRULHA
        self.ponto_rota = 1
        self.fim_perseguicao = 0
        self.rastro = []
        self.angulo = 0

    def atualizar(self, agora, jogador, seguro):
        distancia = math.dist(jogador.centro, (self.x, self.y))
        if jogador.velocidade > cfg.VELOCIDADE_SEGURA and distancia < cfg.DIST_OUVIR and not seguro:
            if self.estado == cfg.PATRULHA:
                self.sons.bote.play()
            self.estado = cfg.PERSEGUINDO
            self.fim_perseguicao = agora + cfg.TEMPO_PERSEGUICAO
        elif self.estado == cfg.PERSEGUINDO and (agora > self.fim_perseguicao or seguro):
            self.estado = cfg.PATRULHA

        if self.estado == cfg.PERSEGUINDO:
            alvo_x, alvo_y = jogador.centro
            passo = cfg.VELOCIDADE_PERSEGUICAO
        else:
            alvo_x, alvo_y = self.rota[self.ponto_rota]
            passo = self.velocidade
            if math.dist((self.x, self.y), (alvo_x, alvo_y)) < passo:
                self.ponto_rota = (self.ponto_rota + 1) % len(self.rota)

        falta = math.dist((self.x, self.y), (alvo_x, alvo_y))
        if falta > 0:
            mov_x = (alvo_x - self.x) / falta * passo
            mov_y = (alvo_y - self.y) / falta * passo
            self.x += mov_x
            self.y += mov_y
            self.angulo = math.degrees(math.atan2(mov_x, mov_y))
        self.rastro.insert(0, (self.x, self.y))
        if len(self.rastro) > cfg.TAMANHO_RASTRO * cfg.ESPACO_RASTRO:
            self.rastro.pop()

        self.sons.chiado.set_volume(cfg.VOLUME_CHIADO * max(0, 1 - distancia / cfg.DIST_SOM_CANINANA))
        return distancia, distancia < cfg.DIST_TOQUE and not seguro


class Vaca:
    def __init__(self, casa, sons):
        self.casa = casa
        self.x, self.y = casa
        self.sons = sons
        self.estado = cfg.QUIETA
        self.inicio_vaca = 0
        self.angulo = 0

    def atualizar(self, agora, jogador, seguro, mapa):
        linha, coluna = bloco_da_posicao(*jogador.centro)
        no_curral = mapa[linha][coluna] == "C"
        if no_curral and self.estado == cfg.QUIETA:
            self.estado = cfg.BRAVA
            self.inicio_vaca = agora
            self.sons.mugido.play()
        elif not no_curral:
            self.estado = cfg.QUIETA

        if self.estado == cfg.BRAVA and agora - self.inicio_vaca > cfg.TEMPO_BUFAR:
            alvo = jogador.centro
            passo = cfg.VELOCIDADE_VACA
        else:
            alvo = self.casa
            passo = cfg.VELOCIDADE_VACA_CALMA
        novo_x, novo_y = andar_ate((self.x, self.y), alvo, passo)
        linha, coluna = bloco_da_posicao(novo_x, novo_y)
        if mapa[linha][coluna] == "C" and (novo_x, novo_y) != (self.x, self.y):
            self.angulo = math.degrees(math.atan2(novo_x - self.x, novo_y - self.y))
            self.x, self.y = novo_x, novo_y
        if self.estado == cfg.BRAVA:
            distancia = math.dist(jogador.centro, (self.x, self.y))
            return distancia, distancia < cfg.DIST_CHIFRE and not seguro
        return cfg.LONGE, False


class Mulher:
    def __init__(self, rota, sons):
        self.rota = [centro_do_bloco(*ponto) for ponto in rota]
        self.x, self.y = self.rota[0]
        self.sons = sons
        self.ativa = True
        self.ponto_rota = 1

    def atualizar(self, jogador, seguro):
        if not self.ativa:
            return cfg.LONGE, False
        alvo = self.rota[self.ponto_rota]
        if math.dist((self.x, self.y), alvo) < cfg.VELOCIDADE_MULHER:
            self.ponto_rota = (self.ponto_rota + 1) % len(self.rota)
        self.x, self.y = andar_ate((self.x, self.y), alvo, cfg.VELOCIDADE_MULHER)
        distancia = math.dist(jogador.centro, (self.x, self.y))
        self.sons.lamento.set_volume(cfg.VOLUME_LAMENTO * max(0, 1 - distancia / cfg.DIST_SOM_MULHER))
        if distancia < cfg.DIST_MULHER and not seguro:
            self.ativa = False
            jogador.parar()
            self.sons.lamento.stop()
            self.sons.grito_mulher.play()
            return distancia, True
        return distancia, False
