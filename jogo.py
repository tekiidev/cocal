import pygame

import config as cfg
import mapas
import telas
from cenario import Cenario
from fase import Fase
from recursos import Imagens, Sons
from terco import Terco


class Jogo:
    def __init__(self, tela, agora):
        self.tela = tela
        telas.carregar_fontes()
        self.imagens = Imagens()
        self.sons = Sons()
        self.cenario = Cenario(tela, self.imagens)
        self.opcoes_menu = telas.criar_retangulos_opcoes()
        self.botao_continuar = telas.criar_botao()
        self.botao_pausa = telas.criar_botao_pausa()
        self.botao_terco = telas.criar_botao_terco()
        self.opcoes_pausa = telas.criar_opcoes_pausa()
        self.inicio_pausa = None
        self.tempo_em_pausa = 0
        self.rodando = True
        self.abrir_menu(agora)

    def mudar_estado(self, estado, agora):
        self.estado = estado
        self.inicio_estado = agora
        pygame.mouse.set_visible(estado in (cfg.MENU, cfg.HISTORIA, cfg.AVISO))

    def abrir_menu(self, agora):
        self.mudar_estado(cfg.MENU, agora)
        self.opcao = cfg.OPCAO_JOGAR
        pygame.mixer.stop()
        self.sons.ambiente.play(loops=-1)
        self.sons.intro.play()

    def novo_jogo(self, agora):
        self.inicio_jogo = agora
        self.terco = Terco(self.sons)
        self.tentativas_total = 0
        self.entrar_na_fase(1, agora)

    def entrar_na_fase(self, numero, agora):
        self.tentativas_fase = 0
        self.comecar_tentativa(numero, agora)
        self.cenario.preparar(self.fase)

    def comecar_tentativa(self, numero, agora):
        self.fase = Fase(numero, agora, self.sons)
        self.tentativas_fase += 1
        self.tentativas_total += 1
        self.terco.apagar_clarao()
        self.sons.iniciar_fase(self.fase.paredao is not None)
        self.mudar_estado(cfg.JOGANDO, agora)

    def pode_pausar(self):
        return self.estado in (cfg.JOGANDO, cfg.PRESO)

    def tempo_do_jogo(self, agora_real):
        if self.inicio_pausa is not None:
            agora_real = self.inicio_pausa
        return agora_real - self.tempo_em_pausa

    def pausar(self, agora_real):
        self.inicio_pausa = agora_real
        self.opcao_pausa = cfg.PAUSA_CONTINUAR
        pygame.mixer.pause()
        pygame.mouse.set_visible(True)

    def escolher_pausa(self, opcao, agora_real):
        self.tempo_em_pausa += agora_real - self.inicio_pausa
        self.inicio_pausa = None
        agora = self.tempo_do_jogo(agora_real)
        if opcao == cfg.PAUSA_RECOMECAR_FASE:
            self.comecar_tentativa(self.fase.numero, agora)
        elif opcao == cfg.PAUSA_RECOMECAR_JOGO:
            self.novo_jogo(agora)
        else:
            pygame.mixer.unpause()
            pygame.mouse.set_visible(False)

    def tratar_pausa(self, evento, agora_real):
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_p, pygame.K_ESCAPE):
                self.escolher_pausa(cfg.PAUSA_CONTINUAR, agora_real)
            elif evento.key in (pygame.K_UP, pygame.K_w):
                self.opcao_pausa = (self.opcao_pausa - 1) % len(self.opcoes_pausa)
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.opcao_pausa = (self.opcao_pausa + 1) % len(self.opcoes_pausa)
            elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.escolher_pausa(self.opcao_pausa, agora_real)
        elif evento.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            opcao = telas.opcao_sob_mouse(evento.pos, self.opcoes_pausa)
            if opcao != -1:
                self.opcao_pausa = opcao
                if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                    self.escolher_pausa(opcao, agora_real)

    def tratar_evento(self, evento, agora_real):
        if evento.type == pygame.QUIT:
            self.rodando = False
            return
        if self.inicio_pausa is not None:
            self.tratar_pausa(evento, agora_real)
            return
        if self.pode_pausar():
            apertou_p = evento.type == pygame.KEYDOWN and evento.key == pygame.K_p
            clicou_pausa = (
                evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1
                and self.botao_pausa.collidepoint(evento.pos)
            )
            if apertou_p or clicou_pausa:
                self.pausar(agora_real)
                return

        agora = self.tempo_do_jogo(agora_real)
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            if self.estado == cfg.MENU:
                self.rodando = False
            else:
                self.abrir_menu(agora)
        elif self.estado == cfg.MENU:
            self.tratar_menu(evento, agora)
        elif self.estado in (cfg.HISTORIA, cfg.AVISO):
            self.tratar_introducao(evento, agora)
        elif (
            self.estado == cfg.JOGANDO and evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1 and self.botao_terco.collidepoint(evento.pos)
        ):
            self.terco.usar(agora)
        elif evento.type == pygame.KEYDOWN:
            self.tratar_tecla(evento.key, agora)

    def tratar_menu(self, evento, agora):
        opcoes_visiveis = agora - self.inicio_estado >= cfg.TEMPO_OPCOES
        if evento.type == pygame.KEYDOWN:
            if not opcoes_visiveis:
                self.inicio_estado = agora - cfg.TEMPO_OPCOES
            elif evento.key in (pygame.K_UP, pygame.K_w):
                self.opcao = (self.opcao - 1) % len(cfg.OPCOES_MENU)
                self.sons.navegar.play()
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.opcao = (self.opcao + 1) % len(cfg.OPCOES_MENU)
                self.sons.navegar.play()
            elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.escolher_opcao(agora)
        elif opcoes_visiveis and evento.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN):
            opcao = telas.opcao_sob_mouse(evento.pos, self.opcoes_menu)
            if opcao == -1:
                return
            if evento.type == pygame.MOUSEBUTTONDOWN:
                self.opcao = opcao
                self.escolher_opcao(agora)
            elif opcao != self.opcao:
                self.opcao = opcao
                self.sons.navegar.play()

    def escolher_opcao(self, agora):
        if self.opcao == cfg.OPCAO_JOGAR:
            self.mudar_estado(cfg.HISTORIA, agora)
            pygame.mixer.stop()
            self.sons.tensao.play(loops=-1)
            self.sons.confirmar.play()
        else:
            self.rodando = False

    def tratar_introducao(self, evento, agora):
        confirmou = evento.type == pygame.KEYDOWN and evento.key in (pygame.K_RETURN, pygame.K_SPACE)
        if evento.type == pygame.MOUSEBUTTONDOWN:
            confirmou = self.estado == cfg.HISTORIA or self.botao_continuar.collidepoint(evento.pos)
        if not confirmou:
            return
        if self.estado == cfg.HISTORIA:
            tempo_texto = telas.total_letras_historia() / cfg.LETRAS_POR_SEGUNDO
            if agora - self.inicio_estado < tempo_texto:
                self.inicio_estado = agora - tempo_texto
            else:
                self.mudar_estado(cfg.AVISO, agora)
                self.sons.navegar.play()
        else:
            self.novo_jogo(agora)
            self.sons.confirmar.play()

    def tratar_tecla(self, tecla, agora):
        if self.estado == cfg.JOGANDO:
            if tecla == pygame.K_z:
                self.terco.usar(agora)
            elif tecla == pygame.K_e and self.fase.jogador.usar_bicicleta():
                self.mudar_estado(cfg.HOMEM, agora)
        elif self.estado == cfg.PRESO:
            self.puxar_laco(tecla)
        elif tecla == pygame.K_RETURN:
            if self.estado == cfg.GAME_OVER:
                self.comecar_tentativa(self.fase.numero, agora)
            elif self.estado == cfg.VITORIA:
                self.novo_jogo(agora)
            elif self.estado == cfg.PASSAGEM:
                self.entrar_na_fase(self.fase.numero + 1, agora)

    def puxar_laco(self, tecla):
        if tecla in (pygame.K_LEFT, pygame.K_a):
            lado = cfg.ESQUERDA
        elif tecla in (pygame.K_RIGHT, pygame.K_d):
            lado = cfg.DIREITA
        else:
            return
        if lado != self.ultima_puxada:
            self.forca += 1
            self.ultima_puxada = lado
            self.sons.passo.play()

    def atualizar(self, agora_real):
        if self.inicio_pausa is not None:
            return
        agora = self.tempo_do_jogo(agora_real)
        tempo = agora - self.inicio_estado
        if self.estado == cfg.JOGANDO:
            resultado = self.fase.atualizar(agora, pygame.key.get_pressed())
            if resultado != cfg.JOGANDO:
                self.iniciar_resultado(resultado, agora)
        elif self.estado == cfg.PRESO:
            if self.forca >= cfg.FORCA_PARA_SOLTAR:
                self.mudar_estado(cfg.JOGANDO, agora)
            elif tempo > cfg.TEMPO_ARMADILHA:
                self.fase.mensagem_fim = "Você não conseguiu se soltar do laço."
                self.mudar_estado(cfg.GAME_OVER, agora)
                pygame.mixer.stop()
        elif self.estado == cfg.PASSAGEM and tempo > cfg.TEMPO_PASSAGEM:
            self.entrar_na_fase(self.fase.numero + 1, agora)
        elif self.estado == cfg.SUSTO and tempo > cfg.DURACAO_SUSTO:
            self.mudar_estado(cfg.GAME_OVER, agora)
        elif self.estado == cfg.HOMEM and tempo > cfg.DURACAO_SUSTO_HOMEM:
            self.mudar_estado(cfg.JOGANDO, agora)
        elif self.estado == cfg.MULHER and tempo > cfg.DURACAO_SUSTO_MULHER:
            self.mudar_estado(cfg.JOGANDO, agora)
        elif self.estado == cfg.ROSTO and tempo > cfg.DURACAO_ROSTO:
            self.mudar_estado(cfg.JOGANDO, agora)

    def iniciar_resultado(self, resultado, agora):
        self.mudar_estado(resultado, agora)
        if resultado == cfg.PRESO:
            self.forca = 0
            self.ultima_puxada = None
            self.sons.armadilha.play()
        elif resultado == cfg.PASSAGEM:
            pygame.mixer.stop()
            self.sons.passagem.play()
        elif resultado == cfg.VITORIA:
            self.tempo_travessia = int(agora - self.inicio_jogo)
            pygame.mixer.stop()
            self.sons.vitoria.play()
        elif resultado == cfg.SUSTO:
            pygame.mixer.stop()
            self.sons.susto.play()

    def desenhar(self, agora_real):
        tela = self.tela
        if self.inicio_pausa is not None:
            telas.desenhar_pausa(tela, self.opcao_pausa, self.opcoes_pausa)
            telas.desenhar_tentativas(tela, self.tentativas_fase, self.tentativas_total)
            return

        agora = self.tempo_do_jogo(agora_real)
        imagens = self.imagens
        tempo = agora - self.inicio_estado

        if self.estado == cfg.JOGANDO:
            self.cenario.desenhar(self.fase, self.terco, agora)
        elif self.estado == cfg.MENU:
            telas.desenhar_menu(tela, tempo, imagens.logo, self.opcao, self.opcoes_menu)
        elif self.estado == cfg.HISTORIA:
            telas.desenhar_historia(tela, tempo)
        elif self.estado == cfg.AVISO:
            mouse_em_cima = self.botao_continuar.collidepoint(pygame.mouse.get_pos())
            telas.desenhar_aviso(tela, tempo, self.botao_continuar, mouse_em_cima, imagens.cabana)
        elif self.estado == cfg.PASSAGEM:
            nome = mapas.NOMES_FASES[self.fase.numero]
            telas.desenhar_passagem(tela, tempo, self.fase.numero + 1, nome)
        elif self.estado == cfg.PRESO:
            telas.desenhar_preso(tela, tempo, self.forca)
        elif self.estado == cfg.SUSTO:
            rosto = imagens.sustos_fatais[self.fase.causa_morte]
            telas.desenhar_susto(
                tela, tempo, rosto, cfg.DURACAO_SUSTO, cfg.ZOOM_INICIAL, cfg.ZOOM_FINAL, cfg.TREMOR_SUSTO
            )
        elif self.estado == cfg.HOMEM:
            telas.desenhar_susto_homem(tela, tempo, imagens.homem_rosto)
        elif self.estado == cfg.MULHER:
            telas.desenhar_susto_mulher(tela, tempo, imagens.mulher_rosto, imagens.mulher_mao)
        elif self.estado == cfg.ROSTO:
            telas.desenhar_susto(
                tela, tempo, imagens.rosto, cfg.DURACAO_ROSTO, cfg.ZOOM_ROSTO_INICIAL,
                cfg.ZOOM_ROSTO_FINAL, cfg.TREMOR_ROSTO
            )
        elif self.estado == cfg.GAME_OVER:
            telas.desenhar_game_over(tela, self.fase.mensagem_fim)
        elif self.estado == cfg.VITORIA:
            telas.desenhar_vitoria(tela, tempo, self.tempo_travessia)

        if self.pode_pausar():
            posicao_mouse = pygame.mouse.get_pos()
            mouse_na_pausa = self.botao_pausa.collidepoint(posicao_mouse)
            mouse_no_terco = (
                self.estado == cfg.JOGANDO and self.terco.disponivel
                and self.botao_terco.collidepoint(posicao_mouse)
            )
            mostrar_mouse = mouse_na_pausa or mouse_no_terco
            if pygame.mouse.get_visible() != mostrar_mouse:
                pygame.mouse.set_visible(mostrar_mouse)
            telas.desenhar_botao_pausa(tela, self.botao_pausa, mouse_na_pausa)
            if self.estado == cfg.JOGANDO:
                telas.desenhar_terco(tela, self.botao_terco, self.terco.disponivel, mouse_no_terco)
        if self.estado in (cfg.JOGANDO, cfg.PRESO, cfg.GAME_OVER, cfg.VITORIA):
            telas.desenhar_tentativas(tela, self.tentativas_fase, self.tentativas_total)
