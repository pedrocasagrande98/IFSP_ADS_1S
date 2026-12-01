# Site de estudos — IFSP ADS, 1º Semestre

Site estático (GitHub Pages) com os guias de revisão em HTML, as **referências
bibliográficas** das disciplinas e um **glossário de siglas**.

## Regra do projeto: só HTML, CSS e JS

O repositório publica **apenas** arquivos de texto (`.html`, `.css`, `.js`) e
texto de referência. **Nenhum PDF, MP3 ou recorte de livro vai para o
repositório.**

Motivo: as obras usadas no semestre são comercializadas. Publicar material
protegido — mesmo em recorte — expõe o autor a problema legal, ainda que o
acervo pessoal tenha sido obtido por download irregular.

Consequência prática: a aba **Referências** informa *qual* livro, *qual*
edição e *quais* capítulos foram trabalhados, para que qualquer pessoa
consiga localizar a obra na biblioteca ou na loja. O conteúdo do livro não
tá aqui — e não precisa estar.

## Estrutura de arquivos

```
Pages/                                     ← raiz do repositório no GitHub
│
├─ index.html                              Home do hub (abas: Guias | Referências | Siglas)
│
├─ assets/
│  ├─ style.css                            Tema escuro, responsivo (celular/tablet/PC)
│  ├─ app.js                               Lógica das abas e render das cartas
│  └─ biblioteca.js                        DADOS das referências e do glossário (GERADO)
│
├─ biblioteca/
│  └─ index.html                           Página standalone de Referências + Glossário (GERADO)
│
├─ Algoritimos_e_linguagem_de_programacao_-_Linguagem_de_programacao_1/
│  └─ LGP-AP1-index.html                   Guia AP1 + LGP1
│
├─ arquitetura_de_computadores/
│  ├─ ATC-index-p1.html                    Guia ATC — Parte 1 (numeração, ponto flutuante)
│  └─ ATC-index-p2.html                    Guia ATC — Parte 2 (memória, cache, Hamming, instruções)
│
├─ Sistemas_operacionais/
│  ├─ SO-index-p1.html                     Guia SO — Bloco 1 (escalonamento, concorrência, impasses)
│  └─ SO-index-p2.html                     Guia SO — Bloco 2 (memória virtual, E/S, segurança)
│
├─ caderno_de_exercicios_praticos_ifsp_ads.html
│                                        Caderno de exercícios (rascunhos salvos no navegador)
│
└─ tools/
   └─ gerar_biblioteca.py                   Gerador das abas Referências e Siglas
```

### O que é escrito à mão e o que é gerado

| Arquivo                        | Origem                                 | Editar à mão? |
| :----------------------------- | :------------------------------------- | :------------ |
| `index.html`                   | escrito à mão                          | sim           |
| `assets/app.js`                | escrito à mão                          | sim           |
| `assets/style.css`             | escrito à mão                          | sim           |
| `assets/biblioteca.js`         | gerado por `tools/gerar_biblioteca.py`  | **não**       |
| `biblioteca/index.html`        | gerado por `tools/gerar_biblioteca.py`  | **não**       |
| os 6 arquivos `*-index*.html`  | escritos à mão (CSS inline / Tailwind CDN) | sim        |

Regra: se você quiser mudar uma referência ou uma sigla, edite
`tools/gerar_biblioteca.py` e rode o gerador. Editar `assets/biblioteca.js` à
mão não funciona: a próxima execução do gerador sobrescreve.

## Como gerar

```bash
python tools/gerar_biblioteca.py
```

Reescreve:

- `assets/biblioteca.js` — dados consumidos pelas abas Referências e Siglas
- `biblioteca/index.html` — página standalone

Não precisa instalar nada: o gerador usa só a biblioteca padrão do Python.

## Publicar no GitHub Pages

1. Crie um repositório (privado ou público).
2. Suba **o conteúdo desta pasta** (`Pages/`) para a branch `gh-pages` ou para
   a branch padrão.
   - Se subir na branch padrão, use `/` como source em Settings → Pages.
   - Se usar `gh-pages`, mantenha o site na raiz dessa branch.
3. Em `Settings → Pages`, escolha a branch e salve. Em ~1 minuto o site fica
   em `https://<usuario>.github.io/<repositorio>/`.

Os links dentro das páginas são **relativos**, então funcionam tanto em
`/<repo>/` quanto em `https://<usuario>.github.io/`.

O tamanho total do site é de cerca de **1 MB** (só texto). O limite de 1 GB do
GitHub Pages não é um problema aqui — justamente porque não subimos PDFs.

## Os guias (páginas-guia)

Os 6 guias são arquivos HTML autocontidos:

- **CSS inline** em `ATC-index-p1/p2.html`, `LGP-AP1-index.html` e no
  `caderno_de_exercicios_praticos_ifsp_ads.html` — abrem offline.
- **Tailwind via CDN** em `SO-index-p1/p2.html` — precisam de internet para
  o estilo (o conteúdo funciona sem).

Todos os 6 têm um link **← Início** no cabeçalho, que volta ao `index.html`,
e o subtítulo traz a disciplina por extenso (para quem chega pelo link de uma
página isolada e não sabe o que é "SO" ou "ATC1").

## Onde vêm as referências

As referências de `tools/gerar_biblioteca.py` foram extraídas do acervo local
do curso, não inventadas:

| Fonte                                                     | O que fornece                  |
| :-------------------------------------------------------- | :----------------------------- |
| `../AP1-falta-capitulos-dos-livros/modulo*/e-m*.md`       | capítulos e páginas do AP1     |
| `../SO-/modulo*/e-m*.md`                                   | seções e capítulos do SO       |
| `../ATC/*/fichamentos*.md`                                 | ponte aula ↔ capítulo do Stallings |
| Materiais de leitura do LGP1 (`../LGP1-/m*/`)              | "Base bibliográfica" de cada etapa |
| `../PREX-/1/materias-de-estudo-01/Apostila_CMPEXT1_*.pdf` | seção "Referências" (p. 19)    |

O acervo original (uma pasta acima de `Pages/`) **não** vai para o repositório
e não deve ser alterado — ele é só a fonte de pesquisa.

## Observações

- Capítulos e páginas citados seguem os roteiros oficiais do curso.
- A referência do Stallings cita a **10. ed.** (edição do exemplar consultado,
  ISBN 978-85-430-2053-2). Os fichamentos do curso citam a 8. ed.; a aba
  Referências registra essa diferença numa observação.
- O `assets/biblioteca.js` é regenerado a partir do Python; não editar à mão.
