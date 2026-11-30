import math
import random

import pygame

import config as cfg
import telas
from mapas import centro_do_bloco


CORES_DO_PISO = {
    "#": cfg.COR_MATO,
    "T": cfg.COR_ARMADILHA,
    "S": cfg.COR_SAIDA,
    "C": cfg.COR_LAMA,
    "W": cfg.COR_AGUA,
    "H": cfg.COR_CONSTRUCAO,
}


class Cenario:
    def __init__(self, tela, imagens):
        self.tela = tela
        self.imagens = imagens
        self.fundo = pygame.Surface(tela.get_size())
        self.sombra = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
        self.brilho = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
        self.gradiente = telas.criar_gradiente()

    def preparar(self, fase):
        tamanho = cfg.TAMANHO_BLOCO
        for linha, fileira in enumerate(fase.mapa):
            for coluna, piso in enumerate(fileira):
                x, y = coluna * tamanho, linha * tamanho
                cor = CORES_DO_PISO.get(piso, cfg.COR_TRILHA)
                pygame.draw.rect(self.fundo, cor, (x, y, tamanho, tamanho))
                if piso == "L":
                    centro = centro_do_bloco(linha, coluna)
                    telas.desenhar_centro(self.fundo, self.imagens.lapide, *centro)
                elif piso == "+":
                    cruz = self.imagens.cruz
                    canto = cruz.get_rect(midbottom=(x + tamanho // 2, y + tamanho))
                    self.fundo.blit(cruz, canto)
                elif piso == "C":
                    self.desenhar_curral(fase.mapa, linha, coluna)
                elif piso == "W":
                    onda_y = y + (coluna * 7) % (tamanho - 8) + 4
                    pygame.draw.line(self.fundo, cfg.COR_ONDA, (x + 8, onda_y), (x + 24, onda_y), 2)

        plantas = {"P": self.imagens.palmeira, "M": self.imagens.mata, "B": self.imagens.bananeira}
        self.arrozais = []
        for linha, fileira in enumerate(fase.decoracao):
            for coluna, item in enumerate(fileira):
                variacao = (linha + coluna) % 2
                centro = centro_do_bloco(linha, coluna)
                if item in plantas:
                    telas.desenhar_centro(self.fundo, plantas[item][variacao], *centro)
                elif item == "E":
                    self.fundo.blit(self.imagens.estrada, (coluna * tamanho, linha * tamanho))
                elif item == "R":
                    self.arrozais.append((centro, coluna, self.imagens.arroz[variacao]))

        for tipo, linha, coluna in fase.construcoes:
            self.fundo.blit(self.imagens.construcoes[tipo], (coluna * tamanho, linha * tamanho))

    def desenhar_curral(self, mapa, linha, coluna):
        tamanho = cfg.TAMANHO_BLOCO
        esquerda = coluna * tamanho
        topo = linha * tamanho
        direita = esquerda + tamanho
        base = topo + tamanho
        poca_x = esquerda + (linha * 13 + coluna * 7) % (tamanho // 2)
        poca_y = topo + (linha * 7 + coluna * 11) % (tamanho // 2)
        pygame.draw.ellipse(self.fundo, cfg.COR_POCA, (poca_x, poca_y, tamanho // 2, tamanho // 4))
        lados = [
            (linha - 1, coluna, (esquerda, topo), (direita, topo)),
            (linha + 1, coluna, (esquerda, base), (direita, base)),
            (linha, coluna - 1, (esquerda, topo), (esquerda, base)),
            (linha, coluna + 1, (direita, topo), (direita, base)),
        ]
        for vizinha, vizinho, inicio, fim in lados:
            if mapa[vizinha][vizinho] in cfg.BLOCOS_SOLIDOS:
                pygame.draw.line(self.fundo, cfg.COR_CERCA, inicio, fim, cfg.GROSSURA_CERCA)
                pygame.draw.circle(self.fundo, cfg.COR_CERCA, inicio, cfg.GROSSURA_CERCA)

    def desenhar(self, fase, terco, agora):
        tempo_terco = terco.tempo_do_clarao(agora)
        cascavel = fase.cascavel
        cascavel_atacando = cascavel and cascavel.estado in (cfg.BOTE, cfg.RECUA)

        self.tela.blit(self.fundo, (0, 0))
        if cascavel and not cascavel_atacando:
            self.desenhar_cascavel(cascavel, tempo_terco is not None)
        self.desenhar_caninana(fase.caninana)
        if fase.vaca:
            imagem = pygame.transform.rotate(self.imagens.vaca, fase.vaca.angulo)
            telas.desenhar_centro(self.tela, imagem, fase.vaca.x, fase.vaca.y)
        self.desenhar_jogador(fase.jogador)
        for (x, y), coluna, imagem in self.arrozais:
            balanco = math.sin(agora * cfg.VELOCIDADE_BALANCO + coluna) * cfg.BALANCO_ARROZ
            telas.desenhar_centro(self.tela, imagem, x + balanco, y)

        if fase.assombros.atual == cfg.VULTO:
            progresso = (agora - fase.assombros.inicio) / cfg.DURACOES_ASSOMBRO[cfg.VULTO]
            x, y = fase.jogador.centro
            vulto_x = x + fase.assombros.lado * cfg.DIST_VULTO * (1 - 2 * progresso)
            telas.desenhar_vulto(self.tela, vulto_x, y + cfg.DESVIO_VULTO_Y)

        self.desenhar_luz(fase, tempo_terco)

        if fase.vaca and fase.vaca.estado == cfg.BRAVA:
            self.desenhar_olhos_da_vaca(fase.vaca)
        if fase.mulher and fase.mulher.ativa:
            flutuar = math.sin(agora * cfg.FLUTUAR_VELOCIDADE) * cfg.FLUTUAR_ALTURA
            telas.desenhar_centro(self.tela, self.imagens.mulher, fase.mulher.x, fase.mulher.y + flutuar)
        if cascavel_atacando:
            self.desenhar_cascavel(cascavel, True)
        if cascavel and agora - cascavel.inicio_mordida < cfg.DURACAO_FLASH_MORDIDA:
            self.tela.fill(cfg.COR_MORDIDA)
        self.desenhar_indicadores(fase, agora)

    def desenhar_jogador(self, jogador):
        imagens = self.imagens
        direcao = jogador.direcao
        x, y = jogador.centro
        if jogador.montado:
            na_vertical = direcao in (cfg.CIMA, cfg.BAIXO)
            bicicleta = imagens.bicicleta_em_pe if na_vertical else imagens.bicicleta
            telas.desenhar_centro(self.tela, bicicleta, x, y)
        elif jogador.bicicleta is not None:
            telas.desenhar_centro(self.tela, imagens.bicicleta, *jogador.bicicleta)
        self.tela.blit(imagens.jogador[direcao][jogador.quadro], (int(jogador.x), int(jogador.y)))
        if jogador.montado and jogador.peso > cfg.PESO_FANTASMA:
            visivel = (jogador.peso - cfg.PESO_FANTASMA) / (1 - cfg.PESO_FANTASMA)
            imagens.homem.set_alpha(int(cfg.TRANSPARENCIA_FANTASMA * visivel))
            desvio = cfg.DESVIO_FANTASMA
            atras_x, atras_y = [(0, -desvio), (0, desvio), (desvio, 0), (-desvio, 0)][direcao]
            telas.desenhar_centro(self.tela, imagens.homem, x + atras_x, y + atras_y)

    def desenhar_cascavel(self, cascavel, revelar):
        imagens = self.imagens
        if cascavel.estado == cfg.ESCONDIDA:
            if revelar:
                telas.desenhar_centro(self.tela, imagens.cascavel_enrolada, *cascavel.casa)
        elif cascavel.estado == cfg.ATENTA:
            x, y = cascavel.casa
            x += random.randint(-cfg.TREMOR_ATENTA, cfg.TREMOR_ATENTA)
            y += random.randint(-cfg.TREMOR_ATENTA, cfg.TREMOR_ATENTA)
            telas.desenhar_centro(self.tela, imagens.cascavel_enrolada, x, y)
        else:
            for i in reversed(range(len(cascavel.corpo))):
                telas.desenhar_centro(self.tela, imagens.cascavel_corpo[i % 2], *cascavel.corpo[i])
            cabeca = pygame.transform.rotate(imagens.cascavel_cabeca, cascavel.angulo)
            telas.desenhar_centro(self.tela, cabeca, cascavel.x, cascavel.y)

    def desenhar_caninana(self, caninana):
        rastro = caninana.rastro
        for numero, i in enumerate(range(len(rastro) - 1, 0, -cfg.ESPACO_RASTRO)):
            segmento = self.imagens.caninana_corpo[numero % 2]
            telas.desenhar_centro(self.tela, segmento, *rastro[i])
        cabeca = pygame.transform.rotate(self.imagens.caninana_cabeca, caninana.angulo)
        telas.desenhar_centro(self.tela, cabeca, caninana.x, caninana.y)

    def desenhar_luz(self, fase, tempo_terco):
        raio = fase.raio_luz
        if fase.assombros.atual == cfg.LAMPARINA:
            raio *= random.uniform(cfg.FATOR_LUZ_MIN, cfg.FATOR_LUZ_MAX)

        escuro = cfg.ESCURIDAO
        if tempo_terco is not None:
            fim_do_clarao = cfg.TEMPO_TERCO - cfg.FADE_TERCO
            voltando = max(0, tempo_terco - fim_do_clarao) / cfg.FADE_TERCO
            escuro = int(cfg.ESCURIDAO * voltando)
        self.sombra.fill((0, 0, 0, escuro))
        self.colocar_luz(fase.jogador.centro, raio)
        for centro, raio in fase.luzes:
            self.colocar_luz(centro, raio)
        self.tela.blit(self.sombra, (0, 0))
        if tempo_terco is not None:
            intensidade = int(cfg.BRILHO_TERCO * (1 - tempo_terco / cfg.TEMPO_TERCO))
            self.brilho.fill((*cfg.COR_TERCO, intensidade))
            self.tela.blit(self.brilho, (0, 0))

    def colocar_luz(self, centro, raio):
        tamanho = max(int(raio * 2 * cfg.ALCANCE_LUZ), 1)
        luz = pygame.transform.smoothscale(self.gradiente, (tamanho, tamanho))
        x, y = centro
        canto = (int(x) - tamanho // 2, int(y) - tamanho // 2)
        self.sombra.blit(luz, canto, special_flags=pygame.BLEND_RGBA_MIN)

    def desenhar_olhos_da_vaca(self, vaca):
        angulo = math.radians(vaca.angulo)
        cabeca_x = vaca.x + math.sin(angulo) * cfg.DIST_OLHOS_VACA
        cabeca_y = vaca.y + math.cos(angulo) * cfg.DIST_OLHOS_VACA
        for lado in (-1, 1):
            olho_x = cabeca_x + math.cos(angulo) * cfg.SEPARACAO_OLHOS * lado
            olho_y = cabeca_y - math.sin(angulo) * cfg.SEPARACAO_OLHOS * lado
            pygame.draw.circle(self.tela, cfg.COR_OLHO_VACA, (int(olho_x), int(olho_y)), 2)

    def desenhar_indicadores(self, fase, agora):
        jogador = fase.jogador
        if agora - fase.inicio < cfg.TEMPO_NOME_FASE:
            telas.desenhar_dica(self.tela, f"Fase {fase.numero}: {fase.nome}")
        elif fase.seguro:
            telas.desenhar_dica(self.tela, "Na luz, nada te pega")
        elif jogador.montado:
            telas.desenhar_dica(self.tela, "E para largar a bicicleta")
        elif jogador.perto_da_bicicleta():
            telas.desenhar_dica(self.tela, "E para pegar a bicicleta")
