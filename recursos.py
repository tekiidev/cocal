from pathlib import Path

import pygame

import config as cfg


PASTA = Path(__file__).resolve().parent


def carregar_imagem(nome):
    return pygame.image.load(PASTA / "sprites" / f"{nome}.png").convert_alpha()


def carregar_com_espelho(nome):
    imagem = carregar_imagem(nome)
    return imagem, pygame.transform.flip(imagem, True, False)


def carregar_som(nome, volume, pasta="sons"):
    som = pygame.mixer.Sound(str(PASTA / pasta / f"{nome}.wav"))
    som.set_volume(volume)
    return som


class Imagens:
    def __init__(self):
        self.jogador = [
            [carregar_imagem(f"jogador_{direcao}_{quadro}") for quadro in range(2)]
            for direcao in ("baixo", "cima", "esquerda", "direita")
        ]
        self.logo = [
            carregar_imagem(f"logo/logo_{quadro:02d}")
            for quadro in range(cfg.TOTAL_QUADROS_LOGO)
        ]
        self.cascavel_cabeca = carregar_imagem("cascavel_cabeca")
        self.cascavel_corpo = (
            carregar_imagem("cascavel_corpo_claro"), carregar_imagem("cascavel_corpo_escuro")
        )
        self.cascavel_enrolada = carregar_imagem("cascavel_enrolada")
        self.caninana_cabeca = carregar_imagem("caninana_cabeca")
        self.caninana_corpo = (
            carregar_imagem("caninana_corpo_amarelo"), carregar_imagem("caninana_corpo_preto")
        )

        self.rosto = carregar_imagem("cara")
        self.palmeira = carregar_com_espelho("palmeira")
        self.mata = carregar_com_espelho("mata")
        self.bananeira = carregar_com_espelho("bananeira")
        self.arroz = carregar_com_espelho("arroz")
        self.lapide = carregar_imagem("lapide")
        self.cruz = carregar_imagem("cruz")
        self.mulher = carregar_imagem("mulher")
        self.mulher.set_alpha(cfg.TRANSPARENCIA_MULHER)
        self.mulher_rosto = carregar_imagem("mulher_rosto")
        self.mulher_mao = carregar_imagem("mulher_mao")
        self.bicicleta = carregar_imagem("bicicleta")
        self.bicicleta_em_pe = pygame.transform.rotate(self.bicicleta, 90)
        self.homem = carregar_imagem("homem")
        self.homem_rosto = carregar_imagem("homem_rosto")
        self.vaca = carregar_imagem("vaca")
        self.vaca_rosto = carregar_imagem("vaca_rosto")
        self.cabana = pygame.transform.scale(
            carregar_imagem("cabana").convert(), (cfg.LARGURA, cfg.ALTURA)
        )
        self.estrada = carregar_imagem("estrada").convert()
        self.construcoes = {
            cfg.BAR: carregar_imagem("bar"),
            cfg.CARRO: carregar_imagem("carro"),
            cfg.CASA: carregar_imagem("casa"),
        }
        self.sustos_fatais = {
            "cascavel": self.cascavel_cabeca,
            "caninana": self.caninana_cabeca,
            "vaca": self.vaca_rosto,
        }


class Sons:
    def __init__(self):
        # A reza tem um canal próprio mesmo quando os outros efeitos estão tocando.
        pygame.mixer.set_num_channels(max(9, pygame.mixer.get_num_channels()))
        pygame.mixer.set_reserved(1)
        self.canal_terco = pygame.mixer.Channel(0)
        self.ambiente = carregar_som("ambiente", cfg.VOLUME_AMBIENTE, pasta="musica")
        self.passo = carregar_som("passo", cfg.VOLUME_PASSO)
        self.chocalho = carregar_som("chocalho", cfg.VOLUME_CHOCALHO)
        self.bote = carregar_som("bote", cfg.VOLUME_BOTE)
        self.susto = carregar_som("susto", cfg.VOLUME_SUSTO)
        self.intro = carregar_som("intro", cfg.VOLUME_INTRO)
        self.navegar = carregar_som("navegar", cfg.VOLUME_NAVEGAR)
        self.confirmar = carregar_som("confirmar", cfg.VOLUME_CONFIRMAR)
        self.armadilha = carregar_som("armadilha", cfg.VOLUME_ARMADILHA)
        self.vitoria = carregar_som("vitoria", cfg.VOLUME_VITORIA)
        self.vulto = carregar_som("vulto", cfg.VOLUME_VULTO)
        self.lamparina = carregar_som("lamparina", cfg.VOLUME_LAMPARINA)
        self.sussurro = carregar_som("sussurro", cfg.VOLUME_SUSSURRO)
        self.chiado = carregar_som("chiado", cfg.VOLUME_CHIADO)
        self.mordida = carregar_som("mordida", cfg.VOLUME_MORDIDA)
        self.grito = carregar_som("grito", cfg.VOLUME_GRITO)
        self.lamento = carregar_som("lamento", cfg.VOLUME_LAMENTO)
        self.grito_mulher = carregar_som("grito_mulher", cfg.VOLUME_GRITO_MULHER)
        self.rangido = carregar_som("rangido", cfg.VOLUME_RANGIDO)
        self.grito_homem = carregar_som("grito_homem", cfg.VOLUME_GRITO_HOMEM)
        self.tensao = carregar_som("tensao", cfg.VOLUME_TENSAO)
        self.terco = carregar_som("terco", cfg.VOLUME_TERCO)
        self.mugido = carregar_som("mugido", cfg.VOLUME_MUGIDO)
        self.ei = carregar_som("ei", cfg.VOLUME_EI)
        self.paredao = carregar_som("paredao", cfg.VOLUME_PAREDAO)
        self.passagem = carregar_som("passagem", cfg.VOLUME_TENSAO)

    def iniciar_fase(self, tem_paredao):
        pygame.mixer.stop()
        self.ambiente.play(loops=-1)
        for som in (self.chocalho, self.chiado, self.lamento, self.rangido):
            som.set_volume(0)
            som.play(loops=-1)
        if tem_paredao:
            self.paredao.set_volume(0)
            self.paredao.play(loops=-1)

    def tocar_terco(self):
        self.canal_terco.play(self.terco)
