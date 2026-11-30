import math

import config as cfg
import mapas
from assombros import Assombros
from jogador import Jogador
from mapas import bloco_da_posicao, centro_do_bloco
from perigos import Caninana, Cascavel, Mulher, Vaca


class Fase:
    def __init__(self, numero, agora, sons):
        self.numero = numero
        self.inicio = agora
        self.sons = sons
        indice = numero - 1
        self.nome = mapas.NOMES_FASES[indice]
        self.mapa = mapas.MAPAS[indice]
        self.decoracao = mapas.DECORACOES[indice]
        self.construcoes = mapas.CONSTRUCOES[indice]
        self.luzes = [
            (centro_do_bloco(linha, coluna), raio)
            for linha, coluna, raio in mapas.LUZES[indice]
        ]
        self.paredao = posicao_opcional(mapas.PAREDOES[indice])
        self.raio_base = cfg.RAIOS_LUZ[indice]
        self.raio_luz = self.raio_base
        self.seguro = False
        self.armadilhas_usadas = set()
        self.causa_morte = None
        self.mensagem_fim = ""

        self.jogador = Jogador(
            centro_do_bloco(*mapas.INICIOS[indice]),
            posicao_opcional(mapas.BICICLETAS[indice]),
            sons,
        )
        self.caninana = Caninana(mapas.ROTAS_CANINANA[indice], cfg.VELOCIDADES_CANINANA[indice], sons)
        casa_cascavel = posicao_opcional(mapas.CASCAVEIS[indice])
        self.cascavel = Cascavel(casa_cascavel, sons) if casa_cascavel else None
        casa_vaca = posicao_opcional(mapas.VACAS[indice])
        self.vaca = Vaca(casa_vaca, sons) if casa_vaca else None
        rota_mulher = mapas.ROTAS_MULHER[indice]
        self.mulher = Mulher(rota_mulher, sons) if rota_mulher else None
        self.assombros = Assombros(agora, (cfg.INTERVALOS_MIN[indice], cfg.INTERVALOS_MAX[indice]), sons)

    def atualizar(self, agora, teclas):
        jogador = self.jogador
        jogador.andar(teclas, self.mapa)
        self.seguro = any(math.dist(jogador.centro, luz) < raio for luz, raio in self.luzes)
        linha, coluna = bloco_da_posicao(*jogador.centro)
        bloco = (linha, coluna)
        piso = self.mapa[linha][coluna]

        if piso == "S":
            return cfg.PASSAGEM if self.numero < len(mapas.MAPAS) else cfg.VITORIA
        if piso == "T" and bloco not in self.armadilhas_usadas:
            self.armadilhas_usadas.add(bloco)
            jogador.parar()
            return cfg.PRESO
        if piso == "A":
            self.assombros.agendar_no_bloco(bloco, agora)

        assustou_rosto = self.assombros.atualizar(agora)
        if assustou_rosto:
            jogador.parar()

        perigo = cfg.LONGE
        if self.cascavel:
            distancia, morreu = self.cascavel.atualizar(agora, jogador, self.seguro)
            if morreu:
                return self.morrer("cascavel", "O veneno da cascavel te venceu.")
            perigo = distancia

        distancia, morreu = self.caninana.atualizar(agora, jogador, self.seguro)
        if morreu:
            return self.morrer("caninana", "A caninana te pegou.")
        perigo = min(perigo, distancia)

        if self.paredao is not None:
            distancia = math.dist(jogador.centro, self.paredao)
            volume = cfg.VOLUME_PAREDAO * max(0, 1 - distancia / cfg.DIST_SOM_PAREDAO)
            self.sons.paredao.set_volume(volume)

        if self.vaca:
            distancia, morreu = self.vaca.atualizar(agora, jogador, self.seguro, self.mapa)
            if morreu:
                return self.morrer("vaca", "A vaca parida te prensou na cerca.")
            perigo = min(perigo, distancia)

        self.assombros.atualizar_som_do_sapo(agora)
        if self.mulher:
            distancia, assustou_mulher = self.mulher.atualizar(jogador, self.seguro)
            if assustou_mulher:
                return cfg.MULHER
            perigo = min(perigo, distancia)

        self.ajustar_luz(agora, perigo)
        return cfg.ROSTO if assustou_rosto else cfg.JOGANDO

    def ajustar_luz(self, agora, perigo):
        alvo = self.raio_base
        if perigo < cfg.DIST_MEDO:
            alvo = cfg.RAIO_MIN + (self.raio_base - cfg.RAIO_MIN) * perigo / cfg.DIST_MEDO
        if self.cascavel and agora < self.cascavel.fim_veneno:
            alvo = min(alvo, cfg.RAIO_VENENO)
        self.raio_luz += (alvo - self.raio_luz) * cfg.SUAVIZACAO

    def morrer(self, causa, mensagem):
        self.causa_morte = causa
        self.mensagem_fim = mensagem
        return cfg.SUSTO


def posicao_opcional(bloco):
    if bloco:
        return centro_do_bloco(*bloco)
    return None
