# PROGRESSO DO COCAL (versão final, 30/11/2026)

Entrega: 1 de dezembro de 2026.

## Estado atual

- **Versão final.** Nada novo até a entrega, só estudo para a defesa.
- O jogo completo funciona: menu, história, aviso, 3 fases, pausa, game over, passagem de fase e vitória.
- Teste de 30/11: a reza do terço é usada uma vez só no jogo todo (recomeçar a fase ou passar de fase não devolve; só um jogo novo devolve). As tentativas contam por fase e no total.
- As 3 fases foram testadas do começo ao fim e dá para vencer todas.

## Fases e etapas

### Fase 0: Preparação
- [x] 0.1 Janela, loop principal e personagem parado na tela

### Fase 1: Base do jogo
- [x] 1.1 Movimento com inércia
- [x] 1.2 Sprite pela direção e animação
- [x] 1.3 Mapa em matriz desenhado
- [x] 1.4 Colisão com as paredes

### Fase 2: Luz
- [x] 2.1 Máscara de luz (depois virou luz suave)
- [x] 2.2 Pulso com recarga (feito e depois retirado; a revelação ficou só com o terço)
- [x] 2.3 Sons de ambiente e passos

### Fase 3: Perigo e susto
- [x] 3.1 Cobra com estados
- [x] 3.2 Bote, recuo e corpo em segmentos
- [x] 3.3 Luz que diminui com a proximidade
- [x] 3.4 Susto, game over e reinício

### Fase 4: Jogo completo
- [x] 4.1 Armadilha (laço) com mini-missão
- [x] 4.2 Saída, vitória e estados do jogo
- [x] 4.3a Tela inicial com logo animada e menu
- [x] 4.3b Assombros: vulto, lamparina, sussurro e cara do vulto
- [x] 4.3c Introdução (história e aviso), sapo do "ei, ei, ei"

### Fase 5: Polimento e defesa
- [x] 5.1 Equilibrar constantes e testar
- [x] 5.3 Código dividido em módulos e README final
- [ ] 5.2 Ensaio das perguntas dos monitores (usar a tabela abaixo e o guia em `defesa-cocal/`)

### Fase 6: Extras
- [x] Cascavel (tocaia, bote e veneno)
- [x] Terço (uma reza para o jogo todo)
- [x] Mais perigos: caninana que persegue, mulher de branco, alma na bicicleta, vaca parida
- [x] 3 fases com 3 mapas
- [x] Pausa e contador de tentativas
- [ ] Enigmas de lógica (cortado)
- [ ] Troca entre dois mundos (cortado)
- [ ] Easter eggs (cortado)

## Organização do código

| Arquivo | O que faz |
| --- | --- |
| `main.py` | Abre o Pygame e roda o loop principal (eventos, atualizar, desenhar). |
| `jogo.py` | `Jogo`: troca de telas (estados), menu, introdução, pausa, tentativas, teclas. |
| `fase.py` | `Fase`: monta uma fase e coordena jogador, perigos, laço, luzes seguras e saída. |
| `jogador.py` | `Jogador`: inércia, colisão, animação e bicicleta. |
| `perigos.py` | `Cascavel`, `Caninana`, `Vaca` e `Mulher`, cada uma com os seus estados. |
| `assombros.py` | `Assombros`: sorteio sem repetir, vulto, lamparina, sussurro e o sapo. |
| `terco.py` | `Terco`: o único uso da reza e o tempo do clarão. |
| `cenario.py` | `Cenario`: desenha o mapa (pré-renderizado), personagens, luz e dicas. |
| `telas.py` | Funções que desenham menu, história, aviso, sustos, pausa, game over e vitória. |
| `recursos.py` | `Imagens` e `Sons`: carregam os arquivos uma vez só. |
| `config.py` | Todas as constantes. |
| `mapas.py` | Os mapas das 3 fases e onde fica cada coisa em cada uma. |

- Atenção: a versão final usa classes (`Jogo`, `Fase`, `Jogador`...). Cada classe junta as variáveis (`self.x`, `self.estado`) e as funções de uma coisa só. Saber explicar isso na defesa.

## Decisões

### Jogo
- Objetivo: atravessar a mata escura em 3 fases até a saída (`S`). Os perigos acumulam de uma fase para a outra.
- Fase 1, A mata e o açude: caninana, laço e vultos no arroz.
- Fase 2, A estrada do cemitério e o Bar da Oneide: + mulher de branco, bicicleta com a alma, cascavel. Paredão com som que diminui com a distância.
- Fase 3, As fazendas do morro: + curral obrigatório com a vaca parida, duas casas de taipa.
- Dificuldade por fase (listas no config.py): `RAIOS_LUZ` 80/70/58, `VELOCIDADES_CANINANA` 1.0/1.2/1.5, assombros mais frequentes (`INTERVALOS_MIN`, `INTERVALOS_MAX`).
- Game over recomeça só a fase atual. Fases 1 e 2 terminam na tela de passagem; a fase 3 termina na vitória, com o tempo total (sem contar a pausa).
- Textos com jeito de interior do Maranhão (marminino, égua, visse).

### Movimento e mapa
- Inércia: as teclas somam `ACELERACAO`, o `ATRITO` freia e a velocidade é limitada por `VELOCIDADE_MAX`.
- Mapa em matriz: cada linha é um texto, `mapa[linha][coluna]`. Blocos sólidos em `BLOCOS_SOLIDOS`.
- Colisão: testa os 4 cantos, eixo x e eixo y separados (ele desliza encostado na parede).
- Segunda matriz `decoracao` só para enfeite: palmeira, mata, bananeira, arroz alto, estrada.
- Lama do curral: velocidade máxima cai para `VELOCIDADE_LAMA`.

### Luz e terço
- Luz suave: sombra com transparência por pixel e um degradê redondo carimbado em volta do jogador.
- O raio diminui perto do perigo mais próximo e é suavizado: `raio += (alvo - raio) * SUAVIZACAO`.
- Pontos de luz (`LUZES`) são seguros: dentro deles nada pega o jogador e aparece "Na luz, nada te pega".
- Reza do terço (Z ou clique no ícone): clarão dourado que mostra o mapa por `TEMPO_TERCO` segundos. Uma vez para o jogo todo. Só volta num jogo novo.
- O pulso (ESPAÇO) e o andar devagar (SHIFT) foram retirados para simplificar os controles.

### Perigos
- As cobras atacam o que faz barulho: velocidade acima de `VELOCIDADE_SEGURA`. Para passar, dê toques curtos nas setas.
- Cascavel: ESCONDIDA, ATENTA (chocalho), BOTE, RECUA. 1ª mordida envenena (luz pequena); 2ª no veneno é game over.
- Caninana: PATRULHA pela rota e PERSEGUINDO quando ouve. Encostar é game over.
- Vaca parida: QUIETA e BRAVA. Não sai do curral. Chifrada é game over.
- Mulher de branco: anda em volta da cruz no cemitério; chegar perto dá o susto (não mata).
- Bicicleta (E): fica pesada longe de onde foi pega; devolver depois de pesada mostra o homem (não mata).
- Laço (`T`): soltar alternando ESQUERDA e DIREITA antes do tempo acabar.
- Assombros (não matam): vulto (com a cara em tela cheia), lamparina falhando e sussurro num lado do fone. Sorteados sem repetir.

### Telas e controles
- Estados: MENU, HISTORIA, AVISO, JOGANDO, PRESO, SUSTO, ROSTO, MULHER, HOMEM, GAME_OVER, PASSAGEM, VITORIA.
- Pausa (P, ESC ou botão): continuar, recomeçar a fase (conta tentativa, não devolve o terço) ou recomeçar do início.
- Tentativas: cada começo de fase soma 1 na fase e 1 no total. Jogo novo zera as duas.
- Sons e sprites são provisórios, gerados por código. Trocar pelos definitivos com o mesmo nome.

### Versão web
- Uma cópia separada (`teki-projects/cocal-web`) roda no navegador pelo itch.io. O projeto da disciplina não muda por causa dela.

## Onde mudar o quê (para a defesa)

| Quero mudar | Constante ou linha | Arquivo |
| --- | --- | --- |
| Tamanho da janela | `LARGURA` e `ALTURA` | config.py |
| Velocidade do jogo | `FPS` | config.py |
| Cor do fundo | `COR_FUNDO` | config.py |
| Velocidade máxima do personagem | `VELOCIDADE_MAX` (maior = mais rápido) | config.py |
| Arranque (quão rápido ganha velocidade) | `ACELERACAO` | config.py |
| Quanto desliza ao soltar | `ATRITO` (menor = para mais rápido, 1 = nunca para) | config.py |
| Ritmo da animação de passos | `QUADROS_POR_PASSO` (menor = passos mais rápidos) | config.py |
| Velocidade mínima para animar | `VEL_MIN_ANIMACAO` | config.py |
| Tamanho dos blocos do mapa | `TAMANHO_BLOCO` | config.py |
| Onde o jogador começa | `INICIOS` | mapas.py |
| Cores do mapa | `COR_MATO`, `COR_TRILHA`, `COR_ARMADILHA`, `COR_SAIDA` | config.py |
| Tamanho da caixa de colisão | `TAMANHO_JOGADOR` | config.py |
| Tamanho da luz | `RAIOS_LUZ` (um por fase) | config.py |
| Quão escuro fica fora da luz | `ESCURIDAO` (255 = breu, 0 = sem escuro) | config.py |
| Suavidade da borda da luz | `NUCLEO_LUZ` (maior = borda mais dura), `ALCANCE_LUZ` (maior = some mais longe) | config.py |
| Luz mínima perto do perigo | `RAIO_MIN` | config.py |
| Distância em que a luz começa a diminuir | `DIST_MEDO` | config.py |
| Suavidade da luz | `SUAVIZACAO` (maior = muda mais rápido) | config.py |
| Pontos de luz seguros | `LUZES` | mapas.py |
| Volumes | `VOLUME_...` (0 a 1) | config.py |
| Tela cheia ou janela | `TELA_CHEIA` (True ou False) | config.py |
| Velocidade que não faz barulho | `VELOCIDADE_SEGURA` | config.py |
| Onde a cascavel fica | `CASCAVEIS` | mapas.py |
| Distância em que a cascavel fica atenta (chocalho) | `DIST_ATENTA` | config.py |
| Distância do bote | `DIST_BOTE` | config.py |
| Tempo de aviso antes do bote | `TEMPO_AVISO` | config.py |
| Velocidade e alcance do bote | `VELOCIDADE_BOTE`, `ALCANCE_BOTE` | config.py |
| Distância que conta como mordida | `DIST_MORDIDA` | config.py |
| Veneno (luz e duração) | `RAIO_VENENO`, `TEMPO_VENENO` | config.py |
| Piscada vermelha da mordida | `DURACAO_FLASH_MORDIDA`, `COR_MORDIDA` | config.py |
| Rota da caninana | `ROTAS_CANINANA` | mapas.py |
| Velocidade da caninana (patrulha e perseguição) | `VELOCIDADES_CANINANA`, `VELOCIDADE_PERSEGUICAO` | config.py |
| Distância em que a caninana ouve | `DIST_OUVIR` | config.py |
| Tempo de perseguição | `TEMPO_PERSEGUICAO` | config.py |
| Distância que conta como encostar | `DIST_TOQUE` | config.py |
| Tamanho do corpo da caninana | `TAMANHO_RASTRO`, `ESPACO_RASTRO` | config.py |
| Duração e zoom do susto | `DURACAO_SUSTO`, `ZOOM_INICIAL`, `ZOOM_FINAL`, `TREMOR_SUSTO` | config.py |
| Mensagens de derrota | `morrer(...)` em `Fase.atualizar()`; laço em `Jogo.atualizar()` | fase.py e jogo.py |
| Velocidade da animação da logo | `MS_POR_QUADRO_LOGO` (menor = mais rápida) | config.py |
| Tempo da logo aparecendo | `TEMPO_FADE_LOGO` (segundos) | config.py |
| Quando as opções do menu aparecem | `TEMPO_OPCOES` (segundos) | config.py |
| Posição da logo e das opções | `LOGO_Y`, `OPCAO_Y`, `ESPACO_OPCOES` | config.py |
| Textos do menu | `OPCOES_MENU` | config.py |
| Cores do menu | `COR_OPCAO`, `COR_OPCAO_SELECIONADA` | config.py |
| Onde ficam os pontos de assombro | letra `A` no mapa | mapas.py |
| Tipos de assombro e duração | `TIPOS_ASSOMBRO`, `DURACOES_ASSOMBRO` | config.py |
| Atraso antes do assombro | `ATRASO_MIN`, `ATRASO_MAX` | config.py |
| Intervalo dos assombros por tempo | `INTERVALOS_MIN`, `INTERVALOS_MAX` | config.py |
| Vulto (distância, tamanho, cor) | `DIST_VULTO`, `DESVIO_VULTO_Y`, `TAMANHO_VULTO`, `COR_VULTO` | config.py |
| Quanto a lamparina apaga | `FATOR_LUZ_MIN`, `FATOR_LUZ_MAX` | config.py |
| Volumes dos assombros | `VOLUME_VULTO`, `VOLUME_LAMPARINA`, `VOLUME_SUSSURRO` | config.py |
| Chance do vulto mostrar a cara | `CHANCE_ROSTO` (1.0 = sempre) | config.py |
| Duração, zoom e tremor da cara | `DURACAO_ROSTO`, `ZOOM_ROSTO_INICIAL`, `ZOOM_ROSTO_FINAL`, `TREMOR_ROSTO` | config.py |
| Volume do grito | `VOLUME_GRITO` | config.py |
| Cemitério (lápides e cruz) | letras `L` e `+` no mapa | mapas.py |
| Blocos que não dá para atravessar | `BLOCOS_SOLIDOS` | config.py |
| Caminho da mulher | `ROTAS_MULHER` | mapas.py |
| Velocidade da mulher | `VELOCIDADE_MULHER` | config.py |
| Distância que dispara o susto da mulher | `DIST_MULHER` | config.py |
| Quão visível ela é no escuro | `TRANSPARENCIA_MULHER` (0 a 255) | config.py |
| Flutuação | `FLUTUAR_ALTURA`, `FLUTUAR_VELOCIDADE` | config.py |
| Susto da mulher (tempo, zoom, tremor) | `DURACAO_SUSTO_MULHER`, `TEMPO_AVANCO`, `ZOOM_MULHER_INICIAL`, `ZOOM_MULHER_MEIO`, `CRESCIMENTO_MULHER`, `TREMOR_MULHER` | config.py |
| Braços e mãos do susto | `TEMPO_BRACOS`, `COTOVELO_X`, `COTOVELO_Y`, `MAO_ESQUERDA_Y`, `MAO_DIREITA_Y`, `ESCALA_MAO`, `GROSSURA_BRACO`, `COR_BRACO` | config.py |
| Volumes da mulher | `VOLUME_LAMENTO`, `VOLUME_GRITO_MULHER` | config.py |
| Quanto o arroz balança | `BALANCO_ARROZ`, `VELOCIDADE_BALANCO` | config.py |
| Onde fica a bicicleta | `BICICLETAS` | mapas.py |
| Velocidade da bicicleta leve e pesada | `VELOCIDADE_BICICLETA`, `VELOCIDADE_PESADA` | config.py |
| Distância até ficar pesada de vez | `DIST_PESO_MAX` | config.py |
| Quando o homem aparece na garupa | `PESO_FANTASMA`, `TRANSPARENCIA_FANTASMA`, `DESVIO_FANTASMA` | config.py |
| Distância para pegar e para devolver | `DIST_PEGAR`, `DIST_DEVOLVER` | config.py |
| Tecla da bicicleta | `pygame.K_e` em `tratar_tecla()` | jogo.py |
| Susto do homem | `DURACAO_SUSTO_HOMEM`, `TEMPO_SUBIDA`, `ZOOM_HOMEM`, `ANGULO_TORCAO`, `VELOCIDADE_TORCAO`, `TREMOR_HOMEM` | config.py |
| Posição da dica na tela | `DICA_Y` | config.py |
| Textos da história e do aviso | `TEXTO_HISTORIA`, `TITULO_AVISO`, `TEXTO_AVISO`, `TEXTO_TERCO` | config.py |
| Velocidade da digitação da história | `LETRAS_POR_SEGUNDO` | config.py |
| Volume da música de tensão | `VOLUME_TENSAO` | config.py |
| Tempo do clarão do terço | `TEMPO_TERCO`, `FADE_TERCO` | config.py |
| Cor e força do dourado | `COR_TERCO`, `BRILHO_TERCO` | config.py |
| Tecla do terço | `pygame.K_z` em `tratar_tecla()` | jogo.py |
| Botão do terço | `criar_botao_terco()` e `desenhar_terco()` | telas.py |
| Quantidade de usos do terço | `Terco` (`disponivel`) | terco.py |
| Quando o terço volta | `self.terco = Terco(...)` em `novo_jogo()` | jogo.py |
| Contagem de tentativas | `comecar_tentativa()` | jogo.py |
| Indicador de tentativas | `desenhar_tentativas()` | telas.py |
| Pausa (tecla e opções) | `pygame.K_p` em `tratar_evento()`, `criar_opcoes_pausa()` | jogo.py e telas.py |
| Curral (lama) | letra `C` no mapa | mapas.py |
| Velocidade na lama | `VELOCIDADE_LAMA` | config.py |
| Onde a vaca fica | `VACAS` | mapas.py |
| Vaca (velocidade, aviso, chifrada) | `VELOCIDADE_VACA`, `VELOCIDADE_VACA_CALMA`, `TEMPO_BUFAR`, `DIST_CHIFRE` | config.py |
| Cores do curral | `COR_LAMA`, `COR_POCA`, `COR_CERCA` | config.py |
| Frequência do "ei, ei, ei" | `EI_MIN`, `EI_MAX`, `VOLUME_EI` | config.py |
| Os mapas das 3 fases | `MAPAS` e `DECORACOES` | mapas.py |
| Bar, carro e casas | `CONSTRUCOES` | mapas.py |
| Nome de cada fase | `NOMES_FASES` | mapas.py |
| Dificuldade de cada fase | `RAIOS_LUZ`, `VELOCIDADES_CANINANA`, `INTERVALOS_MIN`, `INTERVALOS_MAX` | config.py |
| Paredão (alcance e volume) | `DIST_SOM_PAREDAO`, `VOLUME_PAREDAO` | config.py |
| Tempo da tela de passagem | `TEMPO_PASSAGEM` | config.py |
| Onde fica a saída | letra `S` no mapa | mapas.py |
| Tempo do amanhecer na vitória | `TEMPO_AMANHECER` (segundos) | config.py |
| Cor do amanhecer | `COR_AMANHECER` | config.py |
| Texto da vitória | `desenhar_vitoria()` | telas.py |
| Volume da vitória | `VOLUME_VITORIA` | config.py |
| Puxadas para soltar do laço | `FORCA_PARA_SOLTAR` | config.py |
| Tempo para soltar do laço | `TEMPO_ARMADILHA` (segundos) | config.py |
| Onde ficam as armadilhas | letra `T` no mapa | mapas.py |
| Barras da mini-missão | `MISSAO_Y`, `MISSAO_LARGURA`, `MISSAO_ALTURA`, `ESPACO_BARRAS`, `COR_FORCA`, `COR_TEMPO` | config.py |
| Volume da abertura e dos cliques do menu | `VOLUME_INTRO`, `VOLUME_NAVEGAR`, `VOLUME_CONFIRMAR` | config.py |
