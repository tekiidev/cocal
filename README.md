# Cocal

Jogo de terror 2D em Pygame. Atravesse a Mata dos Cocais no escuro, com uma luz que mal alcança os pés e uma reza que revela o caminho por um instante.

Projeto da P3 de Algoritmos 1 (UFMA). Autor: Felipe.

Todos os direitos reservados.

## Como rodar

1. Instale o Python 3.
2. Instale o Pygame: `pip install pygame`
3. Dentro da pasta do projeto: `python main.py`

## Estrutura

- `main.py` abre o Pygame e roda o loop principal.
- `jogo.py` recebe os comandos, troca de tela, controla a pausa e conta as tentativas.
- `fase.py` monta cada fase e coordena o jogador, os perigos, os laços e a saída.
- `jogador.py` cuida do movimento, das colisões e da bicicleta.
- `terco.py` controla o único uso da reza por partida.
- `perigos.py` reúne a caninana, a cascavel, a vaca e a mulher de branco. `assombros.py` cuida dos sustos e sons que surgem pelo caminho.
- `cenario.py` desenha o mapa, os personagens e a luz. `telas.py` desenha os menus, avisos e indicadores.
- `recursos.py` carrega as imagens e os sons.
- `config.py`: as constantes (velocidades, cores, tempos, volumes)
- `mapas.py`: os mapas das 3 fases e onde fica cada coisa em cada uma
- `sprites/`: imagens dos personagens
- `sons/`: efeitos sonoros
- `musica/`: trilha e sons de ambiente

## Controles

Menu:
- Setas ou W e S (ou o mouse): escolher
- ENTER, ESPAÇO ou clique: confirmar
- ESC: sair

Jogo:
- Setas ou WASD: andar
- E: pegar ou largar a bicicleta
- Z ou clique no terço no canto inferior esquerdo: rezar (uma vez por partida)
- P ou clique no botão no canto superior direito: pausar
- ESQUERDA e DIREITA alternadas: soltar o pé do laço
- ENTER: jogar de novo (no game over e na vitória)
- ESC: voltar ao menu

Perto das cobras, dê toques curtos nas teclas de direção e solte entre eles
para deixar o atrito reduzir a velocidade.

Na pausa, use o mouse ou as setas e ENTER. **Continuar** retoma de onde parou
e também funciona com P ou ESC. **Recomeçar a fase** soma uma tentativa e
preserva o uso do terço. **Recomeçar do início** começa uma nova partida na fase 1.
O tempo de pausa fica fora do tempo da travessia.

## Tentativas e terço

Cada vez que você começa uma fase, o jogo conta uma tentativa. Por exemplo, se você
perder uma vez na fase 1 e passar na segunda tentativa, a fase 2 começa com
`Tentativas da fase: 1 | Total: 3`. Uma nova partida reinicia os dois contadores.

O terço está disponível uma vez para as três fases. O ícone dourado fica cinza
depois do uso e só volta a ficar disponível ao começar uma nova partida.
