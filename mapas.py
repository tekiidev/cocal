from config import BAR, CARRO, CASA, TAMANHO_BLOCO

MAPA_FASE_1 = [
    "####################",
    "#....#...A...#.....#",
    "#.WW.#.#####.#.###.#",
    "#.WW.#.#...#...#...#",
    "#.W.##.#.#.#####.###",
    "#.#....#.#.....#...#",
    "#.######.#####.###.#",
    "#....A.#.....#.....#",
    "######.#####.###.#.#",
    "#....#.#.A.#...#.#.#",
    "#.##.#.#.#.###.#.#.#",
    "#.#..T...#...#...#.#",
    "#.#.######.#.#####.#",
    "#...#......#......S#",
    "####################",
]

DECORACAO_FASE_1 = [
    "PMM.PPMM.M...MPMP.M.",
    "M.......RRR..M.....M",
    "M....M.MM.PM.M.PPP.M",
    ".....P.M.......P....",
    "M...MM.M...MM..M..P.",
    "P........P.....M....",
    "P.PM..MM.PM..M.PPM..",
    "M...RRRM...........M",
    "MPMP.MRPMMMM.PMP.P..",
    "M....B.PRRR....B.B.M",
    "..MB.B.PR.R..M.P.M.B",
    "P.M......B...B...P.B",
    "M.B.BBBBB..B.BBBMM.B",
    "...................B",
    "MP..P.P.MMM.PMPPMMMP",
]

MAPA_FASE_2 = [
    "####################",
    "#S.L.L.#.....#HHHH.#",
    "#..+...#.###.#HHHH.#",
    "#.L.L..#...#....HH.#",
    "#......##.#.##.....#",
    "####.#....#....#...#",
    "#....#........#....#",
    "#.........A##......#",
    "#.#.#.###....#.###.#",
    "#.#...#...##.#...#.#",
    "#.###.#.#..#.###.#.#",
    "#...#...#.T#.....#.#",
    "###.#####.##.#####.#",
    "#.........#........#",
    "####################",
]

DECORACAO_FASE_2 = [
    ".MP.PMMMPMM.P.P.M.PM",
    "P......M............",
    "M......P.....P.....P",
    "M......M...P.......P",
    "B......BB...BM.....M",
    "B.MM.B....B....B...M",
    "MEEEEBEEEEEEEE.EEEE.",
    "MEEEEEEEEEEMMEEEEEEB",
    "..M.B.MMM....B.M.B.B",
    "B.M...B...BB.B.....M",
    "M.PM....M..M.PM..M.P",
    "M...M...P..P.....M.M",
    "P.M.PPPPM.MM..M.MM..",
    "M.........P........M",
    ".PMPMP.P.PMPMMMPMP.M",
]

MAPA_FASE_3 = [
    "####################",
    "#...#.......#HHH..S#",
    "#.#.#.#####.#HHH.#.#",
    "#.#...#...#.#....#.#",
    "#.HHH##.#.#.##.###.#",
    "#.HHH##A#...#..#...#",
    "#CCCCC###.#.#.##.#.#",
    "#CCCCC#.#.#...#..#.#",
    "#CCCCC#.#.###.#.##.#",
    "##.####.#...#.#..#.#",
    "#..#....###.#.##.#.#",
    "#.##.##...#.#..T.#.#",
    "#.#...##.##.###.##.#",
    "#...#....#....A....#",
    "####################",
]

DECORACAO_FASE_3 = [
    "M.M..MMMMPPMMPPMMM.P",
    "P...M.......M......P",
    "P.M.M..MMP..........",
    "P.M...M...M.P....M.P",
    "M....MMRM.M.MP.MMM.M",
    "M....PMRM...M......M",
    "P.....MM..M.M.MM...M",
    "......P.M.P...M..M.M",
    "......P.P.PMM...PM..",
    "PM..MPM.M...M.M..P.M",
    "P..M....MM..P..P.M.M",
    "P.MM.MM.....P....M.P",
    "M.P...PM.PM.P.PRP..M",
    "P...M....P...RRR...M",
    "M.MPPP.MMMMMMM.PMMMM",
]

MAPAS = [MAPA_FASE_1, MAPA_FASE_2, MAPA_FASE_3]
DECORACOES = [DECORACAO_FASE_1, DECORACAO_FASE_2, DECORACAO_FASE_3]

NOMES_FASES = [
    "A mata e o açude",
    "A estrada do cemitério e o Bar da Oneide",
    "As fazendas do morro",
]

INICIOS = [[1, 1], [5, 17], [13, 1]]
CASCAVEIS = [[], [5, 10], [4, 15]]
BICICLETAS = [[], [6, 13], [13, 3]]
VACAS = [[], [], [8, 5]]

ROTAS_CANINANA = [
    [[10, 3], [10, 12]],
    [[3, 11], [11, 11]],
    [[9, 2], [9, 16]],
]
ROTAS_MULHER = [
    [],
    [[2, 2], [2, 6], [4, 6], [4, 2]],
    [[3, 7], [3, 9], [5, 9], [5, 7]],
]

CONSTRUCOES = [
    [],
    [[BAR, 1, 14], [CARRO, 3, 16]],
    [[CASA, 4, 2], [CASA, 1, 13]],
]
LUZES = [
    [],
    [[2, 15, 70], [3, 17, 90]],
    [[4, 1, 45], [2, 15, 45]],
]
PAREDOES = [[], [3, 17], []]


def centro_do_bloco(linha, coluna):
    meio = TAMANHO_BLOCO // 2
    return coluna * TAMANHO_BLOCO + meio, linha * TAMANHO_BLOCO + meio


def bloco_da_posicao(x, y):
    return int(y // TAMANHO_BLOCO), int(x // TAMANHO_BLOCO)
