import random

import config as cfg


class Assombros:
    def __init__(self, agora, intervalo, sons):
        self.intervalo = intervalo
        self.sons = sons
        self.blocos_usados = set()
        self.fila = []
        self.ultimo = cfg.NENHUM
        self.atual = cfg.NENHUM
        self.agendado = None
        self.inicio = 0
        self.lado = 1
        self.rosto_mostrado = False
        self.proximo_ei = agora + random.uniform(cfg.EI_MIN, cfg.EI_MAX)
        self.proximo = agora + random.uniform(*intervalo)

    def sortear(self):
        if not self.fila:
            self.fila = cfg.TIPOS_ASSOMBRO[:]
            random.shuffle(self.fila)
            if self.fila[-1] == self.ultimo:
                self.fila[0], self.fila[-1] = self.fila[-1], self.fila[0]
        self.ultimo = self.fila.pop()
        return self.ultimo

    def agendar(self, agora):
        if self.agendado is None and self.atual == cfg.NENHUM:
            self.agendado = agora + random.uniform(cfg.ATRASO_MIN, cfg.ATRASO_MAX)
            return True
        return False

    def agendar_no_bloco(self, bloco, agora):
        if bloco not in self.blocos_usados and self.agendar(agora):
            self.blocos_usados.add(bloco)

    def comecar(self, agora):
        self.atual = self.sortear()
        self.rosto_mostrado = False
        self.inicio = agora
        self.lado = random.choice((-1, 1))
        if self.atual == cfg.VULTO:
            self.sons.vulto.play()
        elif self.atual == cfg.LAMPARINA:
            self.sons.lamparina.play()
        else:
            tocar_de_um_lado(self.sons.sussurro, cfg.VOLUME_SUSSURRO, self.lado)

    def atualizar(self, agora):
        if agora >= self.proximo:
            self.agendar(agora)
            self.proximo = agora + random.uniform(*self.intervalo)
        if self.agendado is not None and agora >= self.agendado:
            self.agendado = None
            self.comecar(agora)

        tempo = agora - self.inicio
        if self.atual != cfg.NENHUM and tempo > cfg.DURACOES_ASSOMBRO[self.atual]:
            self.atual = cfg.NENHUM
        metade_do_vulto = cfg.DURACOES_ASSOMBRO[cfg.VULTO] / 2
        if self.atual == cfg.VULTO and not self.rosto_mostrado and tempo >= metade_do_vulto:
            self.rosto_mostrado = True
            if random.random() < cfg.CHANCE_ROSTO:
                self.atual = cfg.NENHUM
                self.sons.grito.play()
                return True
        return False

    def atualizar_som_do_sapo(self, agora):
        if agora >= self.proximo_ei:
            tocar_de_um_lado(self.sons.ei, cfg.VOLUME_EI, random.choice((-1, 1)))
            self.proximo_ei = agora + random.uniform(cfg.EI_MIN, cfg.EI_MAX)


def tocar_de_um_lado(som, volume, lado):
    canal = som.play()
    if canal is not None:
        if lado == -1:
            canal.set_volume(volume, 0)
        else:
            canal.set_volume(0, volume)
