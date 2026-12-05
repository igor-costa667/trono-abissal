# Motor 3D do Trono Abissal (protótipo, 22/11/2026)

Pedido do Igor: movimento fluido em 3D, como a série "Ether 2050" do @gabriel.cta. Protótipo: `testes/prototipo_3d_ren.mp4`.

- `personagem.js`: Ren em 3D estilizado (peças presas a um esqueleto, sombreamento de desenho, contorno), rosto com expressões, cabelo e mochila com balanço.
- `anim.js`: poses em graus, curvas suaves entre poses, caminhada com o pé travado no chão, molas (movimento secundário).
- `cenario.js`: céu, campo de treino de Valdenmoor, boneco de palha, luzes.
- `prototipo.html`: a cena (andar, preparar, golpe, tranco, cair sentado), câmera em 5 planos, HUD de jogo, efeitos.
- `servidor.js`: renderiza quadro a quadro no Chromium (three.js). `node servidor.js prototipo.html - 0 8.6 30 | ffmpeg ...`
- Dependências: `npm i three@0.160.0` (node_modules fora do git). Render: ~0,9 s por quadro (1 min de vídeo ≈ 27 min).

## Regras de visual (Igor, 22/11/2026)
- Tem que parecer **série animada**, não jogo. HUD limpo.
- Elementos de jogo só pontuais e rápidos, quando a história pede: levou golpe → barra de vida aparece, mostra a perda e some; subiu de nível → aviso curto; resultado de um teste → painel rápido. Nada fixo na tela (sem barra de vida/mana o tempo todo).
- Movimento: o Igor aprovou a fluidez do protótipo. Próximo passo: animações reais do Mixamo (pasta animacoes/).

## Animações reais do Mixamo (25/11/2026)
- `mixamo.js`: carrega os .fbx de `animacoes/` (Y Bot, T-pose, cm) e redireciona cada osso para o esqueleto do Ren pela diferença em relação ao T-pose. `sequencia()` encadeia clipes com transição suave (mistura), quadril contínuo entre um clipe e outro e raiz andando nos clipes "In Place" na velocidade medida do pé de apoio (o pé não patina).
- `prototipo_mixamo.html`: cena de teste só com movimento capturado (chega andando, golpe no boneco de palha, o boneco volta e derruba o Ren, ele levanta, gesto de raiva, guarda). HUD só no golpe (vida aparece, perde, some). Vídeo: `testes/prototipo_3d_mixamo.mp4`.
- `teste_mixamo.html`: folha de conferência. `?f=0.5` mostra o Ren no meio das 28 animações; `?clip=Getting%20Up` mostra 28 quadros de uma animação só (bom para achar o tempo de cada fase).
- `sfx_mixamo.py`: efeitos e trilha da cena (`python3 sfx_mixamo.py <pasta scripts do kit>` dentro de `saida/`).
- Render: `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers node servidor.js prototipo_mixamo.html saida/quadros 0 13.41 30` (~1 s por quadro) e depois ffmpeg com `saida/sfx.wav` + `saida/musica.wav`.

## Ren modelado em 3D (26/11/2026)
- `modelos/ren_hy.glb`: forma gerada no Hunyuan 3D a partir de `serie/referencias/3d/ren_frente.png` (só malha, sem cor).
- `modelos/ren_modelo.obj`: a mesma malha em cm, pés no chão, olhando para +Z (a versão que foi para o Mixamo).
- `ferramentas/pintar_modelo.py`: pinta o modelo projetando as 3 vistas de referência (frente, costas, lado), ignora o fundo branco e preenche o que nenhuma vista enxerga com a cor da vizinhança. Sai `modelos/ren_pintado.glb` (com UV e textura 2048) e `modelos/ren_textura.png`.
- `ferramentas/esqueleto_modelo.py`: esqueleto montado no código (o auto-rig do Mixamo recusou o modelo 3 vezes sem dizer o motivo). Juntas colocadas à mão na forma do modelo; pesos por difusão na malha a partir dos ossos, com a mochila presa ao peito. Sai `modelos/ren_esqueleto.json`.
- `personagem_modelo.js`: carrega o modelo pintado com o esqueleto (mesmo formato do Ren de peças, então serve no `mixamo.js`). `naMao()` prende a espada.
- `prototipo_modelo.html`: a cena do boneco de palha com o Ren modelado. Vídeo: `testes/prototipo_3d_modelo.mp4`. `ver_modelo.html` mostra o modelo pintado de 4 lados.
- Ainda falta: rosto com expressão (hoje o rosto é a pintura parada, sem piscar nem mudar a boca) e cabelo com mola.

## Episódios em 3D: Ren de cápsulas + Mixamo (26/11/2026)
Decisão do Igor: os episódios passam para o 3D usando o Ren de peças/cápsulas (`personagem.js`) com as animações do Mixamo. O Ren modelado (Hunyuan) fica de lado até ele achar outro jeito de modelar.
- `produzir3d.py`: entra o mesmo `historia.json` e as mesmas vozes do kit. O kit faz a linha do tempo (`montar_historia.py`) e a trilha; este script monta o plano e renderiza a cena 3D. `--quadros 2,15,fim` só confere imagens. `--audio video.mp4 --cortar 7` faz um teste com o áudio de um episódio já publicado (o Whisper acha o tempo das falas), sem gastar voz.
- `episodio.html`: a cena. Personagens nos lugares da cena (`x`, `olhando`), clipes do Mixamo por fala (fala → Talking; `pose` → Pointing, Thinking, Arguing...; `acao` → golpe, erra, feitiço, faísca, investida, pulo, atingido, queda, ofegante, aura, impacto, com reação do alvo), boca no ritmo da voz, piscar, expressões, câmera com corte a cada ~2 s (geral, médio, close, ombro, dupla, ação) que desvia de quem está na frente, e por cima: título do episódio, "VOCÊS ESCOLHERAM", legenda karaokê, etiqueta de personagem novo e o cartão A ou B.
- `elenco3d.js`: qualquer personagem da ficha em cápsulas (pele, cabelo, careca, barba curta/longa, coroa, fone, manto/túnica, cor da roupa, corpo, altura) e objetos na mão (espada, machado, cajado, tocha, escudo).
- `cenarios3d.js`: palácio (sala do trono, dia/noite), campo de treino, quarto gamer, floresta, aldeia, masmorra, templo. Nomes do kit que não existem caem no mais parecido.
- Render: ~0,6 s por quadro em cada processo; `--partes 2` usa 2 núcleos (1 min de vídeo ≈ 9 a 10 min).
- Teste: `testes/teste_3d_ep02.mp4` (o ep. 2 refeito em 3D com o áudio publicado).
- A rotina só usa o 3D quando `serie/estado.json` tiver `"motor": "3d"` (passo 6-3D do CLAUDE.md).

## Criaturas (05/12/2026)
- `criatura3d.js`: bichos e inimigos no estilo dos bonecos, com animação procedural (sem Mixamo): idle, anda, corre, ataque (bote), uivo, rosna, recua, atingido, queda, levanta, morte. `criarCriatura(id, ficha)` devolve o mesmo formato dos personagens (`raiz`, `B.head`, `B.hips`, `B.handR` = boca, `mats`), então câmera, efeitos, alvo de feitiço e golpe funcionam igual. O `episodio.html` usa a criatura quando o elenco tem `"tipo"` conhecido (`lobo`).
- Vorgath (referência do Igor em `serie/referencias/vorgath_referencia.png`): lobo negro colossal, pelo eriçado, olhos vermelhos brilhando, rachaduras vermelhas no chão e fumaça preta.
- `ver_criatura.html?anim=<anim>&vista=lado|frente|tres4|baixo&tam=1.8`: folha de conferência com o Ren ao lado.
- Bicho novo: escreva `criarX()` no mesmo formato e registre em `TIPOS`.
- 05/12: o Vorgath agora é o modelo 3D do Igor (Tripo): `modelos/vorgath.glb` (malha reduzida de 704 mil para 60 mil faces, texturas de cor e normal, esqueleto de 33 ossos do próprio Tripo) e `modelos/vorgath_olhos.json` (posição dos olhos, achada pela cor laranja da textura, para o brilho vermelho). Conversão: `python3 -I ferramentas/converter_lobo.py <fbx> modelos/vorgath.glb <pasta .fbm das texturas>` (Blender via `pip install --break-system-packages bpy`). As mesmas animações procedurais giram os ossos (`girar()` em eixos do modelo: frente +X, cima +Y, lado +Z). O lobo de peças continua como `"tipo": "lobo_pecas"`.
- 05/12 (pedido do Igor): o esqueleto do Tripo não tinha mandíbula e a boca ficava aberta o tempo todo. O `converter_lobo.py` agora cria o osso `Mandibula` (articulação no canto da boca, filho da cabeça `bone_16`) e passa para ele o maxilar de baixo, com dentes de baixo e língua, em transição suave até a bochecha (687 vértices). No motor, `boca` 0 = fechada (+0,42 rad), 0,85 = como o modelo veio, 1 = escancarada. O bote (`golpe`) abre tudo no salto e fecha de uma vez na mordida.
