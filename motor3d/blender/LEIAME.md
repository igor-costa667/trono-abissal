# Personagens no Blender (Igor, 17/12/2026)

Pedido do Igor: modelar os personagens no Blender e animar por lá, semi-realistas, **sem animações do Mixamo**.
Primeiro lote: os do arco atual (Ren, filhote, esqueleto). O Vorgath continua o modelo do Tripo.
Os episódios diários seguem no motor atual até o Igor aprovar a troca.

Blender roda como módulo Python: `pip install --break-system-packages bpy` (5.3). Sem placa de vídeo: o Eevee roda no processador (avisos "EGL Error" são normais).

## Arquivos
- `rig_ren.py <ren_pintado.glb> <saida.blend>`: Ren a partir do modelo pintado (`../modelos/ren_pintado.glb`), com esqueleto de 20 ossos (quadril, coluna, peito, pescoço, cabeça, mochila, ombros, braços, antebraços, mãos, coxas, canelas, pés) e pesos automáticos.
- `modela_filhote.py <vorgath.glb> <vorgath_olhos.json> <saida.blend>`: filhote a partir do lobo do Tripo: cabeça 1,45x, pernas e cauda mais curtas, boca fechada, pelo cinza, olhos amarelos, ombro ~0,45 m.
- `modela_esqueleto.py <saida.blend>`: esqueleto morto-vivo modelado do zero (crânio, órbitas com brilho vermelho, mandíbula, dentes, coluna, costelas, esterno, bacia, ossos longos, mãos e pés), osso velho com manchas. Usa os **mesmos nomes de ossos do Ren**: toda pose de `poses.py` serve nos dois.
- `poses.py`: animação por keyframes. Cada pose diz para onde cada osso aponta (+x = esquerda do personagem, -y = frente, +z = cima) e um giro opcional; `anima(arm, [(quadro, pose), ...])` grava as chaves. Poses prontas: BASE, RESPIRA, GUARDA, GOLPE_ARMA, GOLPE_FIM, ATINGIDO, OFEGANTE; `espelha()` troca o lado.
- `comum.py`: luz de estúdio, câmera e render para conferir.
- `cena_teste.py <pasta>`: cena de 5 s na masmorra (Ren com tocha, esqueleto ataca, Ren é atingido e revida, filhote recua). Salva `cena_teste.blend` e exporta `glb/ren.glb`, `glb/esqueleto.glb`, `glb/filhote.glb` com a animação.
- `teste_a.html`: os .glb do Blender dentro do motor atual (three.js). `node ../servidor.js blender/teste_a.html <pasta> 0 5 30` (de dentro de `motor3d/`).

## Personagens do VRoid (Igor, 17/12/2026: "usa o modelo de personagens do VRoid")
- O VRoid Studio não roda na nuvem: o Igor monta o personagem no VRoid Studio (grátis), exporta **.vrm** e manda.
- `importa_vroid.py <personagem.vrm> <saida.blend> <Nome>`: abre o .vrm com o importador glTF do próprio Blender (o .vrm é um glTF; o complemento VRM de terceiros não foi instalado), tira sobras, prende os ossos de torção (J_Aim/J_Roll) aos ossos do corpo e garante a frente em -y.
- `poses.py` entende os ossos do VRoid (`MAPA_VRM`) e usa a direção real de cada membro (articulação → próxima), então as mesmas poses servem no Ren do Hunyuan, no esqueleto e em qualquer VRoid.
- `cena_vroid.py <personagem.blend> <saida.glb>`: a mesma cena de teste com o VRoid no lugar do Ren, tocha na mão, expressões (Fcl_ALL_Angry, Surprised, Sorrow, boca A) e piscadas (Fcl_EYE_Close) por keyframes. Teste feito com o modelo de exemplo da pixiv (VRM1_Constraint_Twist_Sample, licença VRM 1.0: uso comercial e modificação liberados).
- O glTF importado tem rotação em quatérnio: para girar o personagem, `rotation_mode = 'XYZ'` antes.
- No motor atual, o material do VRoid vem sem luz (MToon → unlit); o `teste_a.html` troca por material que recebe a luz da cena. Abra com `teste_a.html?ren=vroid`.

## Teste A x teste B (17/12)
- A, modelos e animação do Blender + render no motor atual: ~0,6 s por quadro em 1080x1920 (episódio de 45 s ≈ 14 min).
- B, render final no Blender (Eevee no processador, 2 núcleos, sem placa de vídeo): 150 quadros em 540x960 levaram 57 min (22,9 s por quadro). Um episódio de 45 s (1.360 quadros) levaria ~8,6 h em 540x960 e ~30 h ou mais em 1080x1920. Inviável para a rotina das 12h nesta máquina.
- O glTF não leva nós procedurais do Blender: a cor do filhote é exportada como textura nova (`filhote_cinza.png`) e o osso do esqueleto vai com cor fixa.

## Falta
- Rosto do Ren: a cara é a pintura do modelo (não pisca nem mexe a boca). Próximo passo: pálpebras e boca com shape keys.
- Filhote: reprovado pelo Igor (17/12): musculoso demais para filhote (é o Vorgath encolhido). Precisa de modelo próprio: corpo redondo, pelo fofo, patas curtas e grossas, cabeça grande. E o Vorgath é gigante (não pode aparecer pequeno).
- Ren, Eldoran e NPCs: o Igor já tem tudo no VRoid, no projeto do Trono Abissal. Falta ele exportar cada um em .vrm e mandar; aí entram pelo `importa_vroid.py`.
- Ligar os .glb no `episodio.html` (no lugar dos bonecos de cápsulas) e trocar os clipes do Mixamo pelas poses do Blender.

## Modelos gerados (17/12/2026, depois do Igor reprovar o filhote e o esqueleto feitos à mão)
- Referência → TRELLIS (Hugging Face, com o token do Igor numa variável de ambiente, nunca no repositório) → ossos no Blender.
- Referências em `serie/referencias/`: `filhote_referencia.png` (filhote real de ~10 semanas) e `esqueleto_referencia.png` (**sempre em T-pose**: braço colado no quadril faz a malha deformar a bacia, Igor 17/12).
- `rig_humano.py <glb> <saida.blend> --altura=1.8 --frente=-y --nome=Esqueleto --clarear=1.6`: ossos iguais aos do Ren, mãos/joelhos achados na malha, pesos por distância (braço só pega o que está fora do tronco).
- `rig_lobo.py <glb> <saida.glb> --frente=+x --ombro=0.32 --clarear=2.2`: ossos com os nomes do Vorgath (o motor anima com as animações de lobo que já existem), juntas achadas no corpo (patas, ombro, quadril, cabeça, cauda caída), cabeça firme e mandíbula só no queixo. Saída copiada para `../modelos/filhote.glb`; no motor: `"tipo": "filhote"` (ex.: `"tamanho": 0.32`).
- Ren do VRoid (o do Igor): `importa_vroid.py Ren_VRoid.vrm ren_vroid.blend Ren`; mão direita fecha na tocha com `{'fecha': ('R',)}` na pose. O Ren antigo (Hunyuan) ganhou ossos de dedos (`dedos1`, `dedos2`, `polegar`) em `rig_ren.py`.
- `cena_teste2.py`: esqueleto e filhote gerados + Ren; vídeo do teste no motor: `testes/teste_ren_vroid.mp4`.

## Personagens com modelo próprio NO MOTOR (17/12/2026, Igor: "usa as animações do Mixamo" + efeitos de impacto)
- `../modelo3d.js`: no elenco, `{"modelo": "modelos/ren_vroid.vrm"}` ou `{"modelo": "modelos/esqueleto.glb"}`. O modelo usa as mesmas animações do Mixamo do motor (retarget pelo T-pose do próprio arquivo; cada osso calculado a partir do pai de verdade, então o cotovelo não vira para fora), os mesmos efeitos de golpe (rastro, estrela de impacto, linhas, tremida), dedos fechados em punho segurando o objeto, e as expressões do VRoid (raiva, tristeza, susto, piscar, boca falando).
- O Ren do VRoid (`modelos/ren_vroid.vrm`) NÃO vai para o repositório (público; a licença do .vrm é "só o autor"). Para a rotina diária usar, ele precisa ficar num lugar privado (repositório privado ou Drive).
- Filhote no motor: `{"tipo": "filhote", "tamanho": 0.32}` (sem as luzes vermelhas e de preenchimento do Vorgath).
