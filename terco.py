import config as cfg


class Terco:
    def __init__(self, sons):
        self.sons = sons
        self.disponivel = True
        self.inicio = None

    def usar(self, agora):
        if self.disponivel:
            self.disponivel = False
            self.inicio = agora
            self.sons.tocar_terco()

    def apagar_clarao(self):
        self.inicio = None

    def tempo_do_clarao(self, agora):
        if self.inicio is not None:
            tempo = agora - self.inicio
            if tempo < cfg.TEMPO_TERCO:
                return tempo
        return None
