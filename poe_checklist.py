## Twister Overlay POE 2
## Desenvolvido por: Léo Ramalho - TwisterPOE
## Sinta-se livre para contribuir com este projeto, peço apenas que me credite como autor original.
##Obrigado à todos, bom jogo!

import tkinter as tk
from tkinter import ttk
import json
import os

discord_icon = None

# --- ARQUIVO DE SALVAMENTO ---
SAVE_FILE = "poe2_save_data.json"

# --- DADOS DOS ATOS ---
ACTS_DATA = {
    "Info": [
        ("Sobre o APP", "header", "#e8c366"),
        ("Twister Overlay™ POE 2", "text", "#ffffff"),
        ("Desenvolvido por: Léo Ramalho (TwisterPOE)", "text", "#ffffff"),
        ("Versão: 2.0.1", "text", "#ffffff"),

        ("Redes", "social", "#7289da"),
        
        ("★ Salvamento automático & Modo Foco!", "header", "#e8c366"),

        ("✓ Legenda de Cores", "header", "#e8c366"),
        ("Cinza: Objetivo Normal / Padrão", "text", "#cccccc"),
        ("Vermelho: Importante / Crítico", "text", "#ff5555"),
        ("Verde: Opcional / Side Quest", "text", "#55ff55"),
        ("Azul: Objetivo Único (Permanentes por liga)", "text", "#55bbff"),
        
        ("⚔︎ Modo Foco", "header", "#e8c366"),
        ("Clique no botão [▣] no topo para ativar.", "text", "#ffffff"),
        ("Use 'PULAR' para deixar a missão para o final do Ato.", "text", "#ffffff"),
        ("Funciona nas abas de ato e interlúdio", "text", "#ffffff"),

        ("⚠︎ Observações:", "header", "#e8c366"),
        ("Os objetivos únicos devem ser feitos apenas uma vez por liga.", "text", "#ffffff"),
        ("Na sua primeira campanha da liga, é essencial fazer TODOS os objetivos!", "text" , "#ffffff"),
        ("Se gostou do aplicativo, considere me apoiar deixando um like no YouTube e GitHub! ♥", "text", "#ffffff"),

        ("❤ Obrigado por usar o Twister Overlay™!", "header", "#e8c366"),
        ("Bom jogo, boa sorte e boa liga! (•◡•)/", "header", "#e8c366")
    ],
    "Ato 1": [
        ("ATO 1 - ACAMPAMENTO CLEARFELL", "header", "#e8c366"),
        ("Margem do Rio: Mate o Miller", "item", "#cccccc"),
        ("Acampamento Clearfell: Falar com NPCs", "item", "#cccccc"),
        ("Clearfell: Mate Beira (+10% Res. Gelo)", "item", "#ff5555"), 
        ("Clearfell: Baú Abandonado (Gema Hab.)", "item", "#55ff55"),
        ("Toca da Lama: Mate o Devorador", "item", "#cccccc"),
        ("Grelwood: Mate Areagne (Gema Hab.)", "item", "#55ff55"),
        ("Opcional: Ponto de Passagem (Grim Tangle)", "item", "#55ff55"), 
        ("Falar com Una -> Vale Vermelho", "item", "#cccccc"),
        ("Vale Vermelho: Mate o Rei da Ferrugem", "item", "#cccccc"),
        ("Voltar Clearfell: Ferreiro (Runas)", "item", "#cccccc"),
        ("Grelwood: Libertar Sin", "item", "#cccccc"),
        ("Voltar Clearfell: Fale com Una", "item", "#cccccc"),
        ("Emaranhado Sombrio: Matar Chefe", "item", "#cccccc"),
        ("Cemitério dos Eternos: Fale com Lachlann", "item", "#cccccc"),
        ("Tumba do Consorte: Tesouro (Gema Hab.)", "item", "#55ff55"),
        ("Tumba do Consorte: Mate Asinia", "item", "#cccccc"),
        ("Mausoléu: Mate Draven", "item", "#cccccc"),
        ("Cemitério dos Eternos: Mate Lachlann", "item", "#cccccc"),
        ("Campos de Caça: Pegue o Ponto de Passagem", "item", "#cccccc"),
        ("Voltar Clearfell (Entregar Missões)", "item", "#cccccc"),
        ("ATO 1 - CAMPOS DE CAÇA", "header", "#e8c366"),
        ("Freythorn: Rei das Brumas (+30 Espírito)", "item", "#ff5555"),
        ("Campos de Caça: Mate Crowbell (+2 Pontos)", "item", "#ff5555"),
        ("Campos de Caça: Ritual Driádico (Gema Hab.)", "item", "#55ff55"),
        ("Fazendas Ogham: Alaúde da Una (+2 Pontos)", "item", "#ff5555"),
        ("Vila Ogham: Oficina do Renly (Bancada de Reciclagem)", "item", "#55bbff"),
        ("Vila Ogham: Mate o Executor", "item", "#cccccc"),
        ("Muralhas da Mansão: Ponto de Passagem", "item", "#cccccc"),
        ("Voltar Clearfell (Entregar Missões)", "item", "#cccccc"),
        ("Mansão Ogham: Candlemass (+Vida)", "item", "#ff5555"),
        ("Mansão Ogham: Mate Geonor", "item", "#ff5555"),
        ("Clearfell: Fale com Sin -> Ato 2", "item", "#cccccc"),
    ],
    "Ato 2": [
        ("ATO 2 - CARAVANA ARDURA", "header", "#e8c366"),
        ("Arredores de Vastiri: Falar com Zarka", "item", "#cccccc"),
        ("Arredores de Vastiri: Mate o Rathbreaker", "item", "#cccccc"),
        ("Caravana Ardura: Falar com NPCs", "item", "#cccccc"),
        ("Pedreira Mawdun: Mate Rudja", "item", "#cccccc"),
        ("Portões Halani: Fale com NPC e volte", "item", "#cccccc"),
        ("Passagem do Traidor: Mate Balbala", "item", "#cccccc"),
        ("Portões Halani: Mate Jamanra", "item", "#cccccc"),
        ("Terras Baldias: Passagem Sem Luz (Abyss)", "item", "#55ff55"),
        ("Terras Baldias: Segredo da Efígie (Gema Sup)", "item", "#55ff55"),
        ("Poços de Ossos: Relíquia do Clã do Sol", "item", "#cccccc"),
        ("Poços de Ossos: Mate Iktab e Ekbab", "item", "#cccccc"),
        ("Volte para a Caravana Ardura", "item", "#cccccc"),
        ("Provação dos Sekhemas: Primeira ascendência", "item", "#55ff55"),
        ("KETH & TITÃS", "header", "#e8c366"),
        ("Keth: Mate Kabala (+2 Pontos)", "item", "#ff5555"),
        ("Cidade Perdida: Relíquia do Clã Kabala", "item", "#cccccc"),
        ("Santuários Enterrados: Mate Azarian (Essência Água)", "item", "#cccccc"),
        ("Vale dos Titãs: Altar da Relíquia (+Charm efe/dur)", "item", "#cccccc"),
        ("Gruta do Titã: Mate Zalmarath", "item", "#cccccc"),
        ("Ardura: Soar Trombeta", "item", "#cccccc"),
        ("DESHAR & FINAL", "header", "#e8c366"),
        ("Deshar: Dekhara Caído (+2 Pontos)", "item", "#ff5555"),
        ("Caminho do Luto: Urna Silenciosa (Gema Sup)", "item", "#55ff55"),
        ("Torres de Deshar: Irmãs (+10% Res. Raio)", "item", "#ff5555"),
        ("Torres de Deshar: Mate Tor Gul", "item", "#cccccc"),
        ("Encouraçado: Mate Jamanra", "item", "#ff5555"),
        ("Ardura: Fale com Sin & Asala -> Ato 3", "item", "#cccccc"),
    ],
    "Ato 3": [
        ("ATO 3 - ACAMPAMENTO ZIGURATE", "header", "#e8c366"),
        ("Pântano das Areias: Mate Rootdredge (Gema Hab.)", "item", "#55ff55"),
        ("Fogueira Orok: Orbe de Joalheiro Menor", "item", "#55ff55"),
        ("Acampamento Zigurate -> Falar com NPCs", "item", "#cccccc"),
        ("Ruínas da Selva: Mate Punho de Prata (+2 pts)", "item", "#ff5555"),
        ("Criptas de Veneno: Pegue os Venenos (Buffs)", "item", "#55ff55"),
        ("Terras Infestadas: Achar Ponto de Passagem", "item", "#cccccc"),
        ("Pântano Azak: Mate Ignagduk (+30 Espírito)", "item", "#ff5555"),
        ("Pântanos Quiméricos: Mate Xyclucian", "item", "#cccccc"),
        ("Templo do Caos: 2ª Ascendência", "item", "#55ff55"),
        ("JIQUANI & CIDADE", "header", "#e8c366"),
        ("Maquinário de Jiquani: Mandíbula Negra (Res. Fogo)", "item", "#ff5555"),
        ("Santuário de Jiquani: Mate Zicoatl", "item", "#cccccc"),
        ("Canais de Matlan: Drene a água", "item", "#cccccc"),
        ("Cidade Afogada -> Cofre Derretido", "item", "#55ff55"),
        ("Cofre Derretido: Mate Mektul (Bancada Reforja)", "item", "#55bbff"),
        ("NÃO PEGUE OS COGUMELOS", "header", "#e8c366"),
        ("Ápice da Imundície: Mate Rainha da Imundície", "item", "#cccccc"),
        ("Templo de Kopec: Mate Ketzuli", "item", "#cccccc"),
        ("FINAL ATO 3", "header", "#e8c366"),
        ("Utzaal: Mate Viper Napuatzi & Pegue Coração", "item", "#ff5555"),
        ("Aggorat -> Altar do Coração (+2 Pontos)", "item", "#ff5555"),
        ("Câmaras Negras: Mate Doryani", "item", "#cccccc"),
        ("Zigurate: Fale com Alva -> Ato 4", "item", "#cccccc"),
    ],
    "Ato 4": [
        ("ATO 4 - KINGSMARCH", "header", "#e8c366"),
        ("Kingsmarch: Falar com NPCs", "item", "#cccccc"),
        ("Ilha de Kin: Besta Cega (+2 Pontos)", "item", "#ff5555"),
        ("Ilha de Kin: Fragmento de Mapa", "item", "#ff5555"),
        ("Ilha de Kin: Cercado das Bestas (Gema Sup)", "item", "#55ff55"),
        ("Ilha de Kin: Fóssil (Joalheiro Menor)", "item", "#55ff55"),
        ("Tocas Vulcânicas: Mate Krutog", "item", "#cccccc"),
        ("Baía de Kedge: Fragmento de Mapa", "item", "#ff5555"),
        ("Baía de Kedge: Navio Abandonado (Joalheiro)", "item", "#55ff55"),
        ("Fim da Jornada: Mate Capitão Hartlin", "item", "#cccccc"),
        ("Prisão Abandonada: Chave/Capela (+Vida)", "item", "#ff5555"),
        ("Confinamento Solitário: Mate o Prisioneiro", "item", "#cccccc"),
        ("Olho de Hinekora -> Salões dos Mortos", "item", "#cccccc"),
        ("Salões dos Mortos: +5% Mana/Status/Passiva", "item", "#ff5555"),
        ("Whakapanu: Grande Branco (Barbatana)", "item", "#ff5555"),
        ("Whakapanu: Fragmento de Mapa", "item", "#ff5555"),
        ("Cavernas Cantantes: Mate Diamora", "item", "#cccccc"),
        ("Cavernas Cantantes: Amuleto Perolado", "item", "#55ff55"),
        ("Ilha Shrike: Fragmento de Mapa", "item", "#ff5555"),
        ("FINAL APÓS JUNTAR OS MAPAS", "header", "#e8c366"),
        ("Arastas: Mate Torvian", "item", "#cccccc"),
        ("A Escavação: Mate Benedictus", "item", "#cccccc"),
        ("Ngakanu -> Coração da Tribo", "item", "#cccccc"),
        ("Coração da Tribo: Mate Tavakai", "item", "#cccccc"),
    ],
    "Interlúdio": [
        ("INTERLÚDIO", "header", "#e8c366"),
        ("MALDIÇÃO DE HOLTEN", "header", "#e8c366"),
        ("Fazendas Queimadas: Mate Isolde e Heldra", "item", "#cccccc"),
        ("Pedras de Serle: Mate Siora", "item", "#cccccc"),
        ("Holten: Barqueiro (Vende Runas por Ouro!)", "item", "#55bbff"),
        ("Wolvenhold: Mate Oswin (+2 Pontos)", "item", "#ff5555"),
        ("Propriedade Holten: Thane Wulfric e Lady Elyswyth", "item", "#cccccc"),
        ("A BARYA ROUBADA", "header", "#e8c366"),
        ("Cruzamento Khari: Skullmaw (+5% Vida)", "item", "#ff5555"),
        ("Cruzamento Khari: Mate Atkhi e Anundr", "item", "#cccccc"),
        ("Santuário Sel Khari: Mate Elzarah", "item", "#cccccc"),
        ("Portões Galai: Mate Vornas", "item", "#cccccc"),
        ("Qimah: Pilar de Orbala (Buffs)", "item", "#ff5555"),
        ("Reservatório Qimah: Mate Azmadi", "item", "#cccccc"),
        ("CONTINGÊNCIA DE DORYANI", "header", "#e8c366"),
        ("Floresta das Cinzas: Monumento (Habilidade)", "item", "#55ff55"),
        ("Vila Kriar: Mate Lythara (+40 Espírito)", "item", "#ff5555"),
        ("Lago Glacial: Mate Rakkar", "item", "#cccccc"),
        ("Cavernas Uivantes: Mate Yeti (+2 Pontos)", "item", "#ff5555"),
        ("Picos Kriar: Ancião (Item Único)", "item", "#55ff55"),
        ("Ravina Gravada: Mate Stormgore", "item", "#cccccc"),
        ("Cofre Cuachic: Mate Zelina e Zolin", "item", "#cccccc"),
        ("Kingsmarch: Entregue missões (+2 pts)", "item", "#ff5555"),
        ("CHEGOU NO ENDGAME! BOA SORTE!", "header", "#e8c366"),
    ]
}


# --- DADOS DOS DETALHES ---
DETAILS_DATA = {
    ("Ato 1", 1): {
        "titulo": "Margem do Rio: Mate o Miller",
        "descricao": (
            "- Área: Margem do Rio (Riverbank)\n"
            "- Objetivo: Completar a quest 'Mercy for the Miller'.\n"
            "- Ação: Derrotar o chefe Bloated Miller.\n"
            "- Recompensa/Progresso: Libera o caminho para Clearfell e continua a história principal."
        )
    },

    ("Ato 1", 2): {
        "titulo": "Acampamento Clearfell: Falar com NPCs",
        "descricao": (
            "- Área: Acampamento Clearfell (Clearfell Encampment)\n"
            "- Objetivo: Entrar no acampamento após derrotar o Bloated Miller e falar com Renly perto do waypoint.\n"
            "- Recompensa/Progresso: Completa a quest inicial, libera a cidade e permite pegar quests principais e secundárias com Renly, Una, Finn, etc."
        )
    },

    ("Ato 1", 3): {
        "titulo": "Clearfell: Mate Beira (+10% Res. Gelo)",
        "descricao": (
            "- Área: Clearfell\n"
            "- Objetivo: Encontrar e derrotar Beira of the Rotten Pack (chefe opcional de gelo).\n"
            "- Recompensa/Progresso: Concede um bônus permanente de +10% de resistência a gelo ao derrotá-la pela primeira vez."
        )
    },

    ("Ato 1", 4): {
        "titulo": "Clearfell: Baú Abandonado (Gema Hab.)",
        "descricao": (
            "- Área: Clearfell\n"
            "- Objetivo: Localizar o Baú Abandonado escondido na área.\n"
            "- Recompensa/Progresso: Garante uma gema de habilidade extra no início da campanha."
        )
    },

    ("Ato 1", 5): {
        "titulo": "Toca da Lama: Mate o Devorador",
        "descricao": (
            "- Área: Toca da Lama\n"
            "- Objetivo: Avançar até o final da caverna e derrotar o Devorador.\n"
            "- Recompensa/Progresso: Chefe obrigatório que faz parte da progressão principal do Ato 1."
        )
    },

    ("Ato 1", 6): {
        "titulo": "Grelwood: Mate Areagne (Gema Hab.)",
        "descricao": (
            "- Área: Grelwood\n"
            "- Objetivo: Localizar a cabana da bruxa, iniciar o encontro e derrotar Areagne.\n"
            "- Recompensa/Progresso: Entrega uma gema de habilidade ao concluir o encontro."
        )
    },

    ("Ato 1", 7): {
        "titulo": "Opcional: Ponto de Passagem (Grim Tangle)",
        "descricao": (
            "- Área: Grim Tangle\n"
            "- Objetivo: Ativar o waypoint opcional da área.\n"
            "- Recompensa/Progresso: Facilita o retorno futuro ao Cemitério dos Eternos e outras zonas conectadas."
        )
    },

    ("Ato 1", 8): {
        "titulo": "Falar com Una -> Vale Vermelho",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Falar com Una após avançar por Grelwood.\n"
            "- Recompensa/Progresso: Atualiza a missão e libera o caminho para o Vale Vermelho."
        )
    },

    ("Ato 1", 9): {
        "titulo": "Vale Vermelho: Mate o Rei da Ferrugem",
        "descricao": (
            "- Área: Vale Vermelho\n"
            "- Objetivo: Avançar pela área até alcançar e derrotar o Rei da Ferrugem.\n"
            "- Recompensa/Progresso: Chefe principal ligado à corrupção de ferrugem, necessário para seguir a campanha."
        )
    },

    ("Ato 1", 10): {
        "titulo": "Voltar Clearfell: Ferreiro (Runas)",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Falar com o ferreiro após limpar o Vale Vermelho.\n"
            "- Recompensa/Progresso: Libera o aprendizado e a manipulação de runas nos equipamentos."
        )
    },

    ("Ato 1", 11): {
        "titulo": "Grelwood: Libertar Sin",
        "descricao": (
            "- Área: Grelwood\n"
            "- Objetivo: Seguir os marcadores de missão até o evento onde Sin está preso e libertá-lo.\n"
            "- Recompensa/Progresso: Avança a história envolvendo Sin, personagem importante que retorna em atos posteriores."
        )
    },

    ("Ato 1", 12): {
        "titulo": "Voltar Clearfell: Fale com Una",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Falar com Una após libertar Sin para atualizar as quests.\n"
            "- Recompensa/Progresso: Garante XP, possíveis itens e continuidade da campanha principal."
        )
    },

    ("Ato 1", 13): {
        "titulo": "Emaranhado Sombrio: Matar Chefe",
        "descricao": (
            "- Área: Emaranhado Sombrio\n"
            "- Objetivo: Explorar a zona até o final e derrotar o chefe local.\n"
            "- Recompensa/Progresso: Faz parte da sequência de limpeza das áreas em torno de Clearfell."
        )
    },

    ("Ato 1", 14): {
        "titulo": "Cemitério dos Eternos: Fale com Lachlann",
        "descricao": (
            "- Área: Cemitério dos Eternos\n"
            "- Objetivo: Encontrar e conversar com Lachlann no cemitério.\n"
            "- Recompensa/Progresso: Inicia a cadeia de quests envolvendo túmulos e a família do Pretor."
        )
    },

    ("Ato 1", 15): {
        "titulo": "Tumba do Consorte: Tesouro (Gema Hab.)",
        "descricao": (
            "- Área: Tumba do Consorte\n"
            "- Objetivo: Explorar a dungeon e localizar o baú ou tesouro especial.\n"
            "- Recompensa/Progresso: Concede uma gema de habilidade extra ao encontrar o tesouro."
        )
    },

    ("Ato 1", 16): {
        "titulo": "Tumba do Consorte: Mate Asinia",
        "descricao": (
            "- Área: Tumba do Consorte\n"
            "- Objetivo: Avançar até o final da tumba e derrotar Asinia, a Consorte do Pretor.\n"
            "- Recompensa/Progresso: Progride a cadeia de quests ligada ao Cemitério dos Eternos."
        )
    },

    ("Ato 1", 17): {
        "titulo": "Mausoléu: Mate Draven",
        "descricao": (
            "- Área: Mausoléu\n"
            "- Objetivo: Explorar o mausoléu e derrotar Draven, o Pretor Eterno.\n"
            "- Recompensa/Progresso: Complementa a narrativa iniciada no Cemitério dos Eternos e avança a quest da família do Pretor."
        )
    },

    ("Ato 1", 18): {
        "titulo": "Cemitério dos Eternos: Mate Lachlann",
        "descricao": (
            "- Área: Cemitério dos Eternos\n"
            "- Objetivo: Retornar após concluir a Tumba do Consorte e o Mausoléu para enfrentar a forma corrompida de Lachlann.\n"
            "- Recompensa/Progresso: Conclui a cadeia de quests do Cemitério dos Eternos."
        )
    },

    ("Ato 1", 19): {
        "titulo": "Campos de Caça: Pegue o Ponto de Passagem",
        "descricao": (
            "- Área: Campos de Caça (Hunting Grounds)\n"
            "- Objetivo: Entrar na área e ativar o waypoint o quanto antes.\n"
            "- Recompensa/Progresso: Facilita o deslocamento em uma região perigosa que funciona como hub para encontros opcionais como Crowbell e o acesso a Freythorn."
        )
    },

    ("Ato 1", 20): {
        "titulo": "Voltar Clearfell (Entregar Missões)",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Retornar após explorar Cemitério dos Eternos e Campos de Caça para entregar todas as missões pendentes.\n"
            "- Recompensa/Progresso: Garante XP, itens e gemas, preparando o personagem para a parte final do Ato 1."
        )
    },
    
    ("Ato 1", 22): {
        "titulo": "Freythorn: Rei das Brumas (+30 Espírito)",
        "descricao": (
            "- Área: Freythorn (Rei das Brumas)\n"
            "- Objetivo: Completar os rituais na área e derrotar o Rei das Brumas.\n"
            "- Recompensa/Progresso: Garante um item de crânio especial que, ao ser usado, concede +30 de Espírito permanente ao personagem."
        )
    },

    ("Ato 1", 23): {
        "titulo": "Campos de Caça: Mate Crowbell (+2 Pontos)",
        "descricao": (
            "- Área: Campos de Caça (Hunting Grounds)\n"
            "- Objetivo: Localizar e derrotar Crowbell, um chefe oculto que foge quando está com pouca vida.\n"
            "- Recompensa/Progresso: Concede um livro que dá +2 pontos de especialização de arma (passive skill points de arma)."
        )
    },

    ("Ato 1", 24): {
        "titulo": "Campos de Caça: Ritual Driádico (Gema Hab.)",
        "descricao": (
            "- Área: Campos de Caça (Hunting Grounds)\n"
            "- Objetivo: Encontrar e completar o Ritual Driádico na área.\n"
            "- Recompensa/Progresso: Entrega uma gema de habilidade adicional como recompensa do ritual."
        )
    },

    ("Ato 1", 25): {
        "titulo": "Fazendas Ogham: Alaúde da Una (+2 Pontos)",
        "descricao": (
            "- Área: Fazendas Ogham (Ogham Farmlands)\n"
            "- Objetivo: Localizar a casa de Una nas fazendas e recuperar o Alaúde dela (quest The Lost Lute).\n"
            "- Recompensa/Progresso: Ao devolver o Alaúde para Una em Clearfell, você recebe um livro que concede +2 pontos de especialização de arma."
        )
    },

    ("Ato 1", 26): {
        "titulo": "Vila Ogham: Oficina do Renly (Bancada de Reciclagem)",
        "descricao": (
            "- Área: Vila Ogham\n"
            "- Objetivo: Avançar até a Vila Ogham e encontrar a oficina de Renly.\n"
            "- Recompensa/Progresso: Desbloqueia a bancada de reciclagem (crafting/reciclagem), permitindo manipular melhor itens e recursos."
        )
    },

    ("Ato 1", 27): {
        "titulo": "Vila Ogham: Mate o Executor",
        "descricao": (
            "- Área: Vila Ogham\n"
            "- Objetivo: Derrotar o Executor que aparece como chefe ou mini-chefe na vila.\n"
            "- Recompensa/Progresso: Avança a história local da vila e a limpeza da região ocupada."
        )
    },

    ("Ato 1", 28): {
        "titulo": "Muralhas da Mansão: Ponto de Passagem",
        "descricao": (
            "- Área: Muralhas da Mansão Ogham\n"
            "- Objetivo: Chegar às muralhas que cercam a mansão e ativar o waypoint.\n"
            "- Recompensa/Progresso: Facilita o retorno direto à entrada da mansão para enfrentar os próximos chefes."
        )
    },

    ("Ato 1", 29): {
        "titulo": "Voltar Clearfell (Entregar Missões)",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Retornar ao acampamento e entregar as missões ligadas às Fazendas Ogham, Vila Ogham e Freythorn.\n"
            "- Recompensa/Progresso: Garante XP, itens e possíveis gemas antes dos encontros finais da mansão."
        )
    },

    ("Ato 1", 30): {
        "titulo": "Mansão Ogham: Candlemass (+Vida)",
        "descricao": (
            "- Área: Mansão Ogham\n"
            "- Objetivo: Explorar a mansão até encontrar o encontro de Candlemass.\n"
            "- Recompensa/Progresso: Concede um bônus permanente de vida máxima ao concluir o evento/chefão de Candlemass."
        )
    },

    ("Ato 1", 31): {
        "titulo": "Mansão Ogham: Mate Geonor",
        "descricao": (
            "- Área: Mansão Ogham\n"
            "- Objetivo: Avançar até o final da mansão e derrotar Geonor, o chefe principal da área.\n"
            "- Recompensa/Progresso: Conclui o arco da Mansão Ogham e libera a transição final do Ato 1 em direção ao Ato 2."
        )
    },

    ("Ato 1", 32): {
        "titulo": "Clearfell: Fale com Sin -> Ato 2",
        "descricao": (
            "- Área: Acampamento Clearfell\n"
            "- Objetivo: Retornar a Clearfell após concluir a Mansão Ogham e falar com Sin.\n"
            "- Recompensa/Progresso: Finaliza o Ato 1 e libera a passagem para o Ato 2 da campanha."
        )
    },

        ("Ato 2", 1): {
        "titulo": "Arredores de Vastiri: Falar com Zarka",
        "descricao": (
            "- Área: Arredores de Vastiri (Vastiri Outskirts)\n"
            "- Objetivo: Aproximar-se da caravana e falar com Zarka assim que chegar aos arredores.\n"
            "- Recompensa/Progresso: Desbloqueia o acesso à Caravana Ardura e inicia o progresso do Ato 2."
        )
    },

    ("Ato 2", 2): {
        "titulo": "Arredores de Vastiri: Mate o Rathbreaker",
        "descricao": (
            "- Área: Arredores de Vastiri (zona de combate)\n"
            "- Objetivo: Explorar a parte externa até encontrar e derrotar Rathbreaker, o chefe hiena.\n"
            "- Recompensa/Progresso: Completa a quest de entrada do ato e permite avançar com a caravana Ardura."
        )
    },

    ("Ato 2", 3): {
        "titulo": "Caravana Ardura: Falar com NPCs",
        "descricao": (
            "- Área: Caravana Ardura\n"
            "- Objetivo: Falar com os NPCs centrais da caravana (Zarka, Asala, Risu, etc.).\n"
            "- Recompensa/Progresso: Desbloqueia quests de história e side quests que enviam para Mawdun, Halani e outras áreas."
        )
    },

    ("Ato 2", 4): {
        "titulo": "Pedreira Mawdun: Mate Rudja",
        "descricao": (
            "- Área: Pedreira/Mina Mawdun\n"
            "- Objetivo: Seguir pela pedreira até acessar a Mina Mawdun e derrotar Rudja, the Dread Engineer.\n"
            "- Recompensa/Progresso: Libera Risu, avança a quest ligada à corrupção e desbloqueia novos destinos na caravana."
        )
    },

    ("Ato 2", 5): {
        "titulo": "Portões Halani: Fale com NPC e volte",
        "descricao": (
            "- Área: Portões Halani (Halani Gates)\n"
            "- Objetivo: Viajar até os Portões Halani, falar com o NPC guardião e depois retornar à caravana.\n"
            "- Recompensa/Progresso: Atualiza o progresso de viagem pelo deserto e prepara o encontro com Balbala e Jamanra."
        )
    },

    ("Ato 2", 6): {
        "titulo": "Passagem do Traidor: Mate Balbala",
        "descricao": (
            "- Área: Passagem do Traidor (Traitor's Passage)\n"
            "- Objetivo: Avançar pela passagem e derrotar Balbala.\n"
            "- Recompensa/Progresso: Parte da sequência que culmina em Jamanra e na limpeza da região de Halani."
        )
    },

    ("Ato 2", 7): {
        "titulo": "Portões Halani: Mate Jamanra",
        "descricao": (
            "- Área: Portões Halani (Halani Gates)\n"
            "- Objetivo: Enfrentar Jamanra, the Abomination, o chefe principal da região.\n"
            "- Recompensa/Progresso: Avança fortemente a campanha e libera o caminho para as Terras Baldias e o restante do ato."
        )
    },

    ("Ato 2", 8): {
        "titulo": "Terras Baldias: Passagem Sem Luz (Abyss)",
        "descricao": (
            "- Área: Terras Baldias (Wasteland)\n"
            "- Objetivo: Encontrar a Passagem Sem Luz (encontro de Abyss) e completá-la se desejar.\n"
            "- Recompensa/Progresso: Conteúdo opcional de loot/experiência, sem impacto direto na história principal."
        )
    },

    ("Ato 2", 9): {
        "titulo": "Terras Baldias: Segredo da Efígie (Gema Sup)",
        "descricao": (
            "- Área: Terras Baldias (Wasteland)\n"
            "- Objetivo: Completar a interação/quest do Segredo da Efígie.\n"
            "- Recompensa/Progresso: Garante uma gema de suporte (Gema Sup) como recompensa."
        )
    },

    ("Ato 2", 10): {
        "titulo": "Poços de Ossos: Relíquia do Clã do Sol",
        "descricao": (
            "- Área: Poços de Ossos (Bone Pits)\n"
            "- Objetivo: Explorar os Poços de Ossos até encontrar a Relíquia do Clã do Sol.\n"
            "- Recompensa/Progresso: Necessária para completar a quest de relíquias do Clã do Sol."
        )
    },

    ("Ato 2", 11): {
        "titulo": "Poços de Ossos: Mate Iktab e Ekbab",
        "descricao": (
            "- Área: Poços de Ossos (Bone Pits)\n"
            "- Objetivo: Derrotar os chefes Iktab e Ekbab dentro da área.\n"
            "- Recompensa/Progresso: Conclui a parte de combate da região e avança a quest ligada ao Clã do Sol."
        )
    },

    ("Ato 2", 12): {
        "titulo": "Volte para a Caravana Ardura",
        "descricao": (
            "- Área: Caravana Ardura\n"
            "- Objetivo: Retornar à caravana após concluir Poços de Ossos e Terras Baldias.\n"
            "- Recompensa/Progresso: Entregar quests, receber recompensas e abrir o acesso à Provação dos Sekhemas."
        )
    },

    ("Ato 2", 13): {
        "titulo": "Provação dos Sekhemas: Primeira ascendência",
        "descricao": (
            "- Área: Provação dos Sekhemas\n"
            "- Objetivo: Completar o desafio/templo da Provação dos Sekhemas.\n"
            "- Recompensa/Progresso: Concede a primeira Ascendência do personagem, um grande pico de poder."
        )
    },


    ("Ato 2", 15): {
        "titulo": "Keth: Mate Kabala (+2 Pontos)",
        "descricao": (
            "- Área: Keth\n"
            "- Objetivo: Localizar Keth e derrotar Kabala.\n"
            "- Recompensa/Progresso: Entrega um livro de especialização que concede +2 Weapon Set Passive Skill Points."
        )
    },

    ("Ato 2", 16): {
        "titulo": "Cidade Perdida: Relíquia do Clã Kabala",
        "descricao": (
            "- Área: Cidade Perdida (Lost City)\n"
            "- Objetivo: Explorar a Cidade Perdida até encontrar a Relíquia do Clã Kabala.\n"
            "- Recompensa/Progresso: Necessária para completar a quest de relíquias Kabala e o arco de Keth & Titãs."
        )
    },

    ("Ato 2", 17): {
        "titulo": "Santuários Enterrados: Mate Azarian (Essência Água)",
        "descricao": (
            "- Área: Santuários Enterrados (Buried Shrines)\n"
            "- Objetivo: Completar a área e derrotar Azarian, o Filho Renegado.\n"
            "- Recompensa/Progresso: Concede a Essência da Água e avança a quest relacionada a Azarian."
        )
    },

    ("Ato 2", 18): {
        "titulo": "Vale dos Titãs: Altar da Relíquia (+Charm efe/dur)",
        "descricao": (
            "- Área: Vale dos Titãs (Valley of the Titans)\n"
            "- Objetivo: Encontrar o Altar da Relíquia e escolher o bônus para o charm.\n"
            "- Recompensa/Progresso: Concede efeito/duração extra em charms, funcionando como bônus permanente de campanha."
        )
    },

    ("Ato 2", 19): {
        "titulo": "Gruta do Titã: Mate Zalmarath",
        "descricao": (
            "- Área: Gruta do Titã (Titan Grotto)\n"
            "- Objetivo: Explorar a Gruta do Titã e derrotar Zalmarath, the Colossus.\n"
            "- Recompensa/Progresso: Avança a linha dos Titãs e encerra o arco de combate dessa região."
        )
    },

    ("Ato 2", 20): {
        "titulo": "Ardura: Soar Trombeta",
        "descricao": (
            "- Área: Caravana Ardura / Portões Halani\n"
            "- Objetivo: Receber a Trombeta dos Vastiri e usá-la no ponto indicado para dispersar a tempestade de areia.\n"
            "- Recompensa/Progresso: Limpa a tempestade e abre o caminho para Deshar e as áreas finais do Ato 2."
        )
    },


    ("Ato 2", 22): {
        "titulo": "Deshar: Dekhara Caído (+2 Pontos)",
        "descricao": (
            "- Área: Deshar\n"
            "- Objetivo: Encontrar o Dekhara Caído e interagir com ele.\n"
            "- Recompensa/Progresso: Concede +2 Weapon Set Passive Skill Points como recompensa de quest."
        )
    },

    ("Ato 2", 23): {
        "titulo": "Caminho do Luto: Urna Silenciosa (Gema Sup)",
        "descricao": (
            "- Área: Caminho do Luto (Path of Mourning)\n"
            "- Objetivo: Localizar a Urna Silenciosa ao longo do caminho.\n"
            "- Recompensa/Progresso: Garante uma gema de suporte (Gema Sup) como recompensa da quest."
        )
    },

    ("Ato 2", 24): {
        "titulo": "Torres de Deshar: Irmãs (+10% Res. Raio)",
        "descricao": (
            "- Área: Torres de Deshar\n"
            "- Objetivo: Completar o encontro com as Irmãs nas torres.\n"
            "- Recompensa/Progresso: Concede um bônus permanente de +10% de resistência a raio."
        )
    },

    ("Ato 2", 25): {
        "titulo": "Torres de Deshar: Mate Tor Gul",
        "descricao": (
            "- Área: Torres de Deshar\n"
            "- Objetivo: Subir as torres e derrotar Tor Gul.\n"
            "- Recompensa/Progresso: Avança a história da região e prepara o acesso ao Encouraçado."
        )
    },

    ("Ato 2", 26): {
        "titulo": "Encouraçado: Mate Jamanra",
        "descricao": (
            "- Área: Encouraçado (Dreadnought / Ship)\n"
            "- Objetivo: Enfrentar Jamanra, the Abomination, em sua forma final no encouraçado.\n"
            "- Recompensa/Progresso: Conclusão do grande chefe do Ato 2 e encerramento do arco principal de Jamanra."
        )
    },

    ("Ato 2", 27): {
        "titulo": "Ardura: Fale com Sin & Asala -> Ato 3",
        "descricao": (
            "- Área: Caravana Ardura\n"
            "- Objetivo: Após derrotar Jamanra, retornar à caravana e falar com Sin e Sekhema Asala.\n"
            "- Recompensa/Progresso: Finaliza o Ato 2 e libera a viagem para o Ato 3 da campanha."
        )
    },
    
    ("Ato 3", 1): {
        "titulo": "Pântano das Areias: Mate Rootdredge (Gema Hab.)",
        "descricao": (
            "- Área: Pântano das Areias (Sandswept Marsh)\n"
            "- Objetivo: Explorar o pântano até encontrar e derrotar Rootdredge.\n"
            "- Recompensa/Progresso: Garante uma Uncut Skill Gem como recompensa inicial contra esse chefe opcional de ato 3."
        )
    },

    ("Ato 3", 2): {
        "titulo": "Fogueira Orok: Orbe de Joalheiro Menor",
        "descricao": (
            "- Área: Fogueira Orok\n"
            "- Objetivo: Localizar a fogueira especial de Orok na região inicial do ato.\n"
            "- Recompensa/Progresso: Entrega um Orbe de Joalheiro menor, ajudando no gerenciamento de sockets dos itens."
        )
    },

    ("Ato 3", 3): {
        "titulo": "Acampamento Zigurate -> Falar com NPCs",
        "descricao": (
            "- Área: Acampamento Zigurate (Ziggurat Encampment)\n"
            "- Objetivo: Chegar ao acampamento, falar com os NPCs principais e pegar as quests de história e side quests.\n"
            "- Recompensa/Progresso: Desbloqueia linhas de missão que enviam para Ruínas da Selva, Criptas de Veneno, Pântano Azak e outras áreas."
        )
    },

    ("Ato 3", 4): {
        "titulo": "Ruínas da Selva: Mate Punho de Prata (+2 pts)",
        "descricao": (
            "- Área: Ruínas da Selva (Jungle Ruins)\n"
            "- Objetivo: Explorar as ruínas até enfrentar Punho de Prata (Mighty Silverfist) e derrotá-lo.\n"
            "- Recompensa/Progresso: Concede um livro de especialização que dá +2 Weapon Set Passive Skill Points."
        )
    },

    ("Ato 3", 5): {
        "titulo": "Criptas de Veneno: Pegue os Venenos (Buffs)",
        "descricao": (
            "- Área: Criptas de Veneno (Venom Crypts)\n"
            "- Objetivo: Completar o conteúdo da área e interagir com os Venenos especiais.\n"
            "- Recompensa/Progresso: Permite escolher entre buffs como limiar de atordoamento, limiar de ailments elementais ou regeneração de mana."
        )
    },

    ("Ato 3", 6): {
        "titulo": "Terras Infestadas: Achar Ponto de Passagem",
        "descricao": (
            "- Área: Terras Infestadas (Infested Barrens)\n"
            "- Objetivo: Entrar na área e priorizar encontrar e ativar o waypoint.\n"
            "- Recompensa/Progresso: Facilita o retorno à região que conecta para o Pântano Azak e outras zonas da parte central do ato."
        )
    },

    ("Ato 3", 7): {
        "titulo": "Pântano Azak: Mate Ignagduk (+30 Espírito)",
        "descricao": (
            "- Área: Pântano Azak (Azak Bog)\n"
            "- Objetivo: Localizar Ignagduk, the Bog Witch, e derrotá-la.\n"
            "- Recompensa/Progresso: Ao consumir o Gemrot Skull obtido, o personagem recebe +30 de Espírito permanente."
        )
    },

    ("Ato 3", 8): {
        "titulo": "Pântanos Quiméricos: Mate Xyclucian",
        "descricao": (
            "- Área: Pântanos Quiméricos\n"
            "- Objetivo: Explorar a área até encontrar e derrotar Xyclucian.\n"
            "- Recompensa/Progresso: Avança uma linha de side quest e limpa uma zona perigosa com monstros híbridos."
        )
    },

    ("Ato 3", 9): {
        "titulo": "Templo do Caos: 2ª Ascendência",
        "descricao": (
            "- Área: Templo do Caos\n"
            "- Objetivo: Completar o conteúdo do templo e seus desafios internos.\n"
            "- Recompensa/Progresso: Concede a segunda Ascendência do personagem, outro grande salto de poder."
        )
    },

    ("Ato 3", 11): {
        "titulo": "Maquinário de Jiquani: Mandíbula Negra (Res. Fogo)",
        "descricao": (
            "- Área: Maquinário de Jiquani (Jiquani's Machinarium)\n"
            "- Objetivo: Enfrentar e derrotar Mandíbula Negra, o Remanescente (Blackjaw, the Remnant).\n"
            "- Recompensa/Progresso: Concede um bônus permanente de +10% de resistência a fogo ao completar o encontro."
        )
    },

    ("Ato 3", 12): {
        "titulo": "Santuário de Jiquani: Mate Zicoatl",
        "descricao": (
            "- Área: Santuário de Jiquani (Jiquani's Sanctum)\n"
            "- Objetivo: Avançar pelo santuário e derrotar Zicoatl.\n"
            "- Recompensa/Progresso: Garante uma skill gem de nível mais alto e avança a história da civilização de Jiquani."
        )
    },

    ("Ato 3", 13): {
        "titulo": "Canais de Matlan: Drene a água",
        "descricao": (
            "- Área: Canais de Matlan (Matlan Canals)\n"
            "- Objetivo: Interagir com mecanismos e válvulas para drenar a água dos canais.\n"
            "- Recompensa/Progresso: Abre acesso à Cidade Afogada e ao Cofre Derretido, prosseguindo a campanha."
        )
    },

    ("Ato 3", 14): {
        "titulo": "Cidade Afogada -> Cofre Derretido",
        "descricao": (
            "- Área: Cidade Afogada (Drowned City)\n"
            "- Objetivo: Cruzar a Cidade Afogada em direção ao Cofre Derretido.\n"
            "- Recompensa/Progresso: Prepara o encontro com Mektul e o desbloqueio de novas opções de reforja."
        )
    },

    ("Ato 3", 15): {
        "titulo": "Cofre Derretido: Mate Mektul (Bancada Reforja)",
        "descricao": (
            "- Área: Cofre Derretido (Melted Vault)\n"
            "- Objetivo: Avançar até o final do cofre e derrotar Mektul.\n"
            "- Recompensa/Progresso: Desbloqueia a bancada de reforja (craft de reforja) e entrega loot significativo."
        )
    },

    ("Ato 3", 17): {
        "titulo": "Ápice da Imundície: Mate Rainha da Imundície",
        "descricao": (
            "- Área: Ápice da Imundície (Apex of Filth)\n"
            "- Objetivo: Subir até o ápice e derrotar a Rainha da Imundície.\n"
            "- Recompensa/Progresso: Remove uma grande fonte de corrupção da região e empurra a história para sua reta final."
        )
    },

    ("Ato 3", 18): {
        "titulo": "Templo de Kopec: Mate Ketzuli",
        "descricao": (
            "- Área: Templo de Kopec\n"
            "- Objetivo: Explorar o templo e derrotar Ketzuli.\n"
            "- Recompensa/Progresso: Conecta o arco de Kopec ao desfecho do ato, entregando XP, itens e progresso de lore."
        )
    },

    ("Ato 3", 20): {
        "titulo": "Utzaal: Mate Viper Napuatzi & Pegue Coração",
        "descricao": (
            "- Área: Utzaal\n"
            "- Objetivo: Enfrentar Viper Napuatzi e derrotá-lo, garantindo o Coração necessário.\n"
            "- Recompensa/Progresso: Obtém o Coração usado depois no altar de Aggorat para ganhar pontos adicionais."
        )
    },

    ("Ato 3", 21): {
        "titulo": "Aggorat -> Altar do Coração (+2 Pontos)",
        "descricao": (
            "- Área: Aggorat (Altar do Coração)\n"
            "- Objetivo: Levar o Coração obtido em Utzaal até o Altar do Coração em Aggorat.\n"
            "- Recompensa/Progresso: Concede +2 Weapon Set Passive Skill Points ao completar o ritual no altar."
        )
    },

    ("Ato 3", 22): {
        "titulo": "Câmaras Negras: Mate Doryani",
        "descricao": (
            "- Área: Câmaras Negras (Black Chambers)\n"
            "- Objetivo: Explorar as Câmaras Negras e derrotar Doryani.\n"
            "- Recompensa/Progresso: Fecha o arco de experimentos de Doryani e prepara o caminho de retorno ao Zigurate."
        )
    },

    ("Ato 3", 23): {
        "titulo": "Zigurate: Fale com Alva -> Ato 4",
        "descricao": (
            "- Área: Acampamento Zigurate\n"
            "- Objetivo: Voltar ao Zigurate depois de concluir os encontros finais e falar com Alva.\n"
            "- Recompensa/Progresso: Finaliza o Ato 3 e libera a transição para o Ato 4 da campanha."
        )
    },
    
    ("Ato 4", 1): {
        "titulo": "Kingsmarch: Falar com NPCs",
        "descricao": (
            "- Área: Kingsmarch\n"
            "- Objetivo: Explorar a vila portuária inicial do ato e falar com os NPCs principais.\n"
            "- Recompensa/Progresso: Libera quests que enviam para a Ilha de Kin, Baía de Kedge, Whakapanu e outras áreas do arquipélago."
        )
    },

    ("Ato 4", 2): {
        "titulo": "Ilha de Kin: Besta Cega (+2 Pontos)",
        "descricao": (
            "- Área: Ilha de Kin (Isle of Kin)\n"
            "- Objetivo: Navegar até a Ilha de Kin e derrotar a Besta Cega (The Blind Beast).\n"
            "- Recompensa/Progresso: Concede +2 Weapon Set Passive Skill Points ao concluir o encontro com a Besta Cega."
        )
    },

    ("Ato 4", 3): {
        "titulo": "Ilha de Kin: Fragmento de Mapa",
        "descricao": (
            "- Área: Ilha de Kin (Isle of Kin)\n"
            "- Objetivo: Explorar a ilha e obter o Fragmento de Mapa deixado pelos Kin.\n"
            "- Recompensa/Progresso: Um dos fragmentos necessários para montar o mapa final do ato."
        )
    },

    ("Ato 4", 4): {
        "titulo": "Ilha de Kin: Cercado das Bestas (Gema Sup)",
        "descricao": (
            "- Área: Ilha de Kin – Cercado das Bestas (Beast Pen)\n"
            "- Objetivo: Completar o encontro no Cercado das Bestas.\n"
            "- Recompensa/Progresso: Garante uma gema de suporte (ou gemas de nível alto) como recompensa do evento."
        )
    },

    ("Ato 4", 5): {
        "titulo": "Ilha de Kin: Fóssil (Joalheiro Menor)",
        "descricao": (
            "- Área: Ilha de Kin\n"
            "- Objetivo: Encontrar o Fóssil especial na ilha.\n"
            "- Recompensa/Progresso: Concede um Orbe de Joalheiro menor ou recurso similar para manipular sockets."
        )
    },

    ("Ato 4", 6): {
        "titulo": "Tocas Vulcânicas: Mate Krutog",
        "descricao": (
            "- Área: Tocas Vulcânicas (Volcanic Warrens/Nest)\n"
            "- Objetivo: Avançar pelas tocas vulcânicas e derrotar Krutog.\n"
            "- Recompensa/Progresso: Chefe de progressão que conecta o conteúdo vulcânico da ilha com outros mapas e loot."
        )
    },

    ("Ato 4", 7): {
        "titulo": "Baía de Kedge: Fragmento de Mapa",
        "descricao": (
            "- Área: Baía de Kedge (Kedge Bay)\n"
            "- Objetivo: Navegar até a Baía de Kedge e localizar o Fragmento de Mapa.\n"
            "- Recompensa/Progresso: Outro fragmento necessário para completar o mapa do ato."
        )
    },

    ("Ato 4", 8): {
        "titulo": "Baía de Kedge: Navio Abandonado (Joalheiro)",
        "descricao": (
            "- Área: Baía de Kedge – Navio Abandonado\n"
            "- Objetivo: Explorar o navio abandonado encontrado na baía.\n"
            "- Recompensa/Progresso: Entrega um Orbe de Joalheiro ou recompensa similar relacionada a sockets e itens."
        )
    },

    ("Ato 4", 9): {
        "titulo": "Fim da Jornada: Mate Capitão Hartlin",
        "descricao": (
            "- Área: Fim da Jornada (Journey's End)\n"
            "- Objetivo: Avançar até o final da área e derrotar o Capitão Hartlin.\n"
            "- Recompensa/Progresso: Chefe de história que encerra a rota marítima inicial e impulsiona a narrativa do ato."
        )
    },

    ("Ato 4", 10): {
        "titulo": "Prisão Abandonada: Chave/Capela (+Vida)",
        "descricao": (
            "- Área: Prisão Abandonada (Abandoned Prison)\n"
            "- Objetivo: Completar o conteúdo da prisão e interagir com a deusa/altar na capela.\n"
            "- Recompensa/Progresso: Concede um bônus ligado à recuperação de vida/mana ou vida máxima, dependendo da escolha."
        )
    },

    ("Ato 4", 11): {
        "titulo": "Confinamento Solitário: Mate o Prisioneiro",
        "descricao": (
            "- Área: Confinamento Solitário\n"
            "- Objetivo: Explorar a área e derrotar o Prisioneiro.\n"
            "- Recompensa/Progresso: Side boss que rende XP, loot e fecha um pequeno arco de punição/justiça."
        )
    },

    ("Ato 4", 12): {
        "titulo": "Olho de Hinekora -> Salões dos Mortos",
        "descricao": (
            "- Área: Olho de Hinekora (Eye of Hinekora)\n"
            "- Objetivo: Acessar o Olho de Hinekora e seguir em direção aos Salões dos Mortos.\n"
            "- Recompensa/Progresso: Prepara o personagem para os testes ancestrais e buffs permanentes que virão em seguida."
        )
    },

    ("Ato 4", 13): {
        "titulo": "Salões dos Mortos: +5% Mana/Status/Passiva",
        "descricao": (
            "- Área: Salões dos Mortos (Halls of the Dead)\n"
            "- Objetivo: Completar os testes ancestrais e derrotar Yama the White/chefe final da arena.\n"
            "- Recompensa/Progresso: Permite pegar tatuagens ancestrais, +5% de mana máxima e +2 Weapon Set Passive Skill Points ao finalizar a trilha."
        )
    },

    ("Ato 4", 14): {
        "titulo": "Whakapanu: Grande Branco (Barbatana)",
        "descricao": (
            "- Área: Ilha Whakapanu\n"
            "- Objetivo: Explorar a ilha até encontrar e derrotar o Grande Branco (Great White One).\n"
            "- Recompensa/Progresso: Deixa cair a Barbatana de Tubarão (Shark Fin), usada em Ngakanu para recompensas e progresso de quest tribal."
        )
    },

    ("Ato 4", 15): {
        "titulo": "Whakapanu: Fragmento de Mapa",
        "descricao": (
            "- Área: Ilha Whakapanu\n"
            "- Objetivo: Encontrar o Fragmento de Mapa na ilha, geralmente ligado a encontros opcionais como Petrified Pirate ou cavernas.\n"
            "- Recompensa/Progresso: Mais um fragmento necessário para montar o mapa final do ato."
        )
    },

    ("Ato 4", 16): {
        "titulo": "Cavernas Cantantes: Mate Diamora",
        "descricao": (
            "- Área: Cavernas Cantantes (Singing Caverns)\n"
            "- Objetivo: Explorar as cavernas e derrotar Diamora.\n"
            "- Recompensa/Progresso: Chefe opcional que rende loot e pode estar ligado a um Fragmento de Mapa ou Uncut Support Gem."
        )
    },

    ("Ato 4", 17): {
        "titulo": "Cavernas Cantantes: Amuleto Perolado",
        "descricao": (
            "- Área: Cavernas Cantantes\n"
            "- Objetivo: Encontrar e pegar o Amuleto Perolado na área.\n"
            "- Recompensa/Progresso: Amuleto único ou raro associado à história das ilhas e às recompensas de exploração."
        )
    },

    ("Ato 4", 18): {
        "titulo": "Ilha Shrike: Fragmento de Mapa",
        "descricao": (
            "- Área: Ilha Shrike\n"
            "- Objetivo: Explorar a ilha e obter o Fragmento de Mapa remanescente.\n"
            "- Recompensa/Progresso: Último fragmento necessário para completar o mapa e acessar a sequência final do ato."
        )
    },

    ("Ato 4", 20): {
        "titulo": "Arastas: Mate Torvian",
        "descricao": (
            "- Área: Arastas\n"
            "- Objetivo: Chegar ao enclave da Ordem do Crepúsculo e derrotar Torvian, Hand of the Saviour.\n"
            "- Recompensa/Progresso: Boss de história que faz parte da sequência final após juntar os mapas."
        )
    },

    ("Ato 4", 21): {
        "titulo": "A Escavação: Mate Benedictus",
        "descricao": (
            "- Área: A Escavação (The Excavation)\n"
            "- Objetivo: Explorar a escavação e derrotar Benedictus, First Herald.\n"
            "- Recompensa/Progresso: Chefe de história diretamente ligado ao avanço da Arma e à corrupção de Ngakanu."
        )
    },

    ("Ato 4", 22): {
        "titulo": "Ngakanu -> Coração da Tribo",
        "descricao": (
            "- Área: Ngakanu\n"
            "- Objetivo: Viajar até a aldeia Karui de Ngakanu e seguir o caminho até o Coração da Tribo.\n"
            "- Recompensa/Progresso: Prepara o cenário para o confronto final com Tavakai e encerra o arco Karui do ato."
        )
    },

    ("Ato 4", 23): {
        "titulo": "Coração da Tribo: Mate Tavakai",
        "descricao": (
            "- Área: Coração da Tribo (Heart of the Tribe)\n"
            "- Objetivo: Explorar a área e derrotar Tavakai, the Chieftain.\n"
            "- Recompensa/Progresso: Boss final do Ato 4, encerrando o arco tribal e a campanha base antes de seguir para conteúdos posteriores."
        )
    },
    
    ("Interlúdio", 2): {
        "titulo": "MALDIÇÃO DE HOLTEN",
        "descricao": (
            "- Seção: Cadeia de quests da Maldição de Holten.\n"
            "- Função: Conjunto de encontros ligados à família Holten, queimadas e reivindicações de terra, com bosses e recompensas de XP/loot."
        )
    },

    ("Interlúdio", 3): {
        "titulo": "Fazendas Queimadas: Mate Isolde e Heldra",
        "descricao": (
            "- Área: Fazendas Queimadas\n"
            "- Objetivo: Explorar as fazendas arrasadas e derrotar Isolde e Heldra.\n"
            "- Recompensa/Progresso: Avança a história da maldição de Holten e libera acesso a novas áreas da região."
        )
    },

    ("Interlúdio", 4): {
        "titulo": "Pedras de Serle: Mate Siora",
        "descricao": (
            "- Área: Pedras de Serle\n"
            "- Objetivo: Encontrar o local ritualístico e derrotar Siora.\n"
            "- Recompensa/Progresso: Continua a cadeia de Maldição de Holten, rendendo XP e itens."
        )
    },

    ("Interlúdio", 5): {
        "titulo": "Holten: Barqueiro (Vende Runas por Ouro!)",
        "descricao": (
            "- Área: Holten\n"
            "- Objetivo: Localizar o Barqueiro na vila de Holten.\n"
            "- Recompensa/Progresso: Desbloqueia um NPC comerciante que vende runas em troca de ouro, útil para ajustar builds."
        )
    },

    ("Interlúdio", 6): {
        "titulo": "Wolvenhold: Mate Oswin (+2 Pontos)",
        "descricao": (
            "- Área: Wolvenhold\n"
            "- Objetivo: Explorar a fortaleza e derrotar Oswin.\n"
            "- Recompensa/Progresso: Concede +2 Weapon Set Passive Skill Points ao completar a quest ligada a Oswin."
        )
    },

    ("Interlúdio", 7): {
        "titulo": "Propriedade Holten: Thane Wulfric e Lady Elyswyth",
        "descricao": (
            "- Área: Propriedade Holten\n"
            "- Objetivo: Entrar na mansão Holten e enfrentar Thane Wulfric e Lady Elyswyth.\n"
            "- Recompensa/Progresso: Encerramento da cadeia da Maldição de Holten, com loot e resolução narrativa."
        )
    },

    ("Interlúdio", 8): {
        "titulo": "A BARYA ROUBADA",
        "descricao": (
            "- Seção: Cadeia de quests da Barya Roubada.\n"
            "- Função: Linha de missões centrada em conflitos Khari, vida e pilhagem, com buffs permanentes e bosses."
        )
    },

    ("Interlúdio", 9): {
        "titulo": "Cruzamento Khari: Skullmaw (+5% Vida)",
        "descricao": (
            "- Área: Cruzamento Khari (Khari Crossroads)\n"
            "- Objetivo: Localizar e derrotar Skullmaw.\n"
            "- Recompensa/Progresso: Concede um bônus permanente de +5% de vida máxima ao personagem."
        )
    },

    ("Interlúdio", 10): {
        "titulo": "Cruzamento Khari: Mate Atkhi e Anundr",
        "descricao": (
            "- Área: Cruzamento Khari\n"
            "- Objetivo: Derrubar Atkhi e Anundr em encontros na mesma região.\n"
            "- Recompensa/Progresso: Avança a história da Barya Roubada e limpa ameaças Khari da rota."
        )
    },

    ("Interlúdio", 11): {
        "titulo": "Santuário Sel Khari: Mate Elzarah",
        "descricao": (
            "- Área: Santuário Sel Khari\n"
            "- Objetivo: Explorar o santuário e derrotar Elzarah.\n"
            "- Recompensa/Progresso: Fecha parte da trama dos Khari e rende XP, loot e progresso de quest."
        )
    },

    ("Interlúdio", 12): {
        "titulo": "Portões Galai: Mate Vornas",
        "descricao": (
            "- Área: Portões Galai\n"
            "- Objetivo: Alcançar os portões e derrotar Vornas.\n"
            "- Recompensa/Progresso: Avança a defesa de Galai e encerra confrontos de rota importantes."
        )
    },

    ("Interlúdio", 13): {
        "titulo": "Qimah: Pilar de Orbala (Buffs)",
        "descricao": (
            "- Área: Qimah – Pilar de Orbala\n"
            "- Objetivo: Interagir com o Pilar de Orbala e escolher um buff.\n"
            "- Recompensa/Progresso: Concede um bônus permanente, como atributos ou defesa extra, conforme a escolha feita."
        )
    },

    ("Interlúdio", 14): {
        "titulo": "Reservatório Qimah: Mate Azmadi",
        "descricao": (
            "- Área: Reservatório Qimah\n"
            "- Objetivo: Explorar o reservatório e derrotar Azmadi.\n"
            "- Recompensa/Progresso: Conclui a parte aquática da cadeia e gera recompensas de XP e itens."
        )
    },

    ("Interlúdio", 15): {
        "titulo": "CONTINGÊNCIA DE DORYANI",
        "descricao": (
            "- Seção: Cadeia de quests da Contingência de Doryani.\n"
            "- Função: Liga áreas geladas e experimentos de Doryani, culminando em buffs e bosses perigosos."
        )
    },

    ("Interlúdio", 16): {
        "titulo": "Floresta das Cinzas: Monumento (Habilidade)",
        "descricao": (
            "- Área: Floresta das Cinzas\n"
            "- Objetivo: Encontrar e interagir com o monumento especial.\n"
            "- Recompensa/Progresso: Concede uma Uncut Skill Gem ou habilidade extra, reforçando o arsenal de skills."
        )
    },

    ("Interlúdio", 17): {
        "titulo": "Vila Kriar: Mate Lythara (+40 Espírito)",
        "descricao": (
            "- Área: Vila Kriar\n"
            "- Objetivo: Explorar a vila e derrotar Lythara.\n"
            "- Recompensa/Progresso: Concede um bônus permanente de +40 de Espírito ao personagem."
        )
    },

    ("Interlúdio", 18): {
        "titulo": "Lago Glacial: Mate Rakkar",
        "descricao": (
            "- Área: Lago Glacial\n"
            "- Objetivo: Navegar pela região congelada e derrotar Rakkar.\n"
            "- Recompensa/Progresso: Boss que rende XP e loot, parte do arco gelado da contingência."
        )
    },

    ("Interlúdio", 19): {
        "titulo": "Cavernas Uivantes: Mate Yeti (+2 Pontos)",
        "descricao": (
            "- Área: Cavernas Uivantes\n"
            "- Objetivo: Explorar as cavernas e derrotar o Yeti.\n"
            "- Recompensa/Progresso: Concede +2 Weapon Set Passive Skill Points ao concluir o encontro."
        )
    },

    ("Interlúdio", 20): {
        "titulo": "Picos Kriar: Ancião (Item Único)",
        "descricao": (
            "- Área: Picos Kriar\n"
            "- Objetivo: Chegar ao topo dos picos e enfrentar o Ancião.\n"
            "- Recompensa/Progresso: Dropa um item único especial ligado aos Kriar e à linha de Doryani."
        )
    },

    ("Interlúdio", 21): {
        "titulo": "Ravina Gravada: Mate Stormgore",
        "descricao": (
            "- Área: Ravina Gravada\n"
            "- Objetivo: Avançar pela ravina até encontrar e derrotar Stormgore.\n"
            "- Recompensa/Progresso: Side boss que reforça loot e XP em meio ao conteúdo de interlúdio."
        )
    },

    ("Interlúdio", 22): {
        "titulo": "Cofre Cuachic: Mate Zelina e Zolin",
        "descricao": (
            "- Área: Cofre Cuachic\n"
            "- Objetivo: Explorar o cofre e derrotar Zelina e Zolin.\n"
            "- Recompensa/Progresso: Fecha a parte final da contingência com dupla de bosses e recompensas elevadas."
        )
    },

    ("Interlúdio", 23): {
        "titulo": "Kingsmarch: Entregue missões (+2 pts)",
        "descricao": (
            "- Área: Kingsmarch\n"
            "- Objetivo: Retornar a Kingsmarch após concluir o conteúdo de interlúdio e entregar todas as quests pendentes.\n"
            "- Recompensa/Progresso: Garante XP, itens e +2 Weapon Set Passive Skill Points ao finalizar as linhas de interlúdio."
        )
    },

    ("Interlúdio", 24): {
        "titulo": "CHEGOU NO ENDGAME! BOA SORTE!",
        "descricao": (
            "- Seção: Encerramento da campanha base.\n"
            "- Função: Marca a transição para o Endgame do Path of Exile 2, com acesso a mapas, sistemas de fim de jogo e conteúdo avançado."
        )
    },
}

class PoEOverlay:
    def __init__(self, root):
        self.root = root
        self.root.title("Fluxograma POE 2 by: TwisterPOE")

        global discord_icon
        if discord_icon is None:
            try:
                discord_icon = tk.PhotoImage(file="discord.png")
            except Exception:
                discord_icon = None
        
        # Variáveis de Estado
        self.is_collapsed = False
        self.is_focus_mode = False
        self.current_act = "Info"
        self.expanded_height = 500
        self.focus_height = 170
        self.skipped_indices = set() # Armazena índices pulados temporariamente
        
        # Configurações da Janela
        self.root.attributes('-topmost', True)
        self.root.attributes('-alpha', 0.85)
        self.root.overrideredirect(True)
        self.root.configure(bg='#0f0f0f')
        self.root.geometry(f"375x{self.expanded_height}+20+100")
        
        # Estilos
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure("Normal.TCheckbutton", background='#0f0f0f', foreground='#cccccc', font=('Segoe UI', 9))
        style.configure("Critico.TCheckbutton", background='#0f0f0f', foreground='#ff6666', font=('Segoe UI', 9, 'bold'))
        style.configure("Opcional.TCheckbutton", background='#0f0f0f', foreground='#66ff66', font=('Segoe UI', 9, 'bold'))
        style.configure("Unique.TCheckbutton", background='#0f0f0f', foreground='#55bbff', font=('Segoe UI', 9, 'bold'))
        
        self.style_map = {
            "#cccccc": "Normal.TCheckbutton",
            "#ff5555": "Critico.TCheckbutton",
            "#55ff55": "Opcional.TCheckbutton",
            "#55bbff": "Unique.TCheckbutton"
        }
        
        # --- BARRA DE TÍTULO ---
        self.title_bar = tk.Frame(root, bg='#1a1a1a', height=30)
        self.title_bar.pack(fill=tk.X, side=tk.TOP)
        
        self.lbl_title = tk.Label(self.title_bar, text=":: Twister Overlay ::", bg='#1a1a1a', fg='white', font=('Arial Black', 9, 'bold'))
        self.lbl_title.pack(side=tk.LEFT, padx=5)
        
        btn_close = tk.Button(self.title_bar, text="X", command=root.quit, bg='#880000', fg='white', bd=0, width=3)
        btn_close.pack(side=tk.RIGHT)

        self.btn_min = tk.Button(self.title_bar, text="_", command=self.toggle_collapse, bg='#333333', fg='white', bd=0, width=3)
        self.btn_min.pack(side=tk.RIGHT, padx=1)

        self.btn_focus = tk.Button(self.title_bar, text="▣", command=self.toggle_focus_mode, bg='#333333', fg='#55ff55', bd=0, width=3)
        self.btn_focus.pack(side=tk.RIGHT, padx=1)

        # Eventos de Arrastar
        self.title_bar.bind('<Button-1>', self.start_move)
        self.title_bar.bind('<B1-Motion>', self.do_move)
        self.lbl_title.bind('<Button-1>', self.start_move)
        self.lbl_title.bind('<B1-Motion>', self.do_move)

        # --- ÁREA DE CONTEÚDO LISTA ---
        self.list_container = tk.Frame(root, bg='#0f0f0f')
        self.list_container.pack(side="top", fill="both", expand=True)

        self.canvas = tk.Canvas(self.list_container, bg='#0f0f0f', highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.list_container, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg='#0f0f0f')

        self.scrollable_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True, padx=5)
        self.scrollbar.pack(side="right", fill="y")
        self.root.bind_all("<MouseWheel>", self._on_mousewheel)

        # --- ÁREA DE CONTEÚDO FOCO ---
        self.focus_frame = tk.Frame(root, bg='#0f0f0f')
        self.lbl_focus_header = tk.Label(self.focus_frame, text="", bg='#0f0f0f', fg='#e8c366', font=('Arial Black', 9))
        self.lbl_focus_header.pack(pady=(5,0))
        
        self.lbl_focus_task = tk.Label(self.focus_frame, text="", bg='#0f0f0f', fg='#cccccc', font=('Segoe UI', 10), wraplength=300)
        self.lbl_focus_task.pack(pady=5, expand=True)

        # Container dos botões de ação
        self.focus_btns_frame = tk.Frame(self.focus_frame, bg='#0f0f0f')
        self.focus_btns_frame.pack(fill=tk.X, padx=10, pady=10)

        # Botão Pular
        self.btn_focus_skip = tk.Button(self.focus_btns_frame, text="PULAR ⏭", command=self.skip_focus_task, 
                                        bg='#333333', fg='#e8c366', font=('Segoe UI', 8, 'bold'), relief='flat')
        # Botão Concluir
        self.btn_focus_complete = tk.Button(self.focus_btns_frame, text="CONCLUIR ✓", command=self.complete_focus_task, 
                                            bg='#228822', fg='white', font=('Segoe UI', 8, 'bold'), relief='flat')


        # --- BARRA DE NAVEGAÇÃO ---
        self.nav_frame = tk.Frame(root, bg='#1a1a1a', height=30)
        self.nav_frame.pack(side="bottom", fill=tk.X)

        acts = list(ACTS_DATA.keys())
        for act_name in acts:
            btn_text = act_name.replace("Ato ", "A").replace("Interlúdio", "Int")
            if act_name == "Info": btn_text = "Info"

            btn = tk.Button(self.nav_frame, text=btn_text, 
                            command=lambda a=act_name: self.load_act(a),
                            bg='#333', fg='white', bd=1, relief="flat", font=('Segoe UI', 8))
            btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=1, pady=1)

        # --- CARREGAMENTO ---
        self.saved_data = self.load_progress()
        self.task_states = {}
        for act in ACTS_DATA:
            self.task_states[act] = []
            for i, item in enumerate(ACTS_DATA[act]):
                 var = tk.BooleanVar()
                 if act in self.saved_data and i < len(self.saved_data[act]):
                     var.set(self.saved_data[act][i])
                 self.task_states[act].append(var)

        self.load_act("Info")

    # --- FUNÇÕES GERAIS ---
    def load_progress(self):
        if os.path.exists(SAVE_FILE):
            try:
                with open(SAVE_FILE, "r") as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def auto_save(self):
        data_to_save = {}
        for act, vars_list in self.task_states.items():
            data_to_save[act] = [v.get() for v in vars_list]
        with open(SAVE_FILE, "w") as f:
            json.dump(data_to_save, f)
        
        if self.is_focus_mode:
            self.update_focus_view()

    # --- LÓGICA DE MODO FOCO ---
    def toggle_focus_mode(self):
        if self.current_act == "Info": return 

        if not self.is_focus_mode:
            self.is_focus_mode = True
            self.list_container.pack_forget()
            self.focus_frame.pack(side="top", fill="both", expand=True)
            
            x = self.root.winfo_x()
            y = self.root.winfo_y()
            self.root.geometry(f"375x{self.focus_height}+{x}+{y}")
            self.btn_focus.config(bg='#55ff55', fg='#000000')
            self.update_focus_view()
        else:
            self.is_focus_mode = False
            self.focus_frame.pack_forget()
            self.list_container.pack(side="top", fill="both", expand=True)
            
            x = self.root.winfo_x()
            y = self.root.winfo_y()
            self.root.geometry(f"375x{self.expanded_height}+{x}+{y}")
            self.btn_focus.config(bg='#333333', fg='#55ff55')

    def skip_focus_task(self):
        """Pula a tarefa atual (adiciona à lista de ignorados temporários)"""
        if hasattr(self, 'current_focus_index'):
            self.skipped_indices.add(self.current_focus_index)
            self.update_focus_view()

    def update_focus_view(self):
        """Encontra a próxima tarefa não concluída (e não pulada)"""
        tasks = ACTS_DATA[self.current_act]
        states = self.task_states[self.current_act]
        
        # Função auxiliar para buscar
        def find_next(skip_list):
            header = self.current_act
            for i, task_data in enumerate(tasks):
                text, type_ = task_data[0], task_data[1]
                color = task_data[2] if len(task_data) > 2 else "#cccccc"
                
                if type_ == "header":
                    header = text
                elif type_ == "item":
                    # Se não estiver marcado E não estiver na lista de pulados
                    if not states[i].get() and i not in skip_list:
                         return i, header, text, color
            return None

        # 1. Tenta achar tarefa ignorando os pulados
        result = find_next(self.skipped_indices)
        
        # 2. Se não achou nada, mas tem coisas puladas, RESETA os pulados e busca de novo (Ciclo)
        if result is None and len(self.skipped_indices) > 0:
            self.skipped_indices.clear()
            result = find_next(self.skipped_indices)

        if result:
            i, header, text, color = result
            self.lbl_focus_header.config(text=header)
            self.lbl_focus_task.config(text=text, fg=color)
            self.current_focus_index = i
            
            # Atualiza botão completar
            if color == "#ff5555": 
                 self.btn_focus_complete.config(bg='#aa2222', text="CONCLUIR (IMPORTANTE)")
            else:
                 self.btn_focus_complete.config(bg='#228822', text="CONCLUIR ✓")
            
            # Mostra botões
            self.btn_focus_skip.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
            self.btn_focus_complete.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
            
        else:
            # Acabou tudo
            self.lbl_focus_header.config(text=self.current_act)
            self.lbl_focus_task.config(text="Todas as tarefas deste Ato foram concluídas!", fg='#55ff55')
            self.btn_focus_complete.pack_forget()
            self.btn_focus_skip.pack_forget()

    def complete_focus_task(self):
        if hasattr(self, 'current_focus_index'):
            self.task_states[self.current_act][self.current_focus_index].set(True)
            self.auto_save()

    # --- UI LAYOUT ---
    def toggle_collapse(self):
        target_frame = self.focus_frame if self.is_focus_mode else self.list_container
        target_height = self.focus_height if self.is_focus_mode else self.expanded_height

        if self.is_collapsed:
            x = self.root.winfo_x()
            y = self.root.winfo_y()
            self.root.geometry(f"325x{target_height}+{x}+{y}")
            
            target_frame.pack(side="top", fill="both", expand=True)
            if not self.is_focus_mode: 
                self.scrollbar.pack(side="right", fill="y")
            
            self.nav_frame.pack(side="bottom", fill=tk.X)
            self.btn_min.config(text="_", bg='#333333')
            self.is_collapsed = False
        else:
            x = self.root.winfo_x()
            y = self.root.winfo_y()
            target_frame.pack_forget()
            if not self.is_focus_mode:
                self.scrollbar.pack_forget()
            self.nav_frame.pack_forget()
            self.root.geometry(f"325x30+{x}+{y}")
            self.btn_min.config(text="+", bg='#555555')
            self.is_collapsed = True

    def load_act(self, act_name):
        self.current_act = act_name
        self.skipped_indices.clear() # Limpa pulos ao mudar de ato
        
        if self.is_focus_mode:
            if act_name == "Info":
                self.toggle_focus_mode()
            else:
                self.update_focus_view()
            self.lbl_title.config(text=f" {act_name} - TwisterOverlay™ ⚔︎")
            return

        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        self.lbl_title.config(text=f" {act_name} - TwisterOverlay™ ⚔︎")

        tasks = ACTS_DATA[act_name]
        states = self.task_states[act_name]

        for i, task_data in enumerate(tasks):
            text = task_data[0]
            type_ = task_data[1]
            color_code = task_data[2] if len(task_data) > 2 else "#cccccc"

            if type_ == "social":
                row = tk.Frame(self.scrollable_frame, bg='#0f0f0f')
                row.pack(fill=tk.X, padx=10, pady=3, anchor="w")

                btn_width = 11
                pad_x = 4

                btn_discord = tk.Button(
                    row,
                    text="Discord",
                    bg="#5865f2",
                    fg="white",
                    font=("Segoe UI", 7, "bold"),
                    relief="flat",
                    cursor="hand2",
                    width=btn_width
                )
                btn_discord.pack(side=tk.LEFT, padx=(0, pad_x))
                btn_discord.bind(
                    "<Button-1>",
                    lambda e: os.startfile("https://discord.gg/nHFtNRnGjZ")
                )

                btn_yt = tk.Button(
                    row,
                    text="YouTube",
                    bg="#cc0000",
                    fg="white",
                    font=("Segoe UI", 7, "bold"),
                    relief="flat",
                    cursor="hand2",
                    width=btn_width
                )
                btn_yt.pack(side=tk.LEFT, padx=pad_x)
                btn_yt.bind(
                    "<Button-1>",
                    lambda e: os.startfile("https://www.youtube.com/@TwisterPOE")
                )

                btn_ig = tk.Button(
                    row,
                    text="Instagram",
                    bg="#d62976",
                    fg="white",
                    font=("Segoe UI", 7, "bold"),
                    relief="flat",
                    cursor="hand2",
                    width=btn_width
                )
                btn_ig.pack(side=tk.LEFT, padx=pad_x)
                btn_ig.bind(
                    "<Button-1>",
                    lambda e: os.startfile("https://www.instagram.com/twisterpoe")
                )

                btn_moba = tk.Button(
                    row,
                    text="Mobalytics",
                    bg="#3b82f6",
                    fg="white",
                    font=("Segoe UI", 7, "bold"),
                    relief="flat",
                    cursor="hand2",
                    width=btn_width
                )
                btn_moba.pack(side=tk.LEFT, padx=pad_x)
                btn_moba.bind(
                    "<Button-1>",
                    lambda e: os.startfile(
                        "https://mobalytics.gg/poe-2/profile/3bfa1426-bdfc-4e5d-8c26-3a80c55e1035"
                    )
                )

                continue




            if type_ == "header":
                lbl = tk.Label(self.scrollable_frame, text=text, bg='#0f0f0f', fg='#e8c366',
                               font=('Arial Black', 9), anchor='w', wraplength=280)
                lbl.pack(fill=tk.X, pady=(10, 2))
            elif type_ == "text":
                lbl = tk.Label(self.scrollable_frame, text=text, bg='#0f0f0f', fg=color_code,
                               font=('Segoe UI', 9), anchor='w', justify='left', wraplength=280)
                lbl.pack(fill=tk.X, pady=(1, 1), padx=5)
            else:
                row = tk.Frame(self.scrollable_frame, bg='#0f0f0f')
                row.pack(fill=tk.X, padx=(5, 0), pady=1)

                style_name = self.style_map.get(color_code, "Normal.TCheckbutton")
                chk = ttk.Checkbutton(row, text=text, variable=states[i],
                                      onvalue=True, offvalue=False, style=style_name,
                                      command=self.auto_save)
                chk.pack(side=tk.LEFT, fill=tk.X, expand=True)

                info_btn = tk.Button(row, text="i", width=2, bg='#444444', fg='white',
                                     command=lambda a=act_name, idx=i: self.show_details(a, idx))
                info_btn.pack(side=tk.RIGHT, padx=0)

# --- UI DETALHES ---
    def show_details(self, act_name, index):
        task_text, type_, color = ACTS_DATA[act_name][index]

        detail = DETAILS_DATA.get((act_name, index))
        if detail:
            titulo = detail.get("titulo", task_text)
            descricao = detail.get("descricao", task_text)
        else:
            titulo = task_text
            descricao = task_text

        win = tk.Toplevel(self.root)
        win.configure(bg='#0f0f0f')
        win.attributes('-topmost', True)
        win.attributes('-alpha', 0.9)
        win.overrideredirect(True)
        win.resizable(False, False)
        win.geometry("360x260+420+120")

        title_bar = tk.Frame(win, bg='#1a1a1a', height=28)
        title_bar.pack(fill=tk.X, side=tk.TOP)
        title_bar.bind("<Button-1>", self.start_move_child)
        title_bar.bind("<B1-Motion>", self.do_move_child)

        lbl_title = tk.Label(
            title_bar,
            text=":: Detalhes da Etapa ::",
            bg='#1a1a1a',
            fg='white',
            font=('Arial Black', 9, 'bold')
        )
        lbl_title.pack(side=tk.LEFT, padx=5)
        lbl_title.bind("<Button-1>", self.start_move_child)
        lbl_title.bind("<B1-Motion>", self.do_move_child)

        btn_close = tk.Button(
            title_bar,
            text="X",
            command=win.destroy,
            bg='#880000',
            fg='white',
            bd=0,
            width=3
        )
        btn_close.pack(side=tk.RIGHT)

        content = tk.Frame(win, bg='#0f0f0f')
        content.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        lbl_header = tk.Label(
            content,
            text=titulo,
            bg='#0f0f0f',
            fg='#e8c366',
            font=('Arial Black', 9)
        )
        lbl_header.pack(anchor='w', pady=(0, 5))

        lbl_text = tk.Label(
            content,
            text=descricao,
            bg='#0f0f0f',
            fg='#cccccc',
            font=('Segoe UI', 9),
            justify='left',
            wraplength=330
        )
        lbl_text.pack(anchor='w')

    def start_move(self, event):
        self.x = event.x
        self.y = event.y

    def do_move(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")

    def _on_mousewheel(self, event):
        if not self.is_collapsed and not self.is_focus_mode:
            self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

    def start_move_child(self, event):
        widget = event.widget.winfo_toplevel()
        widget._offsetx = event.x
        widget._offsety = event.y

    def do_move_child(self, event):
        widget = event.widget.winfo_toplevel()
        x = widget.winfo_x() + event.x - widget._offsetx
        y = widget.winfo_y() + event.y - widget._offsety
        widget.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    root = tk.Tk()
    app = PoEOverlay(root)
    root.mainloop()
