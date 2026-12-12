# Teste de 7 dias: arco "A Forja" (eps. 13 a 23, 05 a 11/12/2026)

Plano que o Igor mandou em 05/12/2026, juntando ideias de dois criadores de referência (Pedro e Gabriel). É um teste de 7 dias, não uma mudança para sempre: no dia 11/12 a rotina compara os eps. 13 a 23 com o ep. 12 e manda ao Igor a decisão sugerida (formato curto ou longo, 3 a cada 2 dias ou outra frequência, arco seguinte).

## Ponto de partida (05/12)
- 18 seguidores, 13 posts. Últimos 28 dias: 3.149 views, 2.419 viewers, 17 visitas ao perfil, 140 interações.
- Ep. 12: pulo nos 3 s 64,6% a 65,4%, tempo médio 7,9 a 8,1 s em 69 s, 0 salvamentos, 0 compartilhamentos, 1 voto.

## Meta do teste (por episódio, eps. 13 a 23)
- Pulo nos 3 s abaixo de 50%; tempo médio acima de 15 s; pelo menos 5 votos; pelo menos 1 salvamento ou compartilhamento.
- Não é promessa de viralizar: é o sinal de que o formato novo segura mais que o antigo.

## 1. O arco: "A Forja, Parte X de 6"
- Eps. 13 a 18 são um arco só: o Ren desce sozinho ao andar 5, enfrenta o Vorgath e tenta chegar à forja do andar 8 (a lore manda: a arma abissal fica no andar 8; empunhá-la é o fim da temporada da ficha).
- Cada episódio é "Parte X de 6" (`"arco": "A FORJA · PARTE X DE 6"` no historia.json) e tem um objetivo fechado naquele episódio.
- Ficha fixa do Ren (`estado.json` → `estado_do_ren.ficha`), sem inventar número a cada episódio. Começo do arco: LV 7, mana para 1 bola de fogo, 1 runa, 0 ouro, tocha para 10 min. Toda mudança aparece na tela (`"ficha"` na fala em que muda) e é gravada de volta no `estado.json`.
- Um mistério proposital por arco, para debate nos comentários (ex.: "O Vorgath sempre foi um lobo?"). Não pode contradizer a lore: o Vorgath é uma criatura corrompida e não fala.

## 2. Formato do vídeo
- Curto (padrão, episódios de decisão): cerca de 45 s. 0-3 s dilema na tela, sem recap; 3-15 s consequência de A com número e imagem forte; 15-27 s consequência de B; 27-40 s o Ren no meio da ação; fim: pergunta, A, B, "Comenta A ou B" + um pedido, corte seco.
- Longo (teste, no máximo 2 vezes na semana, no lugar do curto): 90 a 120 s, só se tiver 3 payoffs (ex.: subir de nível, item novo e habilidade nova; ou ouro, ferimento e revelação), um a cada 30 s no máximo. Com 1 decisão só, volta para o curto. Registrar `"formato": "longo"` no episódio.
- Nos dois: A e B na tela desde o começo, corte a cada 2 a 3 s, legendas grandes, sem anúncio do curso, capa com o dilema.

## 3. Dilema moral, não só tático
- Trocar "descer agora ou treinar" por custo humano: "Salvar o Leif e perder a forja, ou pegar a arma e deixar o Leif?", "Gastar a última runa para lutar ou para curar?".
- Toda opção tem preço claro; na legenda, o preço vai entre parênteses.

## 4. Legenda em 5 partes (ajustada às regras de pedido)
1. Cena concreta com número: "Andar 5. Vorgath na frente. Ren com mana para 1 fogo só."
2. A e B com o preço: "🅰️ Enfrenta o Vorgath (força total, mas a mana pode acabar) / 🅱️ Passa sem lutar (guarda mana, mas se for visto não tem fuga)".
3. Pergunta pessoal: "E você, no lugar do Ren, faria o quê?"
4. Quem decidiu o anterior, pelo nome: "A @lisandrathaina decidiu sozinha o Episódio 12."
5. Voto com prazo + UM pedido extra, alternando: "Manda pra aquele amigo que sempre escolhe lutar." ou "Segue pra ver o fim da Forja." (o `legenda.py` reprova 3 pedidos; o plano original tinha 3).
- Prazo do voto: a hora em que o próximo episódio é produzido. Episódio das 12h → "fecha hoje às 19h"; das 20h em dia ímpar → "fecha amanhã às 19h"; das 20h em dia par → "fecha amanhã às 11h".
- Hashtags: até 5 (limite do `legenda.py`): #tronoabissal + o monstro, o item ou a habilidade do episódio (ex.: #vorgath #lobo #rpg) e #curiosidades quando houver um fato curioso no vídeo.

## 5. Frequência (Igor, 05/12/2026: 3 episódios a cada 2 dias, no lugar dos 2 por dia do plano)
- Dias ímpares: 12h e 20h. Dias pares: só 20h. Com 3 a cada 2 dias, o teste de 05 a 11/12 vai do ep. 13 ao ep. 23 (não 26).
- Episódio que cita quem votou e responde uma teoria só quando houver teoria e votos para responder, sem deixar de avançar a história.
- Feito pelo Igor no app (a API não faz): enquete A/B no Story todo dia e fixar o Episódio 1 no perfil.

## 6. Comunidade
- Citar quem votou (legenda; e no vídeo da noite, se for um episódio de resposta).
- Responder teoria, não só voto (rascunhos no resumo, passo 8b).

## 7. Medir e decidir (por episódio)
- Anotar views, alcance, pulo nos 3 s, tempo médio, curtidas, comentários (voto x debate), salvamentos, compartilhamentos e seguidores do dia. Visita ao perfil por Reel não existe no Windsor (só para posts que não são Reel): o Igor vê no app.
- Pulo nos 3 s acima de 70% → trocar a fórmula do gancho no próximo.
- Tempo médio abaixo de 10 s num episódio longo → voltar para o curto.
- Muitas views e poucos comentários → o dilema não era debatível: dilema moral.
- Muitos comentários e poucos seguidores novos → pedir para seguir na legenda e lembrar o Igor de fixar o Episódio 1.
- 11/12: comparar os eps. 13 a 23 com o 12 e mandar a decisão sugerida ao Igor.

## 8. Depois do teste (Igor, 12/12/2026, com a avaliação do Bruno)
- Frequência: 1 episódio por dia às 12h (bate com a bio). Votação fecha às 11h do dia seguinte, igual no vídeo, na legenda e no Story.
- A rotina responde cada voto pelo nome (CLAUDE.md, passo 2). Fixar um comentário com o placar parcial e a enquete A/B no Story ficam com o Igor no app (a API não faz).
- Um fato curioso conferido por episódio (CLAUDE.md, passo 4) e hashtags #tronoabissal #vocedecide #forja + até 2 do episódio.
- Ficha com VIDA 70 (10 HP por nível).
