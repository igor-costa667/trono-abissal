# Aprendizados do canal

O que está funcionando e o que não está, episódio a episódio. A tarefa diária lê isto antes de escrever o próximo episódio e acrescenta uma entrada nova depois de olhar as métricas.

## Regras que valem agora
- Ritmo rápido (padrão do kit): corte a cada ~2 s, legenda karaokê, narrador conduzindo com frases curtas, cortes sem som.
- Primeira frase já na ação. Nada de "Era uma vez".
- Escolha A ou B com consequência das duas opções no cartão final.

- Ação na tela (Igor, 22/11): personagens não podem ficar parados enquanto o narrador conta a ação. Toda ação narrada aparece (serie/acoes.md); abertura com movimento forte nos 3 primeiros segundos.

## Histórico
- Ep. 1 (21/11/2026): 59,5 s, sem anúncio. 327 views, alcance 281, tempo médio 4,9 s (8% do vídeo), 81% pularam nos 3 primeiros segundos, 1 comentário (0,3% das views), 0 compart., 1 salvo, 4 curtidas. Vídeo de vendas (22/11, fora da série): 159 views, 4,7 s, 71% de pulo.
  - Hipótese: o gancho é o problema. "Ren tinha dezoito anos. Nenhum amigo." é apresentação, não ação; quem chega pelo feed não vê motivo para ficar. Pouquíssimos chegam ao cartão A/B, por isso só 1 voto.
  - Mudança do ep. 2: (1) primeira frase com conflito e segredo ("Ren engoliu a raiva. E ficou calado. Foi assim que ouviu o que não devia."), sem apresentação; (2) episódio mais enxuto (144 palavras, ~62 s + 7 s de anúncio). Medir amanhã: skip rate < 81% e tempo médio > 4,9 s.
  - Anúncio do curso: o ep. 1 não tinha anúncio, então ainda não dá para medir o efeito; comparar a partir do ep. 2 (com anúncio).
- Ep. 2 (22/11/2026, medido em 26/11): 69 s com anúncio. 271 views, alcance 244, tempo médio 29,1 s (42% do vídeo; ep. 1: 5,0 s), 48% pularam nos 3 s (ep. 1: 81%), 0 comentários, 0 compart., 0 salvos, 5 curtidas. Ep. 1 atualizado: 336 views, 5,0 s, 81% de pulo.
  - O gancho com conflito e segredo funcionou: o pulo caiu 33 pontos e o tempo médio ficou 6x maior. Manter: primeira frase com tensão, sem apresentação.
  - Anúncio do curso: o ep. 2 já tinha anúncio e mesmo assim reteve muito mais que o ep. 1. Por enquanto o anúncio não está derrubando retenção; alcance um pouco menor (244 x 290), mas o ep. 1 teve mais dias no ar. Seguir medindo.
  - Problema agora: 0 comentário, 0 compartilhamento. Quem assiste não vota. Hipótese: a escolha só aparecia escrita no fim e quase ninguém chega lá (29 de 69 s).
  - Mudança do ep. 3 (26/11): (1) gancho fórmula #3 "Ninguém te conta" com nota 81 ("Ninguém te conta o preço que Ren pagou."), promessa paga antes da metade; (2) pergunta direta ao público no meio do vídeo ("Você pagaria esse preço?") e o narrador lendo a pergunta e as opções A e B em voz alta no fim, com o chamado segue/compartilha. Medir amanhã: comentários > 0 e pulo nos 3 s ≤ 48%.
  - Seguidores: 16 em 26/11. Meta de 100 mil até 11/12 pede ~6.666 por dia; o ritmo real ainda não tem histórico (começa hoje).
- 26/11 (rodada das 12h, ep. 4): ep. 3 com 3,4 h no ar: 184 views, alcance 165, tempo médio 10,2 s (13% de 76,6 s), pulo nos 3 s 43% (ep. 2: 48%; o gancho #3 nota 81 ajudou um pouco), 1 comentário (texto ainda não aparece no Windsor), 0 compart., 0 salvos, 3 curtidas. Tempo médio bem abaixo do ep. 2 (29 s), mas o ep. 2 foi medido com 4 dias no ar; comparar de novo amanhã. Ep. 1 e 2 sem mudança (336 e 271 views). Nenhum voto legível no ep. 3 (o único comentário ainda não tem texto no Windsor): o destino escolheu A (Kagegakure). Seguidores: 16 (sem mudança); faltam 99.984 em 15 dias, ~6.665,6 por dia.
  - Hipótese: com dois episódios por dia, vídeo mais curto deixa mais gente chegar ao cartão A ou B (o ep. 2 reteve 42% de 69 s; o ep. 3 teve 76,6 s com anúncio).
  - Mudança do ep. 4 (só uma): episódio mais curto, 145 palavras, ~63 s de história (ep. 3: 69,9 s). Mantidos: gancho #3 "Ninguém te conta" (nota 81), narrador lendo a pergunta e as opções, chamado segue/compartilha.
  - Técnica: o Whisper do kit separou mal as falas do narrador quando duas frases seguidas terminavam com a mesma palavra ("sombras") e a pausa entre elas era curta; a fala do Kuroha caiu no lugar errado. Correção: antes do render, pôr 0,4 s de silêncio entre as falas do voz_narrador.wav (corte no silêncio mais perto do fim de cada fala) e conferir com o Whisper no timeline_audio.wav.

## Monitor 26/11 17h: voto perdido pelo cache
- O comentário do ep. 3 ("frostheim", voto B) foi feito às 09:42, antes da produção do ep. 4, mas o Windsor só mostrou o texto às 17h (plano sem atualização sob demanda). O ep. 4 saiu com A pelo "destino", contra a regra "se houver voto, o público decide".
- Hipótese: com o cache, a contagem de votos da rotina pode chegar horas atrasada. Sugestão ao Igor (regra não mudada): quando `media_comments_count` for maior que o número de comentários com texto na tabela, tratar como voto pendente e citar no recap; ou assinar o plano Standard do Windsor (atualização de hora em hora).

## 26/11 (rodada das 20h, ep. 5)
- Números: ep. 4 com 7,7 h no ar: 163 views, alcance 145, tempo médio 10,1 s (15% de 69,5 s), pulo nos 3 s 50% (ep. 3: 43,9%), 0 comentários, 0 compart., 0 salvos, 2 curtidas. Ep. 3: 199 views, 11,4 s, 43,9% (sem mudança, cache do Windsor). Seguidores: 16 (sem mudança no dia). Faltam 99.984 em 15 dias: 6.665,6 por dia; ritmo real: 0 por dia.
- Anúncio do curso: não é ele que derruba a retenção. Ep. 1 (sem anúncio) segurou 5,0 s; eps. 2 a 4 (com anúncio) seguraram 10 a 29 s. Quase ninguém chega aos últimos 7 s, então o anúncio quase não é visto.
- Votação do ep. 4: nenhum comentário. O destino seguiu a lore (A, recusar: ética +1, reputação em Kagegakure cai).
- Hipótese: o gancho #3 repetido cansou (pulo 43,9% → 50%) e quem sai cedo nunca descobre que vai votar.
- Mudanças do ep. 5 (os 2 ajustes do monitor): (1) gancho #18 Abre na ação, "Olha só: Ren disse não e virou inimigo." (nota 85,8); (2) "No fim, você decide o que o Ren faz." aos ~9 s. Medir: pulo nos 3 s abaixo de 50% e pelo menos 1 comentário.
- Técnica: o montar_historia juntou duas falas do narrador na cena 2 de novo (pausa de 0,4 s curta demais para o corte por silêncio). Corrigido antes do render: Whisper com marcação de palavras no voz_narrador.wav, corte no ponto mais silencioso entre a última palavra de uma fala e a primeira da seguinte, e 0,6 s de silêncio colado ali. Vale fazer sempre.
- Roteiro: o motor 3D não tem bichos (ratos, coelhos, Vorgath). A descida ao andar 1 da ficha foi adiada; o ep. 5 seguiu a consequência da recusa (expulsão e o desertor, que a lore já prevê: Kuroha é perseguido por ex-companheiros).

## Monitor 27/11 7h: ep. 5 melhor que o ep. 4
- Ep. 5 com ~11 h: 262 views (23/h; ep. 4 ~21/h), pulo nos 3 s 46,3% (ep. 4: 50,7%), 1º compartilhamento da série, 6 curtidas. Tempo médio 9,7 s, igual aos eps. 3 e 4. 0 comentários.
- Hipótese: o gancho #18 Abre na ação funciona melhor que o #3 repetido; o aviso "no fim, você decide" aos 9 s não segurou ninguém além dos 10 s.
- Ajustes para o ep. 6: manter #18; pôr uma revelação ou ameaça nova entre 8 e 12 s.

## 27/11 (rodada das 12h, ep. 6)
- Números (Windsor em cache, iguais aos das 7h): ep. 5 com ~15,7 h: 262 views, alcance 217, tempo médio 9,7 s (14% de 71,2 s), pulo nos 3 s 46,3%, 1 compart., 6 curtidas, 0 comentários. Ep. 4: 173 views, 50,7%. Ep. 3: 211 views, 44,5%. Seguidores: 16 (sem mudança desde 26/11). Faltam 99.984 em 14 dias: 7.141,7 por dia; ritmo real: 0 por dia.
- Votação do ep. 5: nenhum comentário. O destino seguiu a lore (A, ouvir o desertor; entregar à morte iria contra a ética que subiu no ep. 4).
- Hipótese: o #18 Abre na ação segura melhor nos 3 s; o que falta é motivo para passar dos 10 s.
- Mudanças do ep. 6 (os 2 ajustes do monitor): (1) gancho #18 de novo, "Olha só: Kuroha deixou a esposa morrer." (nota 85,8); (2) revelação nova aos 8,7 s, na voz do desertor: "Ela era minha irmã." Medir: tempo médio acima de 10 s e pulo nos 3 s até 46%.
- Roteiro: com o Ren e o desertor na floresta, a escolha virou treino (desertor x Frostheim). Frostheim volta como opção porque teve o único voto de vila (ep. 3).
- Técnica: o Whisper ouviu "Ren ouviu" como "ou Will" e desalinhou a contagem de palavras do corte automático; os cortes da cena 1 foram marcados à mão pelos tempos das palavras. Conferir sempre a lista de palavras antes de colar os silêncios.
- Igor reprovou a 1ª versão do ep. 6 (27/11): personagens se atacando enquanto conversavam, ações sem relação com a narração e "sumiu nas sombras e apareceu atrás do Ren" mostrado como um pulo (o motor não tem sumir/teletransportar). Refeito e republicado: cada ação mostra exatamente o que o narrador conta; nada de golpe ou feitiço em quem está só conversando; a história contada (os ninjas cercando a casa de Kuroha) virou flashback na aldeia. Lição: só narrar o que existe no pacote de ações; o que não existe (teleporte, sumir, carregar alguém) sai do roteiro.

## Monitor 27/11 15h: ep. 6 é o mais compartilhado
- Ep. 6 com ~2,6 h: 149 views (ritmo igual ao do ep. 4 na mesma idade), mas 7 compartilhamentos (eps. 1 a 5 somados: 1), pulo nos 3 s 46,9%, tempo médio 9,4 s, 1 comentário.
- Hipótese: o drama pessoal (esposa morta, "ela era minha irmã", flashback) faz as pessoas mandarem o vídeo; a retenção ainda trava em ~10 s.
- Ajuste para o ep. 7: manter gancho #18 com revelação pessoal/trágica e flashback quando houver história contada.

## 27/11 (rodada das 20h, ep. 7)
- Números (Windsor em cache desde 15h13, iguais aos do monitor): ep. 6 com ~7 h: 149 views, alcance 122, tempo médio 9,4 s (15% de 64 s), pulo nos 3 s 46,9%, 7 compartilhamentos (série inteira antes: 1), 5 curtidas, 1 comentário. Eps. 3 a 5 seguem em 9,7 a 11,2 s de tempo médio. Seguidores: 16 (sem mudança desde 26/11). Faltam 99.984 em 14 dias: 7.141,7 por dia; ritmo real: 0 por dia.
- Votação do ep. 6: 1 voto, B (Frostheim). Primeira vez desde o ep. 3 que o público decide no voto.
- Hipótese: drama pessoal gera compartilhamento, mas ainda não segura além de ~10 s nem vira seguidor. A revelação precisa chegar antes dos 10 s e deixar uma pergunta aberta até o fim.
- Mudanças do ep. 7 (ajuste do monitor aplicado): (1) gancho #18 de novo, "Olha só: um machado, e o Ren caiu." (85,8), com golpe de verdade nos 3 primeiros segundos; (2) revelação pessoal do Bjorn aos ~14 s ("Meu filho também caía assim. Até descer o túnel sozinho.") com flashback do Leif e uma vida em jogo na escolha (descer atrás do Leif x treinar). Medir: compartilhamentos ≥ ep. 6 por hora e tempo médio > 10 s.
- Roteiro: Frostheim entra com o fundador Bjorn (lore) e a regra das runas (reforço físico via mana); a mana exata do Ren vira "dom de runa", ligando ao segredo do ritual. A escolha A prepara a descida ao andar 1 da ficha; o motor 3D não tem bichos, então a descida precisa mostrar o perigo sem animais (escuro, tocha, quedas).

## 28/11 (rodada das 12h, ep. 8)
- Números (Windsor em cache, iguais aos do monitor das 9h): ep. 7 com ~15,5 h: 157 views, alcance 135, tempo médio 9,5 s (14% de 69,6 s), pulo nos 3 s 56,4% (o pior desde o ep. 1), 0 compartilhamento, 0 comentário, 3 curtidas. Ep. 6 na mesma idade: 160 views, 52,9%, 7 compartilhamentos. Seguidores: 16 (sem mudança desde 26/11). Faltam 99.984 em 13 dias: 7.691,1 por dia; ritmo real: 0 por dia.
- Votação do ep. 7: nenhum comentário. O destino seguiu a lore (B, treinar as runas: crescer antes de descer; runa exige nível).
- Hipótese: o gancho de golpe genérico (ep. 7) segura menos que o segredo pessoal na 1ª frase (ep. 6). A revelação aos 13 s chegou tarde demais.
- Mudança do ep. 8 (ajuste do monitor aplicado): gancho #18 com o segredo na 1ª frase, "Olha só: o pai mandou o Leif sozinho pro Abismo." (94,8, a maior nota da série até agora), com o Leif correndo com a tocha já aos 1,8 s, em flashback na aldeia. Segunda revelação aos ~37 s ("só o Leif tinha conseguido isso") e cliffhanger (Leif vivo, tocha no fim). Medir: pulo nos 3 s abaixo de 52,9% e compartilhamentos como no ep. 6.
- Técnica: o faster-whisper novo quebra com caminho de arquivo (av 19: "metadata_errors"); passar o áudio como array numpy (como o kit e o produzir3d já fazem). No 3D, um `impacto` no Bjorn na abertura levou a câmera para ele e o Leif sumiu da tela; com só a investida do Leif na 1ª fala, ele aparece correndo.

## 28/11 (rodada das 20h, ep. 9)
- Números (Windsor em cache desde 15h14, iguais aos do monitor): ep. 8 com ~3 h medidas: 165 views, alcance 145, tempo médio 11,3 s (16% de 70,8 s, o melhor desde o ep. 3), pulo nos 3 s 55% (ep. 7: 58%; ep. 6: 53,1%), 1 compartilhamento, 5 curtidas, 2 comentários (1 voto). Ep. 6 segue o mais compartilhado (8). Seguidores: 16 (sem mudança desde 26/11). Faltam 99.984 em 13 dias: 7.691,1 por dia; ritmo real: 0 por dia.
- Anúncio do curso: segue sem derrubar nada (ep. 1 sem anúncio: 5,5 s de tempo médio; eps. 2 a 8 com anúncio: 9,2 a 28,8 s).
- Votação do ep. 8: 1 voto, A (descer agora). O público decidiu.
- Hipótese: o gancho com segredo (94,8) segurou um pouco mais (tempo médio 11,3 s), mas o pulo nos 3 s quase não mudou (55%). A 1ª frase do ep. 8 durava ~4 s; quem pula sai antes de ouvir o segredo inteiro.
- Mudanças do ep. 9: (1) gancho #18 partido em duas frases curtas, a 1ª com ~2,5 s ("Olha só: Ren desceu sozinho pro Abismo. Uma runa só.", nota 94,8); (2) episódio mais curto, 62 s de história (ep. 8: 70,8 s), com a revelação aos ~12 s ("o Leif tinha três runas") e a ameaça aos ~19 s. Medir: pulo nos 3 s abaixo de 55% e tempo médio acima de 11,3 s.
- Roteiro: o andar 1 tem bichos corrompidos (lore), mas o motor 3D não tem bichos; o perigo ficou só no som ("rosnados") e nas bolas de fogo jogadas no escuro, sem alvo na tela.
- Técnica: o montar_historia separou as 18 falas certinhas sem precisar colar silêncio (o narrador desta vez fez pausas maiores entre as frases).

## 02/12 (rodada das 20h, ep. 10)
- Pausa: nenhum episódio nem monitor rodou de 29/11 a 01/12 (último commit 28/11 21h). O ep. 9 ficou 4 dias sozinho no ar.
- Números (Windsor, 02/12): ep. 9 com ~4 dias: 233 views, alcance 210, tempo médio 7,1 s (11% de 62 s, o pior desde o ep. 1), pulo nos 3 s 61,8% (o pior desde o ep. 1), 0 compartilhamento, 7 curtidas, 2 comentários (2 votos). Ep. 8: 196 views, 9,9 s, 56,5%, 1 compart. Ep. 6 segue o mais compartilhado (8). Seguidores: 18 (16 em 28/11). Faltam 99.982 em 9 dias: 11.109,1 por dia; ritmo real: 0,5 por dia (+2 em 4 dias).
- Pulo nos 3 s subindo desde o ep. 5, sempre com "Olha só:" (#18): 51,8% → 53,6% → 58,6% → 56,5% → 61,8%. O menor pulo da série foi o #3 "Ninguém te conta" no ep. 3 (44,4%).
- Votação do ep. 9: empate 1 x 1 (A @regianecosta969, B @igaocs29hotmailcom). O destino seguiu a lore: B, fugir com o Leif (crescer antes de descer; mana no fim).
- Hipótese: a abertura "Olha só:" cansou (5 episódios seguidos). Quem já viu um episódio reconhece e pula.
- Mudança do ep. 10 (só uma): gancho #27 E se...? com o drama pessoal na 1ª frase, "E se seu pai te mandasse pro Abismo?" (81,4; ~1,9 s). Mantidos: ~59 s de história, confronto pessoal (Leif x Bjorn) e um segredo novo no fim (a forja do andar 8, ficha da temporada). Medir: pulo nos 3 s abaixo de 56,5% e tempo médio acima de 9,9 s.
- Leif ganhou voz própria: Will - Dynamic Voiceover (0YziWIrqiRTHCxeg1lyc).
- Técnica: silêncio de 0,6 s colado entre as falas usando os tempos de palavra que o próprio ElevenLabs devolve (campo `words` do creative_get_flow_run_status), no ponto mais silencioso a ±0,15 s; o montar_historia separou as 19 falas de primeira. "Deu as costas" virou investida do Leif para longe do pai (o motor não vira o personagem no meio da cena).

## 04/12 (rodada das 12h, ep. 11)
- Pausa de novo: nenhuma rodada (episódio nem monitor) em 03/12. O ep. 10 ficou ~1,6 dia sozinho no ar.
- Números (Windsor, cache, 04/12): ep. 10: 205 views, alcance 175, tempo médio 9,8 s (15% de 65,3 s; ep. 9: 7,1 s), pulo nos 3 s 55,9% (ep. 9: 61,8%), 0 compartilhamento, 7 curtidas, 1 comentário (1 voto). Ep. 6 segue o mais compartilhado (8). Seguidores: 18 (igual a 02/12). Faltam 99.982 em 7 dias: 14.283,1 por dia; ritmo real: 0 por dia desde 02/12 (0,25 por dia desde 26/11).
- O #27 E se...? no lugar do "Olha só:" baixou o pulo nos 3 s em 5,9 pontos e subiu o tempo médio em 2,7 s. Mantido.
- Anúncio do curso: segue sem sinal de derrubar nada (ep. 1 sem anúncio: 5,5 s; eps. 2 a 10 com anúncio: 7,1 a 28,8 s).
- Votação do ep. 10: 1 voto, A (ir atrás da forja, @plhx01). O público decidiu. Ética mantém (1): ainda não pegou arma abissal.
- Hipótese: cada pessoa que comenta precisa ver que o voto dela mudou a história; isso pode puxar mais comentários.
- Mudança do ep. 11 (só uma): o narrador diz aos ~3 s "Um voto só decidiu." e a legenda agradece o votante pelo nome. Mantidos: #27 E se...? ("E se uma espada deixasse seus olhos vermelhos?", 81,4; ~2,4 s), ~51 s de história, segredo/ameaça nova (o Vorgath no caminho). Medir: comentários por view acima do ep. 10 (1/205) e pulo nos 3 s até 55,9%.
- Técnica: o Whisper "small" do montar_historia parou de transcrever no meio do áudio do narrador (perdeu as 5 últimas frases) e deslocou as falas da cena 2. Com `WHISPER_MODELO=base` (ou medium) as 13 falas saíram certas. Conferir sempre a lista de falas × trechos antes do render.

## 04/12 (rodada das 20h, ep. 12)
- Números (Windsor, cache, 04/12 19h35): ep. 11 com ~4,5 h: 165 views, alcance 142, tempo médio 10,7 s (17% de 63,5 s, o melhor desde o ep. 8), pulo nos 3 s 39,7% (o menor da série; antes o recorde era 44,4% no ep. 3), 0 compartilhamento, 2 curtidas, 0 comentário. Ep. 10: 205 views, 9,98 s, 55,9%. Seguidores: 18 (igual a 02/12). Faltam 99.982 em 7 dias: 14.283,1 por dia; ritmo real: 0 por dia desde 02/12 (0,25 por dia desde 26/11).
- O #27 E se...? com o "Um voto só decidiu." aos 3 s derrubou o pulo nos 3 s de 55,9% para 39,7%. Gancho e abertura mantidos.
- Votação do ep. 11: nenhum comentário. O destino seguiu a lore (B, caçar no andar 2: "o jogo todo é crescimento antes de descer").
- Hipótese: o gancho segura, mas ninguém comenta porque as duas opções eram só tática (descer x caçar), sem ninguém em jogo. Os episódios com mais reação (ep. 6: 8 compart.; ep. 8 e 9: 2 comentários) tinham uma pessoa em risco ou um segredo de família.
- Mudança do ep. 12 (só uma): dilema pessoal, sobre o Leif e não sobre o caminho (levar o Leif, que confessou querer uma arma da forja, ou mandá-lo para casa e descer sozinho). Mantidos: #27 ("E se seu amigo quisesse uma espada maldita?", 81,4), o aviso do resultado aos ~3 s ("Ninguém votou."), ~55 s de história. Medir: comentários por view acima de 0 e pulo nos 3 s até 45%.
- Técnica: o ElevenLabs bateu limite de concorrência na 4ª voz e tentou de novo sozinho (sem cobrar 2 vezes); é só esperar. Silêncio de 0,6 s colado com os tempos de palavra do ElevenLabs e `WHISPER_MODELO=base`: as 17 falas saíram certas de primeira.

## 05/12: formato curto pedido pelo Igor (vale a partir do ep. 13)
- Pedido do Igor (05/12): gancho com o dilema escrito na tela desde o 1º quadro; cerca de 45 s (ele pediu para não ficar curtinho); opções A/B anunciadas até os 5 s e fixas no topo; cortes a cada 2 a 3 s; legendas grandes; sem anúncio do curso no fim; terminar seco na pergunta; capa com o dilema; um pedido só no fim (salvar ou mandar pra alguém).
- Feito no motor 3D: `gancho_tela` (texto grande desde o quadro 0), barra fixa com A e B no topo ("VOTA NOS COMENTÁRIOS"), sem título/recap quando há `gancho_tela`, cartão final com um pedido só (`escolha.pedido`) no lugar de SEGUE · COMPARTILHA · SALVA · CURTE, e cauda de 1,5 s (`cauda`) no lugar de 6 s. O cartão "Seguir" do HyperFrames e o `cta_curto.mp4` saíram da publicação.
- Medir no ep. 13 contra os eps. 10 a 12: pulo nos 3 s (ep. 11: 39,7%; ep. 10: 55,9%) e tempo médio (ep. 11: 10,7 s em 63,5 s). Views podem não subir de imediato.

## 05/12 (rodada das 12h, ep. 13: A Forja, Parte 1 de 6)
- Números (Windsor, cache, 05/12 11h35): ep. 12 com ~15 h: 147 views, alcance 133, tempo médio 7,8 s (11% de 68,6 s), pulo nos 3 s 65,7% (ep. 11: 40,3%), 0 compartilhamento, 0 salvamento, 4 curtidas, 2 comentários (1 voto). Ep. 11: 170 views, 10,6 s. Seguidores: 18 (igual desde 02/12). Faltam 99.982 em 6 dias: 16.663,7 por dia; ritmo real: 0 por dia desde 02/12 (0,22 por dia desde 26/11).
- Votação do ep. 12: 1 voto, B (@lisandrathaina): o Leif voltou pra Frostheim e o Ren desceu sozinho. "Up" (@s.c.iago) não é voto.
- Hipótese: no ep. 12 o pulo subiu 25 pontos com o mesmo tipo de gancho (#27) do ep. 11; a diferença foi a abertura parada (dois personagens conversando, sem ameaça na tela) e o recap de 3 s. O gancho precisa de perigo visível no 1º quadro.
- Mudança do dia (o formato curto do Igor, ajuste do monitor aplicado): dilema escrito na tela desde o quadro 0, A/B fixas no topo, Vorgath em 3D na abertura, ficha do Ren, ~43 s, sem recap, sem anúncio, um pedido só ("salva"). Gancho #27 "E se o lobo já sentiu seu cheiro?" (87,0). Medir contra o ep. 12: pulo nos 3 s abaixo de 65,7% (meta do plano: abaixo de 50%), tempo médio acima de 7,8 s (meta: 15 s), 5 votos, 1 salvamento.
- Técnica: a 1ª câmera vai para o protagonista em close e o texto do gancho cobre o rosto na capa; com a ação do Vorgath começando antes da 1ª fala (`"em": -1.4`) a câmera abre no lobo. A tocha na mão do Ren parece uma seta laranja (vale melhorar o modelo da tocha).

## 09/12 (rodada das 20h, ep. 14: A Forja, Parte 2 de 6)
- Pausa: nenhuma rodada (episódio nem monitor) de 05/12 à tarde até 09/12 às 19h. O ep. 13 ficou ~4 dias sozinho no ar; o teste da Forja (eps. 13 a 23) só terá 2 ou 3 episódios até 11/12.
- Números (Windsor, cache, 09/12 19h35): ep. 13 (formato curto, 43,4 s): 160 views, alcance 143, tempo médio 9,7 s (22% do vídeo; ep. 12: 7,6 s em 68,6 s, 11%), pulo nos 3 s 38,5% (o menor da série; ep. 12: 66%), 0 compartilhamento, 0 salvamento, 4 curtidas, 0 comentário. Seguidores: 18 (igual desde 02/12). Faltam 99.982 em 2 dias: 49.991 por dia; ritmo real: 0 por dia desde 02/12.
- Meta do plano no ep. 13: pulo abaixo de 50% (sim, 38,5%); tempo médio acima de 15 s (não, 9,7 s); 5 votos (não, 0); 1 salvamento ou compartilhamento (não). O formato curto segura a entrada; o que falta é motivo para comentar.
- Votação do ep. 13: nenhum comentário. O destino seguiu a lore (B, passar sem lutar: guardar a mana, crescer antes de lutar).
- Hipótese: "enfrentar ou passar" era tático de novo, sem ninguém em risco; os episódios com mais reação tinham uma vida em jogo (ep. 6, 8, 9). E o #27 "E se...?" já abriu 4 episódios seguidos.
- Mudanças do ep. 14 (duas): (1) dilema moral com uma vida em jogo: um filhote de lobo sem trevas (lobo de peças cinza, olhos amarelos) foge do Vorgath; salvar gasta a única bola de fogo, fugir deixa o filhote; (2) gancho #3 "Ninguém te conta quem o Vorgath caça." (81,4; ~2,6 s) no lugar do #27 (o #3 já deu o 2º menor pulo da série, 44,4% no ep. 3). Mantidos: formato curto (~45 s), dilema na tela desde o quadro 0, Vorgath na abertura. Pedido do fim: "manda pra quem salvaria o filhote" (ep. 13 foi "salva"). Medir: comentários acima de 0 e pulo nos 3 s até 45%.
- Técnica: o 2º plano da câmera ia para o close do Ren aos 2 s e o texto do gancho cobria o rosto; com mais uma ação nos bichos na 1ª fala (filhote recua em "conta", Vorgath rosna em "caça") a câmera fica nos lobos até os 4 s.

## 10/12 (rodada das 20h, ep. 15: A Forja, Parte 3 de 6)
- Nenhuma rodada (episódio nem monitor) entre 09/12 20h e 10/12 19h30; o ep. 14 ficou ~24 h sozinho no ar.
- Números (Windsor, 10/12 19h35): ep. 14 (44,8 s): 134 views, alcance 115, tempo médio 9,2 s (21% do vídeo), pulo nos 3 s 40,5%, 0 compartilhamento, 1 salvamento (o 1º desde o ep. 1), 1 curtida, 0 comentário. Ep. 13 hoje: 161 views, 9,6 s, 38,3%, 0 comentário. Seguidores: 18 (igual desde 02/12). Faltam 99.982 até 11/12: 99.982 por dia; ritmo real: 0 por dia desde 02/12.
- Formato curto (eps. 13 e 14) × eps. 2 a 12 (com anúncio): pulo nos 3 s 38,3% e 40,5% contra 40,4% a 66,4% (mediana ~53%); tempo médio 9,2 a 9,6 s (21 a 22% do vídeo) contra 7,1 a 11,1 s em ~57 a 71 s (11 a 18%; o ep. 2, com 28,8 s, é a exceção). O curto segura a entrada e a fração assistida; views e comentários não subiram.
- Meta do plano no ep. 14: pulo abaixo de 50% (sim); tempo médio acima de 15 s (não); 5 votos (não, 0); 1 salvamento ou compartilhamento (sim, 1 salvamento).
- Votação do ep. 14: nenhum comentário. O destino seguiu a lore: A, salvar o filhote (o Ren segue o caminho ético; a mana cresce com o uso). A ficha foi para MANA 0.
- Hipótese: o dilema moral com vida em jogo não bastou para comentar; falta um assunto para debater além do voto (o plano pede um mistério por arco).
- Mudanças do ep. 15 (duas): (1) mistério para teoria nos comentários, dito no vídeo e na legenda: "E se o Vorgath for o pai dele?" (o Vorgath parou diante do filhote, não atacou e uivou); (2) gancho #27 com "você" e a ação na hora ("E se seu fogo não parasse o lobo?", 87,0; 2,1 s), com a bola de fogo no Vorgath nos primeiros 3 s. Pedido do fim: "salva pra votar amanhã" (ep. 14 foi "manda"); legenda: "manda pra aquele amigo". Medir: comentários acima de 0 (voto ou teoria) e pulo nos 3 s até 40%.
- Técnica: a fala de abertura com `feitico` + `alvo` no Vorgath e `rosna` em `"em": -1.4` deixou a câmera no lobo na capa; a ficha com `{"mana": "0"}` aparece em amarelo aos ~7 s.

## 11/12 (rodada das 12h, ep. 16: A Forja, Parte 4 de 6)
- Números (Windsor, 11/12 11h45): ep. 15 (42,4 s, ~15 h no ar): **424 views** (2,6x a mediana da série, ~190), alcance 379, tempo médio 9,8 s (23% do vídeo), **pulo nos 3 s 33,2% (o menor da série)**, 2 compartilhamentos, 8 curtidas, 2 comentários (2 votos). Ep. 14: 136 views, 41,5%, 1 salvamento. Ep. 13: 161 views, 38,3%. Seguidores: 19 (+1, o primeiro desde 02/12). Faltam 99.981 hoje (prazo da meta): 99.981 por dia; ritmo real: 1 por dia no último dia, 0,11 por dia desde 02/12, 0,2 por dia desde 26/11.
- Votação do ep. 15: 2 votos, os dois B (@lisandrathaina; @yago46001 "mais Lentra B", lido como "a letra B"). O Ren deixou o filhote com o Vorgath e desceu sozinho.
- O que mudou: o ep. 15 juntou o gancho #27 com "você" e a ação na hora (bola de fogo no Vorgath aos 0-2 s) e um mistério dito no vídeo ("E se o Vorgath for o pai dele?"). Foi o 1º episódio da Forja com voto, com compartilhamento e com seguidor novo. Hipótese: o mistério dá assunto além do voto e o perigo visível no 1º quadro segura a entrada.
- Mudanças do ep. 16 (duas): (1) a consequência do voto vira culpa e dilema moral: o filhote que o público deixou chora lá em cima ("Volta pelo filhote ou segue pra forja?"), e o mistério continua ("Se ele é o pai, por que o filhote chora?"); (2) inimigo novo na tela: o primeiro esqueleto do castelo (andar 6, lore), modelado em 3D (`"tipo": "esqueleto"` no elenco, `motor3d/elenco3d.js`). Mantidos: #27 com "você" ("E se seu fogo acabasse no andar 6?", 81,4), ~41 s, dilema na tela desde o quadro 0. Pedido do fim: "manda pra quem voltaria por ele" (ep. 15 foi "salva"); legenda: "segue pra ver o fim da Forja". Medir: pulo nos 3 s até 35%, comentários 2 ou mais, views acima da mediana.

## 11/12: fim do teste da Forja (eps. 13 a 15 contra o ep. 12)
- O teste teve 3 episódios, não 11 (nenhuma rodada de 05/12 à tarde até 09/12 às 19h).
- Pulo nos 3 s: 38,3% / 41,5% / 33,2% contra 66,4% no ep. 12 (meta abaixo de 50%: sim nos três). Tempo médio: 9,8 / 9,3 / 9,8 s contra 7,5 s (meta acima de 15 s: não). Votos: 0 / 0 / 2 contra 1 (meta 5: não). Salvamento ou compartilhamento: 0 / 1 / 2 contra 0 (meta 1: sim nos eps. 14 e 15). Views: 161 / 136 / 424 contra 161.
- Leitura: o formato curto (~43 s, dilema escrito no quadro 0, sem recap, sem anúncio) corta o pulo nos 3 s pela metade, mas sozinho não traz comentário. O que destravou foi o mistério no ep. 15. O formato longo não foi testado.

## 11/12 (rodada das 20h, ep. 17: A Forja, Parte 5 de 6)
- Números (Windsor, 11/12 19h40): ep. 16 (40,9 s, ~5 h no ar): 163 views, alcance 138, **tempo médio 11,9 s (29% do vídeo, o maior da Forja)**, pulo nos 3 s 43,9%, 0 compartilhamento, 0 salvamento, 2 curtidas, 2 comentários (2 votos em ~3 h, o mais rápido da série). Ep. 15 subiu para 465 views (alcance 419), pulo 36,5%. Seguidores: 19 (igual às 12h). Meta de 100 mil vence hoje: faltam 99.981; ritmo real 1 por dia no último dia, 0,11 por dia desde 02/12.
- Votação do ep. 16: 2 votos, os dois A (@yago46001, @lisandrathaina): o Ren voltou pelo filhote. Os mesmos 2 votantes do ep. 15: a série tem 2 fãs fiéis, não um público que vota.
- Hipótese: a culpa pelo filhote (consequência do voto anterior) segurou mais tempo (11,9 s) e trouxe voto rápido; o pulo subiu um pouco (43,9% contra 33,2%) porque a abertura foi um esqueleto novo, sem o lobo que o público já conhece.
- Mudanças do ep. 17 (duas): (1) resposta ao mistério na tela (o filhote chora porque está virando trevas: pelo escuro, aura roxa e fumaça na cena 2) e mistério novo para teoria ("Será que o Vorgath também já foi filhote?"); (2) dilema com o último recurso da ficha: gastar a única runa para salvar o filhote ou guardar para a forja. Mantidos: Vorgath na abertura, #27 com "seu" ("E se o seu filhote virasse o monstro?", 87,0), ~42 s. Pedido do fim: "salva pra votar amanhã" (ep. 16 foi "manda"); legenda: "manda pra aquele amigo". Medir: pulo nos 3 s até 40%, tempo médio acima de 11 s, 3 votos ou mais (alguém além dos 2 fiéis).

## 12/12: avaliação do Bruno (eps. 14 a 17) e números conferidos
- Windsor, 12/12: ep. 15: 466 views, pulo 36,6%, 9,4 s, 2 compartilhamentos. **Ep. 16: 817 views (recorde), mas pulo 67,8% e tempo médio 4,5 s**: o Instagram levou o ep. 16 a público frio e a abertura com o esqueleto novo não segurou. Ep. 17 (~1 dia): 268 views, pulo 49,4%, 8,5 s, 0 curtida, 1 comentário ("Gasta", @yago46001, conta como A).
- Diagnóstico do Bruno: a distribuição funciona (143 → 466 → 817 views); o gargalo é converter view em voto, curtida e seguidor. Só @lisandrathaina e @yago46001 votam.
- Aplicado na rotina: abertura como a do ep. 15 (ajuste do próximo), um fato curioso conferido por episódio, hashtags #tronoabissal #vocedecide + até 3 do episódio.

## 17/12 (rodada das 12h, ep. 18: A Forja, Parte 6 de 6)
- Pausa: nenhum episódio de 12/12 a 16/12 (só as respostas aos votos saíram em 12/12). O ep. 17 ficou ~5,5 dias sozinho no ar.
- Números (Windsor, 17/12 11h35): ep. 17 (41,7 s): 533 views, alcance 471, tempo médio 5,4 s (13% do vídeo), pulo nos 3 s 64%, 0 compartilhamento, 0 salvamento, 2 curtidas, 1 voto. Ep. 16: 1.002 views (recorde), alcance 921, mas pulo 71,9% e tempo médio 4,1 s. Ep. 15: 467 views, pulo 36,8%, 9,4 s. Seguidores: 20 (+1 desde 11/12). Meta de 100 mil venceu em 11/12: faltam 99.980; ritmo real 0,17 por dia desde 11/12 (0,19 por dia desde 26/11).
- Leitura: quanto mais o Instagram empurra o episódio para público frio (eps. 16 e 17), mais gente pula nos 3 s. Quem não conhece a série não entende "o filhote", "a runa" e o "andar 5" na abertura. O ep. 15, com o lobo levando fogo no 1º segundo, segurou 2x melhor.
- Votação do ep. 17: 1 voto, A ("Gasta", @yago46001). O Ren gastou a última runa e tirou o filhote de perto do Vorgath.
- Mudanças do ep. 18 (duas): (1) gancho #18 Abre na ação ("Olha só: sua última runa no Vorgath.", 100) no lugar do #27 (4 episódios seguidos), com o golpe do Ren no Vorgath na 1ª fala e o dilema dito até os 5 s (ajuste do monitor); (2) fato curioso conferido (filhote de lobo nasce cego e surdo; olhos abrem com 10 a 14 dias, zoológico de San Diego), aos ~19 s e na legenda com #curiosidades, para testar salvamentos. O fato do olfato do lobo ficou de fora: a fonte indicada não abriu e não achei confirmação dos números. Pedido do fim: "manda pra quem desceria" (ep. 17 foi "salva"); legenda: "segue pra ver o que a Forja guarda". Medir: pulo nos 3 s abaixo de 50% e 1 salvamento ou mais.

## 17/12 (Igor, à tarde): mais ação
- Pedido do Igor: os episódios estão parados demais. O episódio mais visto (~1.000 views) teve o encontro com o inimigo e uma luta curta. A partir do ep. 19: uma luta curta em todo episódio, começando nos 3 primeiros segundos, com pelo menos 3 ações físicas seguidas (regra no CLAUDE.md, passo 4). Medir: views e pulo nos 3 s dos episódios com luta contra os eps. 17 e 18.

## 18/12 (rodada das 12h, ep. 19: Andar 7, rumo à forja)
- Números (Windsor, cache, 18/12 11h35): ep. 18 (45,3 s, ~1 dia no ar): só 98 views, alcance 97, tempo médio 9,8 s (22% do vídeo; ep. 17: 5,4 s), pulo nos 3 s 53,4% (ep. 17: 64%; ep. 16: 71,9%), 0 compartilhamento, 0 salvamento, 2 curtidas, 1 comentário (1 voto). Ep. 16: 1.005 views; ep. 17: 533; ep. 15: 471. Seguidores: 20 (igual a 17/12). Meta de 100 mil venceu em 11/12: faltam 99.980; ritmo real 0 por dia desde 17/12, 0,14 por dia desde 11/12.
- Leitura: o gancho #18 com golpe no 1º segundo baixou o pulo (64% → 53%) e dobrou o tempo médio, mas o Instagram quase não distribuiu o ep. 18 (98 views contra 533 do ep. 17 no mesmo dia de vida). Quem entra fica mais; falta alcance. O fato curioso não trouxe salvamento.
- Votação do ep. 18: 1 voto, A (@lisandrathaina): o Ren desceu rumo à forja com o filhote.
- Mudanças do ep. 19 (duas, a regra nova do Igor de 17/12): (1) luta de verdade desde o 1º segundo (esqueleto investe e golpeia o Ren aos 0-3 s → Ren revida com a tocha → o esqueleto cai → os ossos se juntam → o filhote morde), com o dilema nascendo da luta (gastar a última chama ou fugir); (2) personagens com modelo próprio no motor (esqueleto.glb e filhote.glb; o Ren do VRoid não está no repositório e caiu no boneco antigo). Mantidos: #18 Abre na ação ("Olha só: a espada do esqueleto no Ren.", 83,2), ~41 s, fato curioso (olho do lobo com o tapetum lucidum, Wolf Conservation Center). Pedido do fim: "salva pra votar amanhã" (ep. 18 foi "manda"); legenda: "manda pra aquele amigo". Medir: views acima de 300 em 1 dia, pulo nos 3 s abaixo de 50%.
