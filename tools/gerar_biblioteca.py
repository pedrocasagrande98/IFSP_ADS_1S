#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Gerador das abas "Referências Bibliográficas" e "Glossário" do site de estudos
do IFSP ADS (1º Sem).

REGRA DO PROJETO: o site publica SOMENTE HTML/CSS/JS e texto de referência.
Nenhum PDF, MP3 ou recorte de livro vai para o repositório. As obras usadas no
semestre são commercializadas, e subir material protegido (mesmo em recorte)
expõe o autor a problema legal.

Fonte de verdade das referências:
  - Roteiros oficiais do curso em ../AP1-falta-capitulos-dos-livros/modulo*/e-m*.md
  - Roteiros oficiais do curso em ../SO-/modulo*/e-m*.md
  - Fichamentos do curso em ../ATC/*/fichamentos*.md
  - "Base bibliográfica" impressa nos materiais de leitura do LGP1
    (transcrita em REFERENCIAS)
  - Seção "Referências" da apostila-matriz do PREX
    (../PREX-/1/materias-de-estudo-01/Apostila_CMPEXT1_Projeto_de_Extensao_1.pdf)

Saídas:
  assets/biblioteca.js   -> dados (window.BIB) consumidos pelas abas do hub
  biblioteca/index.html  -> página standalone (Referências + Glossário)

Uso:
  python tools/gerar_biblioteca.py
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")
BIB_DIR = os.path.join(ROOT, "biblioteca")


# ======================================================================
#  GLOSSÁRIO DE SIGLAS
#  Serve para quem chega pelo link de uma página isolada e não sabe o que
#  é "SO", "ATC1", "AP1" etc.
# ======================================================================

GLOSSARIO = [
    {
        "sigla": "IFSP",
        "nome": "Instituto Federal de São Paulo",
        "desc": "A instituição de ensino. O curso é o Técnico em Análise e "
                "Desenvolvimento de Sistemas (TADS), na modalidade EAD.",
    },
    {
        "sigla": "ADS",
        "nome": "Análise e Desenvolvimento de Sistemas",
        "desc": "O curso técnico. Este site cobre o 1º semestre.",
    },
    {
        "sigla": "AP1",
        "nome": "Algoritmos e Programação 1",
        "desc": "Disciplina de pseudocódigo e Pascal. Livro-texto: Ascencio & "
                "Campos.",
    },
    {
        "sigla": "LGP1",
        "nome": "Linguagem de Programação 1",
        "desc": "Disciplina de C++. Livro-texto: Savitch.",
    },
    {
        "sigla": "ATC",
        "nome": "Arquitetura de Computadores",
        "desc": "Disciplina de hardware: numeração, memória, cache, Hamming e "
                "instruções de máquina. Livro-texto: Stallings.",
    },
    {
        "sigla": "SO",
        "nome": "Sistemas Operacionais",
        "desc": "Disciplina de processos, memória virtual, arquivos, E/S, "
                "escalonamento, impasses e segurança. Livro-texto: Tanenbaum & Bos.",
    },
    {
        "sigla": "PREX",
        "nome": "Projeto de Extensão 1",
        "desc": "Disciplina de projeto com demandante real: Business Case, "
                "diário de campo, TAP e engenharia de requisitos.",
    },
    {
        "sigla": "BC",
        "nome": "Business Case",
        "desc": "Documento que justifica economicamente o projeto e sustenta a "
                "sua existência ao longo do semestre.",
    },
    {
        "sigla": "TAP",
        "nome": "Termo de Abertura do Projeto",
        "desc": "Documento que autoriza formalmente o projeto e concede ao "
                "gerente autoridade para aplicar recursos.",
    },
    {
        "sigla": "M1 … M5",
        "nome": "Módulos 1 a 5",
        "desc": "As unidades do semestre. Cada módulo tem roteiro de leitura, "
                "encontros síncronos e uma atividade avaliativa.",
    },
    {
        "sigla": "AV1 / AV2",
        "nome": "Atividade Avaliativa 1 / 2",
        "desc": "Questionário ou fórum avaliativo, com prazo de entrega.",
    },
    {
        "sigla": "EX1 … EX8",
        "nome": "Listas de exercícios do LGP1",
        "desc": "Questionários de múltipla escolha das etapas do curso. No "
                "material do curso vêm marcados como material de prática.",
    },
    {
        "sigla": "ATC1 / ATC2",
        "nome": "Guia de ATC — Parte 1 / Parte 2",
        "desc": "A divisão interna das páginas-guia deste site, não disciplinas "
                "diferentes. Parte 1: numeração e ponto flutuante. Parte 2: "
                "memória, cache, Hamming e instruções.",
    },
    {
        "sigla": "SO1 / SO2",
        "nome": "Guia de SO — Bloco 1 / Bloco 2",
        "desc": "A divisão interna das páginas-guia deste site. Bloco 1: "
                "escalonamento, concorrência e impasses. Bloco 2: memória "
                "virtual, arquivos, E/S e segurança.",
    },
]


# ======================================================================
#  REFERÊNCIAS BIBLIOGRÁFICAS
#  Para cada disciplina: a obra principal (em ABNT), os capítulos lidos,
#  as obras complementares e os materiais online.
# ======================================================================

REFERENCIAS = [
    {
        "id": "ap1",
        "sigla": "AP1",
        "nome": "Algoritmos e Programação 1",
        "cor": "#60A5FA",
        "guias": [
            {"titulo": "AP1 + LGP1 — Guia Visual de Revisão",
             "href": "Algoritimos_e_linguagem_de_programacao_-_Linguagem_de_programacao_1/LGP-AP1-index.html"},
        ],
        "principal": {
            "tipo": "Livro-texto",
            "citacao": "ASCÊNCIO, Ana Fernanda Gomes; CAMPOS, Edilene Aparecida "
                       "Veneruchi de. Fundamentos da programação de computadores: "
                       "algoritmos, Pascal, C/C++ e Java. 3. ed. São Paulo: Pearson "
                       "Education do Brasil, 2012.",
            "nota": "Disponível na Biblioteca Virtual Pearson.",
        },
        "capitulos": [
            {
                "modulo": "Módulo 1 — Algoritmos, notações, memória e condição",
                "itens": [
                    "Cap. 1 — Conceitos básicos — p. 1 a 10",
                    "Cap. 3 — Estrutura sequencial — p. 19 e 20",
                    "Cap. 4 — Estrutura condicional — p. 53 a 55 (§4.2.4, tabela-verdade)",
                ],
                "pratica": "Exercícios de fixação: Cap. 3 — p. 36 a 50 (exercícios "
                           "1 a 25); Cap. 4 — p. 61 a 90 (exercícios 1 a 25).",
            },
            {
                "modulo": "Módulo 2 — Estruturas de repetição e vetores",
                "itens": [
                    "Cap. 5 — Estrutura de repetição — p. 95 a 100",
                    "Cap. 6 — Vetor — p. 151 a 155",
                ],
                "pratica": "Exercícios de fixação: Cap. 5 — p. 117 a 146 (exercícios "
                           "1 a 25); Cap. 6 — p. 159 a 190 (exercícios 1 a 25).",
            },
            {
                "modulo": "Módulo 3 — Matrizes, sub-rotinas e escopo",
                "itens": [
                    "Cap. 7 — Matriz — p. 194 a 200",
                    "Cap. 8 — Sub-rotina — p. 252 a 255",
                ],
                "pratica": "Exercícios de fixação: Cap. 7 — p. 220 a 249 (exercícios "
                           "1 a 25); Cap. 8 — p. 277 a 298 (exercícios 1 a 25).",
            },
        ],
        "complementares": [
            {"citacao": "ADAMI, A. G. Introdução à construção de algoritmos. 1. ed. "
                        "Porto Alegre: Educs, 2009.",
             "nota": "Indicação de leitura do roteiro de estudos."},
            {"citacao": "FORBELLONE, André Luiz Villar; EBERSPÄCHER, Henri Frederico. "
                        "Lógica de programação: a construção de algoritmos e estruturas "
                        "de dados com aplicações em Python. 4. ed. São Paulo: Bookman, 2022.",
             "nota": "Indicação de leitura do roteiro de estudos."},
        ],
        "online": [
            {"titulo": "REA-AED — Recurso Educacional Aberto para o Ensino de "
                       "Algoritmos e Estruturas de Dados",
             "url": "https://gabrielbueno072.github.io/rea-aed/index.html",
             "nota": "Material aberto indicado nos roteiros dos módulos 4 e 5."},
            {"titulo": "UNIVESP — Estruturas de Repetição I e II, Vetores, Matrizes",
             "url": "https://apps.univesp.br/novotec/estruturas-de-repeticao/",
             "nota": "Material aberto indicado no roteiro do módulo 2."},
        ],
    },
    {
        "id": "lgp1",
        "sigla": "LGP1",
        "nome": "Linguagem de Programação 1",
        "cor": "#60A5FA",
        "guias": [
            {"titulo": "AP1 + LGP1 — Guia Visual de Revisão",
             "href": "Algoritimos_e_linguagem_de_programacao_-_Linguagem_de_programacao_1/LGP-AP1-index.html"},
        ],
        "principal": {
            "tipo": "Livro-texto",
            "citacao": "SAVITCH, John. C++ Absolutamente. São Paulo: Pearson "
                       "Addison Wesley, 2004.",
            "nota": "Base bibliográfica indicada nos materiais de leitura das "
                    "etapas 4, 6 e 8 do curso (tradução brasileira de Absolute "
                    "C++).",
        },
        "capitulos": [
            {
                "modulo": "Módulo 1 — Ambiente, estrutura de programa e decisão",
                "itens": [
                    "Etapa 1 — Algoritmos, fluxograma e pseudocódigo — base: "
                    "Ascencio & Campos, §1.1 e §1.4",
                    "Etapa 2 — Estrutura de programa, tipos, cin/cout — base: "
                    "Ascencio & Campos, Cap. 1 (§1.5 a 1.8) e Cap. 3 (§3.3)",
                    "Etapa 3 — Operadores e estrutura de decisão — base: "
                    "Ascencio & Campos, §3.7 e §4.3",
                ],
                "pratica": "Etapa 2 — Guia de configuração do ambiente VS Code e C "
                           "(compilador g++/MSYS2).",
            },
            {
                "modulo": "Módulo 2 — Estruturas de repetição e vetores",
                "itens": [
                    "Etapa 4 — switch, while, do-while — base: Savitch, §2.2 e §2.3",
                    "Etapa 5 — Operadores aritméticos — base: Ascencio & Campos, "
                    "§3.7 e §4.3",
                    "Etapa 6 — for e laços aninhados — base: Savitch, §2.3",
                ],
                "pratica": "EX4, EX5 e EX6 — questionários de múltipla escolha.",
            },
            {
                "modulo": "Módulo 3 — Funções, parâmetros e escopo",
                "itens": [
                    "Etapa 7 — Funções — material de leitura do curso",
                    "Etapa 8 — Parâmetros, passagem por referência e escopo — "
                    "base: Savitch, Cap. 4",
                ],
                "pratica": "EX7 e EX8 — questionários de múltipla escolha. No "
                           "material do curso, marcados como prática, sem valor "
                           "de nota.",
            },
        ],
        "complementares": [
            {"citacao": "ASCÊNCIO, Ana Fernanda Gomes; CAMPOS, Edilene Aparecida "
                        "Veneruchi de. Fundamentos da programação de computadores: "
                        "algoritmos, Pascal, C/C++ e Java. 3. ed. São Paulo: Pearson "
                        "Education do Brasil, 2012.",
             "nota": "Citado como base das etapas 1, 2, 3 e 5 do LGP1, que "
                    "retomam os conceitos de algoritmo do AP1."},
        ],
        "online": [],
    },
    {
        "id": "atc",
        "sigla": "ATC",
        "nome": "Arquitetura de Computadores",
        "cor": "#A78BFA",
        "guias": [
            {"titulo": "ATC — Parte 1: Sistemas de Numeração, Compl. de 2 e Ponto Flutuante",
             "href": "arquitetura_de_computadores/ATC-index-p1.html"},
            {"titulo": "ATC — Parte 2: Memória/Cache, Hamming e Instruções",
             "href": "arquitetura_de_computadores/ATC-index-p2.html"},
        ],
        "principal": {
            "tipo": "Livro-texto",
            "citacao": "STALLINGS, William. Arquitetura e organização de "
                       "computadores. 10. ed. São Paulo: Pearson Education do "
                       "Brasil, 2017. ISBN 978-85-430-2053-2.",
            "nota": "Edição do exemplar consultado (CIP do próprio volume). "
                    "Tradução de Sérgio Nascimento; revisão técnica de Ricardo "
                    "Pannain. Título original: Computer organization and "
                    "architecture: designing for performance.",
        },
        "capitulos": [
            {
                "modulo": "Módulo 1 — Sistemas de numeração (Aulas 01, 02, 04, 11, 13)",
                "itens": [
                    "Aula 01 — Introdução: arquitetura × organização, funções do computador",
                    "Aula 02 — Histórico e evolução (parte 1): ENIAC, von Neumann, "
                    "gerações, lei de Moore",
                    "Aula 04 — Sistemas de numeração (partes 1, 2 e 3)",
                    "Aula 11 — Sistemas de numeração (parte 1)",
                    "Aula 13 — Sistemas de numeração (parte 3)",
                ],
                "pratica": "Laboratórios interativos de conversão no guia "
                           "(Parte 1).",
                "ref_livro": "10. ed.: Cap. 9 — Sistemas numéricos e Cap. 10 — "
                             "Aritmética do computador.",
            },
            {
                "modulo": "Módulo 2 — Memória, cache e aritmética (Aulas 15 a 20)",
                "itens": [
                    "Aula 15 — Visão geral dos sistemas de memória",
                    "Aula 16 — Detecção e correção de erros (Hamming, SEC e SEC-DED)",
                    "Aulas 17 e 18 — Princípios de memória cache e elementos de projeto",
                    "Aula 19 — ULA, representação de inteiros e aritmética com inteiros",
                    "Aula 20 — Representação de ponto flutuante",
                ],
                "pratica": "Simuladores de cache e Hamming no guia (Parte 2).",
                "ref_livro": "10. ed.: Cap. 4 §4.1–4.3 — Memória cache; Cap. 5 §5.2 "
                             "— Memória interna; Cap. 10 §10.1–10.4 — Aritmética "
                             "do computador (pp. 280 a 312).",
            },
            {
                "modulo": "Módulo 3 — Instruções de máquina (Aulas 22 a 24)",
                "itens": [
                    "Aula 22 — Características das instruções de máquina",
                    "Aula 23 — Tipos de operandos",
                    "Aula 24 — Tipos de operações no conjunto de instruções",
                ],
                "pratica": "Ciclos de busca/execução no guia (Parte 2).",
                "ref_livro": "10. ed.: Cap. 12 §12.1–12.4 — Conjuntos de instruções: "
                             "características e funções (pp. 351 a 379).",
            },
        ],
        "complementares": [],
        "online": [],
        "observacoes": [
            "Os fichamentos do curso citam a 8. ed. do Stallings (aritmética no "
            "Cap. 9, instruções no Cap. 10). O exemplar consultado e citado "
            "aqui é a 10. ed., em que os mesmos conteúdos estão nos Cap. 10 e "
            "Cap. 12. As páginas dos Cap. 4, 5 e 10 conferem entre si nas duas "
            "edições.",
        ],
    },
    {
        "id": "so",
        "sigla": "SO",
        "nome": "Sistemas Operacionais",
        "cor": "#4ADE80",
        "guias": [
            {"titulo": "SO — Bloco 1: Escalonamento, Concorrência/IPC e Impasses",
             "href": "Sistemas_operacionais/SO-index-p1.html"},
            {"titulo": "SO — Bloco 2: Memória Virtual, E/S e Segurança Linux",
             "href": "Sistemas_operacionais/SO-index-p2.html"},
        ],
        "principal": {
            "tipo": "Livro-texto",
            "citacao": "TANENBAUM, Andrew S.; BOS, Herbert. Sistemas operacionais "
                       "modernos. 4. ed. São Paulo: Pearson Education do Brasil, "
                       "2016. ISBN 978-85-4301-818-8.",
            "nota": "Tradução de Daniel Vieira e Jorge Ritter; revisão técnica de "
                    "Raphael Y. de Camargo (UFABC). Disponível na Biblioteca "
                    "Virtual Pearson.",
        },
        "capitulos": [
            {
                "modulo": "Módulo 1 — Fundamentos e ambiente de prática",
                "itens": [
                    "Cap. 1 — Introdução: o que é um S.O., máquina estendida, "
                    "gerenciador de recursos, estruturas de núcleo",
                    "Cap. 2 — Processos e threads: estados de processos, "
                    "gerenciamento de threads, introdução à concorrência",
                ],
                "pratica": "Prática no terminal (ls, cd, mkdir, ps, top, kill) em "
                           "Ubuntu ou Debian.",
                "ref_livro": "Complementar: MACHADO, F. B.; MAIA, L. P. Arquitetura "
                             "de Sistemas Operacionais — Cap. 1 e 4.",
            },
            {
                "modulo": "Módulo 2 — Memória, arquivos e entrada/saída",
                "itens": [
                    "Cap. 3 §3.2 — Espaços de endereçamento e swapping",
                    "Cap. 3 §3.3.1 — Memória virtual e paginação (page fault)",
                    "Cap. 4 §4.1.1–4.1.3 — Conceito de arquivos, nomenclatura e extensões",
                    "Cap. 4 §4.3.1 e §4.3.4 — Tabela FAT, inodes e journaling",
                    "Cap. 5 §5.1.1 — Princípios de hardware: dispositivos de bloco vs. caractere",
                    "Cap. 5 §5.1.5 — Interrupções e controladores de dispositivos",
                ],
                "pratica": "Videoaulas de suporte dos roteiros.",
                "ref_livro": "Complementar: SILBERSCHATZ, A. et al. Fundamentos de "
                             "Sistemas Operacionais, 9. ed. — Cap. 8, 9, 10 e 11.",
            },
            {
                "modulo": "Módulo 3 — Escalonamento, concorrência e impasses",
                "itens": [
                    "Cap. 2 §2.3 — Comunicação interprocessos: condições de corrida, "
                    "região crítica, exclusão mútua, semáforos e mutex",
                    "Cap. 2 §2.4 — Escalonamento de CPU: preempção, FCFS, SJF, "
                    "Round Robin, prioridades e filas múltiplas",
                    "Cap. 6 §6.1–6.6 — Recursos, as 4 condições de Coffman, detecção, "
                    "recuperação, prevenção e evitação (Banqueiro)",
                ],
                "pratica": "Ajuste de prioridades (nice, renice) e concorrência com "
                           "scripts Bash.",
            },
            {
                "modulo": "Módulo 4 — Segurança e administração no Linux",
                "itens": [
                    "Cap. 9 — Segurança: ambiente de segurança, matrizes de controle "
                    "de acesso (ACLs) e domínios de proteção",
                    "Cap. 10 — Estudo de caso Unix, Linux e Android: segurança no "
                    "Linux e permissões padrão",
                ],
                "pratica": "Console: useradd, usermod, passwd; chmod e chown; "
                           "automação com pipes, grep, redirecionamento e shell script.",
            },
        ],
        "complementares": [
            {"citacao": "MACHADO, Flaviano B.; MAIA, Luiz Paulo. Arquitetura de "
                        "sistemas operacionais. Rio de Janeiro: LTC.",
             "nota": "Leitura complementar do Módulo 1 (Cap. 1 e 4), indicada pelo "
                    "roteiro do curso."},
            {"citacao": "SILBERSCHATZ, Abraham; OSERMAN, Peter; GALL, Greg. "
                        "Fundamentos de sistemas operacionais. 9. ed. São Paulo: "
                        "Pearson.",
             "nota": "Leitura complementar do Módulo 2 (Cap. 8, 9, 10 e 11), "
                    "indicada pelo roteiro do curso."},
        ],
        "online": [],
    },
    {
        "id": "prex",
        "sigla": "PREX",
        "nome": "Projeto de Extensão 1",
        "cor": "#FBBF24",
        "guias": [],
        "principal": {
            "tipo": "Material-base do curso",
            "citacao": "IFSP. Apostila e apresentações do curso CMPEXT1 — "
                       "Projeto de Extensão 1. São Paulo: Instituto Federal de "
                       "São Paulo, 2026.",
            "nota": "A apostila-matriz tem 19 capítulos e é a espinha dorsal da "
                    "disciplina. A seção \"Referências\" dela (p. 19) é a base "
                    "desta lista.",
        },
        "capitulos": [
            {
                "modulo": "Módulo 1 — Introdução ao gerenciamento de projetos",
                "itens": [
                    "Apostila M1 — Gerenciamento de Projetos CMPEXT1",
                    "Apresentação M1 — Introdução ao Gerenciamento de Projetos",
                    "Apresentação CMPEXT1 — Aula introdutória",
                    "Apostila-matriz — Projeto de Extensão 1",
                ],
                "pratica": "Questionário avaliativo do módulo.",
                "ref_livro": "Base conceitual: PMBOK®, ISO 21500 e PRINCE2®.",
            },
            {
                "modulo": "Módulo 2 — Comunicação e estudo de viabilidade",
                "itens": [
                    "Apostila M2 — Comunicação e Diário de Campo",
                    "Apostila M2 — Estudo de Viabilidade e Business Case",
                    "Apresentações M2 — Estudo de Viabilidade e Técnicas de Comunicação",
                ],
                "pratica": "Síntese do diário de campo e atividades da semana 2.",
                "ref_livro": "Base conceitual: PMBOK® (6. ed., §1.2.6.1) e PRINCE2® "
                             "(desejável × viável × alcançável).",
            },
            {
                "modulo": "Módulo 3 — Engenharia de requisitos",
                "itens": [
                    "Apostila M3 — Engenharia de Requisitos CMPEXT1",
                    "Apresentação M3 — Engenharia de Requisitos",
                    "Apresentação M3 — Termo de Abertura do Projeto",
                ],
                "pratica": "Síntese do diário de campo — semana 3.",
                "ref_livro": "Base conceitual: PMBOK® (TAP, glossário) e Pressman & "
                             "Maxim (prototipagem).",
            },
        ],
        "complementares": [
            {"citacao": "PROJECT MANAGEMENT INSTITUTE. Um guia do conhecimento em "
                        "gerenciamento de projetos (Guia PMBOK®). 7. ed. Newtown "
                        "Square: PMI, 2021.",
             "nota": "Fonte primária do curso para definição de projeto, restrições, "
                    "resolução de conflitos, Business Case e TAP."},
            {"citacao": "PRESSMAN, Roger S.; MAXIM, Bruce R. Engenharia de software: "
                        "uma abordagem profissional. 9. ed. Porto Alegre: AMGH, 2021.",
             "nota": "Citado na apostila-matriz para prototipagem."},
            {"citacao": "SOMMERVILLE, Ian. Engenharia de software. 10. ed. São Paulo: "
                        "Pearson Education do Brasil, 2018.",
             "nota": "Citado na apostila-matriz."},
            {"citacao": "FORBELLONE, André Luiz Villar; EBERSPÄCHER, Henri Frederico. "
                        "Lógica de programação: a construção de algoritmos e "
                        "estruturas de dados. 3. ed. São Paulo: Pearson Prentice "
                        "Hall, 2005.",
             "nota": "Citado na apostila-matriz."},
            {"citacao": "BRASIL. Constituição da República Federativa do Brasil de "
                        "1988. Brasília, DF: Presidência da República, 1988.",
             "nota": "Base legal da extensão (art. 207 — indissociabilidade entre "
                    "ensino, pesquisa e extensão)."},
            {"citacao": "BRASIL. Lei nº 11.892, de 29 de dezembro de 2008. Institui a "
                        "Rede Federal de Educação Profissional, Científica e "
                        "Tecnológica, cria os Institutos Federais de Educação, "
                        "Ciência e Tecnologia. Diário Oficial da União: Brasília, DF, "
                        "30 dez. 2008.",
             "nota": "Base legal da extensão."},
            {"citacao": "BRASIL. Lei nº 13.005, de 25 de junho de 2014. Aprova o "
                        "Plano Nacional de Educação — PNE. Diário Oficial da União: "
                        "Brasília, DF, 26 jun. 2014.",
             "nota": "Base legal da extensão (Meta 12.7)."},
            {"citacao": "BRASIL. Conselho Nacional de Educação; Câmara de Educação "
                        "Superior. Resolução CNE/CES nº 7, de 18 de dezembro de 2018. "
                        "Estabelece as Diretrizes para a Extensão na Educação "
                        "Superior Brasileira. Diário Oficial da União: Brasília, DF, "
                        "19 dez. 2018.",
             "nota": "Base legal da extensão (mínimo de 10% da carga horária)."},
            {"citacao": "INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DE SÃO "
                        "PAULO. Resolução Normativa IFSP nº 5, de 5 de outubro de 2021. "
                        "Estabelece as Diretrizes para a Curricularização da Extensão "
                        "nos cursos de graduação do IFSP. São Paulo: IFSP, 2021.",
             "nota": "Base legal da extensão no IFSP."},
            {"citacao": "INSTITUTO FEDERAL DE EDUCAÇÃO, CIÊNCIA E TECNOLOGIA DE SÃO "
                        "PAULO. Instrução Normativa IFSP nº 5, de 11 de julho de 2022. "
                        "Esclarece e orienta sobre os aspectos operacionais dispostos "
                        "na Resolução Normativa IFSP nº 5/2021. São Paulo: IFSP, 2022.",
             "nota": "Base legal da extensão no IFSP."},
            {"citacao": "FÓRUM DE PRÓ-REITORES DE EXTENSÃO DAS UNIVERSIDADES "
                        "PÚBLICAS BRASILEIRAS. Política Nacional de Extensão "
                        "Universitária. Manaus: FORPROEX, 2012.",
             "nota": "Citado na apostila-matriz."},
        ],
        "online": [],
    },
]


# ======================================================================
#  GERAÇÃO
# ======================================================================

def esc(txt):
    return (str(txt).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def build_data():
    return {
        "referencias": REFERENCIAS,
        "glossario": GLOSSARIO,
    }


def render_js(dados):
    payload = {"referencias": dados["referencias"], "glossario": dados["glossario"]}
    return ("/* Gerado por tools/gerar_biblioteca.py — não editar à mão. */\n"
            "window.BIB = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n")


def _bloco_ref(ref):
    h = []
    h.append('<section class="mat" id="ref-%s" style="--mat-cor:%s">' % (ref["id"], ref["cor"]))
    h.append('  <div class="mat-head">')
    h.append('    <span class="mat-sigla">%s</span>' % esc(ref["sigla"]))
    h.append('    <div>')
    h.append('      <h2>%s</h2>' % esc(ref["nome"]))
    h.append('    </div>')
    h.append('  </div>')

    if ref.get("guias"):
        h.append('  <div class="mat-guias">')
        for g in ref["guias"]:
            h.append('    <a class="guia-chip" href="../%s">%s</a>'
                     % (g["href"], esc(g["titulo"])))
        h.append('  </div>')

    h.append('  <div class="mat-body">')
    h.append('    <div class="col-cap">')

    pr = ref["principal"]
    h.append('      <h3>%s</h3>' % esc(pr["tipo"]))
    h.append('      <p class="ref-citacao">%s</p>' % esc(pr["citacao"]))
    if pr.get("nota"):
        h.append('      <p class="mod-ex"><span>Nota:</span> %s</p>' % esc(pr["nota"]))

    h.append('      <h3 class="cand-title">Capítulos e seções trabalhados</h3>')
    for mod in ref["capitulos"]:
        h.append('      <div class="mod">')
        h.append('        <h4>%s</h4>' % esc(mod["modulo"]))
        h.append('        <ul>')
        for it in mod["itens"]:
            h.append('          <li>%s</li>' % esc(it))
        h.append('        </ul>')
        if mod.get("pratica"):
            h.append('        <p class="mod-ex"><span>Prática:</span> %s</p>'
                     % esc(mod["pratica"]))
        if mod.get("ref_livro"):
            h.append('        <p class="mod-ref"><span>No livro:</span> %s</p>'
                     % esc(mod["ref_livro"]))
        h.append('      </div>')

    for o in ref.get("observacoes", []):
        h.append('      <p class="obs"><span>Observação:</span> %s</p>' % esc(o))

    h.append('    </div>')

    h.append('    <div class="col-arq">')
    if ref.get("complementares"):
        h.append('      <h3>Leituras complementares</h3>')
        for c in ref["complementares"]:
            h.append('      <div class="ref-item">')
            h.append('        <p class="ref-citacao">%s</p>' % esc(c["citacao"]))
            if c.get("nota"):
                h.append('        <p class="ref-nota">%s</p>' % esc(c["nota"]))
            h.append('      </div>')
    if ref.get("online"):
        h.append('      <h3>Materiais online</h3>')
        h.append('      <ul class="files">')
        for o in ref["online"]:
            h.append('        <li><span class="ico">▤</span><a href="%s" target="_blank" '
                     'rel="noopener">%s</a><span class="sz">link</span></li>'
                     % (esc(o["url"]), esc(o["titulo"])))
        h.append('      </ul>')
    h.append('    </div>')
    h.append('  </div>')
    h.append('</section>')
    return "\n".join(h)


def _bloco_glossario():
    h = []
    h.append('<section class="mat" id="glossario-completo" style="--mat-cor:#38BDF8">')
    h.append('  <div class="mat-head">')
    h.append('    <span class="mat-sigla">?</span>')
    h.append('    <div>')
    h.append('      <h2>Glossário de siglas</h2>')
    h.append('      <p class="mat-note">O que significa cada sigla usada no '
             'site e no material do curso.</p>')
    h.append('    </div>')
    h.append('  </div>')
    h.append('  <div class="gloss-grid">')
    for g in GLOSSARIO:
        h.append('    <div class="gloss">')
        h.append('      <span class="gloss-sigla">%s</span>' % esc(g["sigla"]))
        h.append('      <div>')
        h.append('        <h4>%s</h4>' % esc(g["nome"]))
        h.append('        <p>%s</p>' % esc(g["desc"]))
        h.append('      </div>')
        h.append('    </div>')
    h.append('  </div>')
    h.append('</section>')
    return "\n".join(h)


def render_html(dados):
    partes = []
    partes.append("""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Referências Bibliográficas — IFSP ADS 1º Semestre</title>
<meta name="description" content="Livros e materiais usados no 1º semestre do ADS/IFSP, com a edição exata e os capítulos lidos." />
<link rel="stylesheet" href="../assets/style.css" />
</head>
<body class="bib-body">
<header class="topbar">
  <a class="brand" href="../index.html">
    <span class="brand-mark">IFSP</span>
    <span class="brand-txt">
      <strong>Estudos ADS — 1º Semestre</strong>
      <small>Referências Bibliográficas</small>
    </span>
  </a>
  <a class="btn-back" href="../index.html">← Voltar ao início</a>
</header>

<main class="wrap">
  <section class="hero">
    <h1>Referências Bibliográficas</h1>
    <p class="lead">Os livros e materiais efetivamente usados em cada disciplina do
      semestre, com a edição exata e os capítulos lidos. Nenhum arquivo do livro é
      distribuído aqui — esta é a referência para você localizar a obra na
      biblioteca ou na loja.</p>
  </section>
""")
    for ref in dados["referencias"]:
        partes.append(_bloco_ref(ref))
    partes.append(_bloco_glossario())
    partes.append("""</main>
<footer class="foot">
  <p>Referências de uso pessoal de estudo. Capítulos e páginas conforme os roteiros
    oficiais do curso.</p>
</footer>
<script src="../assets/biblioteca.js"></script>
</body>
</html>
""")
    return "\n".join(partes)


def main():
    dados = build_data()

    os.makedirs(ASSETS, exist_ok=True)
    os.makedirs(BIB_DIR, exist_ok=True)

    js_path = os.path.join(ASSETS, "biblioteca.js")
    with open(js_path, "w", encoding="utf-8") as fh:
        fh.write(render_js(dados))

    html_path = os.path.join(BIB_DIR, "index.html")
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(render_html(dados))

    n_refs = sum(len(r["capitulos"]) for r in dados["referencias"])
    n_comp = sum(len(r.get("complementares", [])) for r in dados["referencias"])
    print("referencias: %d disciplinas | %d blocos de capitulos | %d complementares"
          % (len(dados["referencias"]), n_refs, n_comp))
    print("glossario: %d siglas" % len(dados["glossario"]))
    print("gerado:")
    print("  " + os.path.relpath(js_path, ROOT))
    print("  " + os.path.relpath(html_path, ROOT))


if __name__ == "__main__":
    main()
