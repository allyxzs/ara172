<p align="center"><img src="assets/demo.gif" alt="ARA 172 Vendas sem Pressão em ação" width="820"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo ARA 172" width="96"></p>

# ARA 172 — Vendas sem Pressão

> Vender bem é ajudar a decidir: escutar primeiro, mostrar valor, nunca inventar urgência.

Ferramenta de prática para quem vende sem querer empurrar: treine **respostas a objeções** (preço, tempo, confiança, concorrência, necessidade, autoridade) com nota por **escuta, valor, ética e próximo passo** — frases de pressão como "só hoje" e "última chance" derrubam a nota — e leia seu **funil** com conversões e toques por pessoa, para insistência não virar pressão.

Faz parte da família **1xx Fundamentos & Aprendizado** dos agentes ARA.
Roda **100% local e privado**: servidor só em `127.0.0.1:1720`, sem rede
externa, sem CDN, sem telemetria, só biblioteca padrão de Python e zero
dependências. Nenhum dado sai da sua máquina.

## O que ele faz

- **Classificação de objeções** em seis categorias, para responder ao que a pessoa realmente disse.
- **Avaliação consultiva da resposta** — escuta (validação + pergunta), valor (resultado, não recurso), ética (sem urgência inventada) e próximo passo pequeno.
- **Funil ético** — conversão entre etapas e toques por pessoa, com alerta quando a insistência passa do ponto.
- **CLI + API JSON + interface web** — mesmo núcleo nos três, tudo offline.

## Demo (saída real, determinística e offline)

```console
$ ./bin/ara172 demo
ARA 172 — Vendas sem Pressão · demo offline (referência 2026-12-16, dados fictícios)
Objeção (preço): "Achei caro, está fora do orçamento" → 82/100 (consultiva)
Objeção (tempo): "Agora não tenho tempo para isso" → 0/100 (empurrando a venda)
  ⚠ pressão detectada: "só hoje" — urgência inventada quebra confiança
  ⚠ pressão detectada: "última chance" — urgência inventada quebra confiança
  ⚠ pressão detectada: "vai perder" — urgência inventada quebra confiança
  ⚠ pressão detectada: "se não fechar" — urgência inventada quebra confiança
Objeção (concorrência): "Já uso o fornecedor atual e funciona" → 62/100 (em construção)
Objeção (confiança): "E se não funcionar para a minha equipe?" → 64/100 (em construção)
Funil ético · conversas: 40 pessoas · 1.0 toques/pessoa
Funil ético · demonstrações: 22 pessoas · conversão 55% · 1.4 toques/pessoa
Funil ético · testes: 12 pessoas · conversão 55% · 1.5 toques/pessoa
Funil ético · clientes: 7 pessoas · conversão 58% · 1.1 toques/pessoa
Nota média das respostas: 52/100
```

## Interface

![Print da interface](assets/print.png)

Dashboard escuro âmbar com cartões de vidro e neon âmbar: o herói é o **funil ético** em trapézios decrescentes com pessoas, conversão e toques por etapa; ao lado, os cenários de objeção em pílulas e a avaliação da sua resposta ao digitar.

## Gráfico gerado pelo próprio código

![Gráfico da demo](assets/grafico.svg)

O comando `grafico` regenera `assets/grafico.svg` byte a byte a partir dos
dados fixos da demo; o `make check` confere com `diff`.

## Como rodar

Pré-requisito: Python 3.10+ (só biblioteca padrão).

```console
./bin/ara172 demo                                  # demonstração offline
./bin/ara172 analisar exemplo/vendas-exemplo.json   # comando principal no exemplo
./bin/ara172 grafico assets/grafico.svg            # regenera o gráfico
./bin/ara172 serve                                 # http://127.0.0.1:1720
./bin/ara172 --version
```

Ou pelos atalhos: `make demo`, `make serve`, `make test`, `make check`.

## API JSON (só localhost)

| Rota | Método | O que devolve |
|---|---|---|
| `/api/health` | GET | `{"ok":true,"agente":"ara172","porta":1720}` |
| `/api/demo` | GET | resultado completo da demo determinística |
| `/api/analisar` | POST | avalia respostas a objeções e o funil enviados em JSON |

Formato de entrada: veja `exemplo/vendas-exemplo.json` (`respostas` com `objecao`/`resposta` e `funil` com `etapa`/`pessoas`/`toques`).

## Testes

```console
make check   # testes + gráfico byte a byte + demo + exemplo
```

9 testes `unittest` cobrindo núcleo (classificação, resposta consultiva, pressão derrubando a ética, funil e insistência, entradas inválidas), demo/gráfico determinísticos e servidor (health, página, demo, POST e erros).

## Privacidade e limites honestos

- Nada é enviado para fora: sem contas, sem nuvem, sem analytics. Os textos
  que você digita ficam na memória do processo local.
- A avaliação é heurística por palavras-chave: ela treina o hábito, mas não substitui escutar a pessoa de verdade nem garante venda.
- É uma ferramenta de prática e reflexão para iniciantes, não substitui
  mentoria, terapia, aconselhamento jurídico ou experiência real.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
