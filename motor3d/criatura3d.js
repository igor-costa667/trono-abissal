// Criaturas 3D do Trono Abissal (Igor, 05/12/2026: "quando aparecer um animal ou inimigo, faz uma modelagem 3D").
// Mesmo estilo dos bonecos (peças com sombreamento de desenho e contorno). Animação procedural, sem Mixamo:
// idle (respira), anda, corre, ataque (bote com mordida), uivo, rosna, recua, atingido, queda, levanta, morte.
// No historia.json: elenco { "vorgath": { "nome": "Vorgath", "tipo": "lobo", "cor": "preto", "olhos": "vermelho", "tamanho": 2 } }
// Para um bicho novo: escreva uma função criarX() que devolva o mesmo formato (raiz, B.head, B.hips, B.handR, partes, mats)
// e registre em TIPOS; a animação usa as partes que existirem.
import * as THREE from 'three';
import { toon } from './personagem.js';

const DEG = Math.PI / 180;
const CORES = { preto: 0x34343b, cinza: 0x5d5f68, branco: 0xd9d6cf, marrom: 0x5a3e2a, roxo: 0x3a2350, vermelho: 0x5a1e1e };
const OLHOS = { vermelho: 0xff2a2a, roxo: 0xc060ff, amarelo: 0xffd23c, azul: 0x58c8ff, verde: 0x5dff7a };

function peca(geo, mat, pai, pos = [0, 0, 0], rot = [0, 0, 0], esc = [1, 1, 1]) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(...pos); m.rotation.set(rot[0] * DEG, rot[1] * DEG, rot[2] * DEG); m.scale.set(...esc);
  m.castShadow = true; pai.add(m); return m;
}
const grupo = (pai, pos = [0, 0, 0]) => { const g = new THREE.Group(); g.position.set(...pos); pai.add(g); return g; };
function manchaMacia(cor, a = 1) {   // textura redonda com borda macia (fumaça, brilho)
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); const k = new THREE.Color(cor);
  const rgb = `${Math.round(k.r * 255)},${Math.round(k.g * 255)},${Math.round(k.b * 255)}`;
  gr.addColorStop(0, `rgba(${rgb},${a})`); gr.addColorStop(0.5, `rgba(${rgb},${a * 0.45})`); gr.addColorStop(1, `rgba(${rgb},0)`);
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c);
}
function sprite(tex, aditivo = false) {
  const m = new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, blending: aditivo ? THREE.AdditiveBlending : THREE.NormalBlending });
  m.userData.outlineParameters = { visible: false }; return new THREE.Sprite(m);
}
const brilho = (cor) => { const m = new THREE.MeshBasicMaterial({ color: cor }); m.userData.outlineParameters = { visible: false }; return m; };

// corrupção: rachaduras vermelhas no chão e fumaça preta (lobo do Igor e lobo de peças)
function corrupcao(raiz, S, f) {
  let chao = null, fumaca = [];
  if (f.corrompido !== false) {
    chao = grupo(raiz, [0, 0.012, 0]);
    const lava = brilho(0xff2a12), lava2 = new THREE.MeshBasicMaterial({ color: 0xff5a1a, transparent: true, opacity: 0.18, blending: THREE.AdditiveBlending, depthWrite: false });
    lava2.userData.outlineParameters = { visible: false };
    const rr = (() => { let a = 7; return () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; })();
    for (let i = 0; i < 12; i++) {
      let x = (rr() - 0.5) * 0.35, z = (rr() - 0.5) * 0.9, an = rr() * Math.PI * 2;
      for (let k = 0; k < 3; k++) {
        const len = 0.07 + rr() * 0.12; an += (rr() - 0.5) * 1.1;
        const nx = x + Math.cos(an) * len, nz = z + Math.sin(an) * len;
        const seg = new THREE.Mesh(new THREE.BoxGeometry(len, 0.004, 0.018 - k * 0.003), lava);
        seg.position.set((x + nx) / 2, 0, (z + nz) / 2); seg.rotation.y = -an; chao.add(seg);
        const glow = new THREE.Mesh(new THREE.PlaneGeometry(len, 0.05), lava2);
        glow.position.set((x + nx) / 2, 0.003, (z + nz) / 2); glow.rotation.set(-Math.PI / 2, 0, an); chao.add(glow);
        x = nx; z = nz;
      }
    }
    const luzChao = new THREE.PointLight(0xff3010, 1.4, 2.2 * S, 2); luzChao.position.set(0, 0.15, 0); chao.add(luzChao);
    const tf = manchaMacia(0x07060a, 0.9);
    for (let i = 0; i < 26; i++) {
      const b = sprite(tf); raiz.add(b); fumaca.push({ b, x: (rr() - 0.5) * 0.7, z: (rr() - 0.5) * 1.5, ph: rr(), v: 0.25 + rr() * 0.2, y0: rr() * 0.9 });
    }
  }
  return { chao, fumaca };
}

// ---------------- lobo de peças (o primeiro, de 05/12; hoje é o tipo "lobo_pecas")
function criarLobo(id, f) {
  const S = f.tamanho || (f.colossal ? 1.8 : 1);
  const base = CORES[f.cor] ?? CORES.preto;
  const c = new THREE.Color(base);
  const pelo = toon(base), escuro = toon(c.clone().multiplyScalar(0.55).getHex()), barriga = toon(c.clone().lerp(new THREE.Color(0x8a8590), 0.25).getHex());
  const unha = toon(0x1a1414), dente = toon(0xf2eee0), gengiva = toon(0x6a1d2a), nariz = toon(0x0d0b10);
  const corOlho = OLHOS[f.olhos] ?? OLHOS.vermelho;
  const mats = [pelo, escuro, barriga];

  const raiz = new THREE.Group(); raiz.scale.setScalar(S);
  const corpo = grupo(raiz, [0, 0.92, 0]);                     // centro do corpo (sobe e desce, inclina)
  // tronco: peito largo na frente, quadril mais fino atrás
  peca(new THREE.CapsuleGeometry(0.3, 0.75, 6, 14), pelo, corpo, [0, 0, -0.02], [90, 0, 0], [1, 1.05, 1]);
  peca(new THREE.SphereGeometry(0.38, 18, 14), pelo, corpo, [0, 0.04, 0.38], [0, 0, 0], [1, 1.05, 1.05]);
  peca(new THREE.SphereGeometry(0.3, 16, 12), pelo, corpo, [0, 0.02, -0.5], [0, 0, 0], [1, 0.98, 1.1]);
  peca(new THREE.SphereGeometry(0.27, 16, 12), barriga, corpo, [0, -0.14, 0.05], [0, 0, 0], [0.95, 0.7, 1.9]);
  // pelo eriçado nas costas e no pescoço (espinhos escuros: a corrupção)
  for (let i = 0; i < 9; i++) {
    const z = 0.62 - i * 0.14, h = 0.2 + 0.12 * Math.sin((i / 8) * Math.PI) + (i < 3 ? 0.08 : 0);
    peca(new THREE.ConeGeometry(0.07, h, 6), escuro, corpo, [0, 0.33 - i * 0.008, z], [-35, 0, 0]);
    if (i < 6) for (const s of [-1, 1]) peca(new THREE.ConeGeometry(0.06, h * 0.8, 6), escuro, corpo, [s * 0.17, 0.28, z - 0.04], [-40, 0, s * -28]);
  }
  // pescoço e cabeça
  const pescoco = grupo(corpo, [0, 0.16, 0.6]);
  peca(new THREE.CapsuleGeometry(0.2, 0.28, 6, 12), pelo, pescoco, [0, 0.08, 0.1], [55, 0, 0]);
  for (const s of [-1, 0, 1]) peca(new THREE.ConeGeometry(0.09, 0.32, 6), escuro, pescoco, [s * 0.14, 0.02, 0.02], [-60, 0, s * -25]);   // juba
  const cabeca = grupo(pescoco, [0, 0.26, 0.3]);
  peca(new THREE.SphereGeometry(0.23, 18, 14), pelo, cabeca, [0, 0, 0], [0, 0, 0], [1, 0.9, 1.1]);
  peca(new THREE.CylinderGeometry(0.1, 0.15, 0.36, 12), pelo, cabeca, [0, -0.04, 0.27], [90, 0, 0], [1, 0.85, 1]);   // focinho
  peca(new THREE.SphereGeometry(0.055, 10, 8), nariz, cabeca, [0, -0.01, 0.46], [0, 0, 0], [1.2, 0.85, 1]);
  for (const s of [-1, 1]) {
    peca(new THREE.ConeGeometry(0.075, 0.22, 4), pelo, cabeca, [s * 0.13, 0.22, -0.04], [-8, 45, s * -14], [1, 1, 0.55]);   // orelhas
    // olho: fenda brilhando, inclinada (bravo)
    peca(new THREE.SphereGeometry(0.04, 10, 8), brilho(corOlho), cabeca, [s * 0.1, 0.07, 0.17], [0, 0, s * -22], [1.6, 0.7, 0.6]);
    const gl = sprite(manchaMacia(corOlho), true); gl.scale.set(0.17, 0.1, 1); gl.position.set(s * 0.1, 0.07, 0.2); cabeca.add(gl);
    peca(new THREE.BoxGeometry(0.12, 0.03, 0.05), escuro, cabeca, [s * 0.1, 0.115, 0.17], [0, 0, s * -22]);   // sobrancelha
    // dentes de cima
    for (let k = 0; k < 3; k++) peca(new THREE.ConeGeometry(0.014, 0.06, 5), dente, cabeca, [s * (0.045 + k * 0.025), -0.115, 0.4 - k * 0.07], [180, 0, 0]);
  }
  const fill = new THREE.PointLight(0xc4ccdf, 2.0, 3.2 * S, 1.6); fill.position.set(0.3, 1.9, 1.5); raiz.add(fill);
  const recorte = new THREE.PointLight(0x9aa6c8, 2.2, 3.0 * S, 1.6); recorte.position.set(-0.2, 1.8, -1.4); raiz.add(recorte);
  const luzOlho = new THREE.PointLight(corOlho, 0.8, 1.6 * S, 2); luzOlho.position.set(0, 0.07, 0.3); cabeca.add(luzOlho);
  // mandíbula (abre para morder e uivar)
  const mandibula = grupo(cabeca, [0, -0.1, 0.08]);
  peca(new THREE.BoxGeometry(0.17, 0.06, 0.34), pelo, mandibula, [0, -0.03, 0.17]);
  peca(new THREE.BoxGeometry(0.13, 0.02, 0.3), gengiva, mandibula, [0, 0.005, 0.17]);
  for (const s of [-1, 1]) for (let k = 0; k < 3; k++) peca(new THREE.ConeGeometry(0.012, 0.05, 5), dente, mandibula, [s * (0.04 + k * 0.02), 0.025, 0.3 - k * 0.07]);
  const boca = grupo(cabeca, [0, -0.1, 0.42]);                 // ponto da mordida (efeitos e câmera)
  // cauda em 4 gomos
  const cauda = []; let pai = grupo(corpo, [0, 0.12, -0.72]);
  for (let i = 0; i < 4; i++) {
    const g = grupo(pai, i ? [0, 0, -0.17] : [0, 0, 0]); g.rotation.x = i ? 0.15 : 0.55;
    peca(new THREE.SphereGeometry(0.1 - i * 0.012, 10, 8), i === 3 ? escuro : pelo, g, [0, 0, -0.09], [0, 0, 0], [1, 1, 1.6]);
    cauda.push(g); pai = g;
  }
  // pernas: ombro/quadril (balança), joelho (dobra), pata
  const pernas = [];
  for (const [nome, x, z, tras] of [['fe', 0.19, 0.42, false], ['fd', -0.19, 0.42, false], ['te', 0.18, -0.5, true], ['td', -0.18, -0.5, true]]) {
    const ombro = grupo(corpo, [x, -0.06, z]);
    peca(new THREE.CapsuleGeometry(tras ? 0.12 : 0.1, 0.28, 5, 10), pelo, ombro, [0, -0.2, 0], [0, 0, 0], [1, 1, tras ? 1.25 : 1]);
    const joelho = grupo(ombro, [0, -0.42, 0]);
    peca(new THREE.CapsuleGeometry(0.065, 0.28, 5, 10), pelo, joelho, [0, -0.17, 0]);
    const pata = peca(new THREE.SphereGeometry(0.085, 10, 8), pelo, joelho, [0, -0.36, 0.04], [0, 0, 0], [1, 0.6, 1.4]);
    for (let k = -1; k <= 1; k++) peca(new THREE.ConeGeometry(0.014, 0.05, 4), unha, joelho, [k * 0.035, -0.375, 0.15], [90, 0, 0]);
    pernas.push({ nome, ombro, joelho, tras, pata });
  }
  // pelo desgrenhado nos flancos, no peito e nas coxas (referência do Igor: serie/referencias/vorgath_referencia.png)
  for (let i = 0; i < 7; i++) for (const s of [-1, 1]) {
    const z = 0.5 - i * 0.17;
    peca(new THREE.ConeGeometry(0.08, 0.3, 5), pelo, corpo, [s * 0.3, -0.02 + (i % 2) * 0.08, z], [-75, 0, s * -55]);
    peca(new THREE.ConeGeometry(0.07, 0.26, 5), escuro, corpo, [s * 0.24, -0.2, z + 0.06], [-100, 0, s * -30]);
  }
  for (let k = 0; k < 7; k++) { const a = (k - 3) * 0.22; peca(new THREE.ConeGeometry(0.09, 0.36, 5), escuro, corpo, [Math.sin(a) * 0.3, -0.12 - Math.abs(a) * 0.1, 0.62], [-150, 0, a * 40]); }   // juba do peito
  for (const L of pernas) for (let k = 0; k < 3; k++) peca(new THREE.ConeGeometry(0.06, 0.2, 5), pelo, L.ombro, [(k - 1) * 0.06, -0.33, L.tras ? -0.1 : -0.06], [-150, 0, (k - 1) * 20]);
  const { chao, fumaca } = corrupcao(raiz, S, f);
  raiz.traverse(o => { if (o.isMesh && o.material && !o.material.isMeshBasicMaterial) o.castShadow = true; else if (o.isMesh) o.castShadow = false; });
  return {
    id, raiz, criatura: 'lobo', escala: S, mats,
    B: { head: cabeca, hips: corpo, handR: boca, cabelo: new THREE.Group() },
    partes: { corpo, pescoco, cabeca, mandibula, cauda, pernas, luzOlho, chao, fumaca, y0: 0.92 },
    molas() {},
  };
}

// ---------------- lobo modelado pelo Igor (Tripo, 05/12/2026): modelos/vorgath.glb, com o esqueleto do próprio Tripo.
// Convertido por ferramentas/converter_lobo.py (malha reduzida, olhos achados pela textura, ombro = 1,22 m no tamanho 1).
// Frente do modelo: +X (no GLB); viramos para +Z como os outros personagens.
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
let _gltfLobo = null, _olhosLobo = null;
const _modelos = {};
// arquivo: modelos/vorgath.glb (padrão) ou outro lobo com os mesmos ossos (ex.: modelos/filhote.glb, montado no Blender por blender/rig_lobo.py)
async function carregarLobo(arquivo = 'modelos/vorgath.glb') {
  if (arquivo !== 'modelos/vorgath.glb') {
    if (!_modelos[arquivo]) _modelos[arquivo] = await new GLTFLoader().loadAsync(arquivo);
    _olhosLobo = null; return _modelos[arquivo];
  }
  if (!_gltfLobo) {
    _gltfLobo = await new GLTFLoader().loadAsync('modelos/vorgath.glb');
    _olhosLobo = await (await fetch('modelos/vorgath_olhos.json')).json();
  }
  _olhosLobo = _olhosLobo || await (await fetch('modelos/vorgath_olhos.json')).json();
  return _gltfLobo;
}
const limpa = (n) => n.replace(/[^A-Za-z0-9]/g, '').replace(/^tripo/, '');
async function criarLoboModelo(id, f) {
  const S = (f.tamanho || 1.8);
  const g = await carregarLobo(f.modelo);
  const { clone } = await import('three/addons/utils/SkeletonUtils.js');
  const modelo = clone(g.scene);
  const raiz = new THREE.Group(); raiz.scale.setScalar(S * 0.78);   // no tamanho 1,8 a cabeça fica ~1,6x a altura do Ren (referência do Igor)
  const corpo = grupo(raiz, [0, 0.92, 0]);                // pivô do corpo (sobe, desce, inclina, cai de lado)
  const giro = grupo(corpo, [0, -0.92, 0]); giro.rotation.y = -Math.PI / 2; giro.add(modelo);
  const mats = [];
  const osso = {};
  modelo.traverse(o => {
    if (o.isBone) osso[limpa(o.name)] = o;
    if (o.isMesh) {
      o.castShadow = true; o.frustumCulled = false;
      const m = o.material.clone(); m.metalness = 0; m.roughness = 0.82; m.emissive = new THREE.Color(0, 0, 0);
      if (f.contorno === false) m.userData.outlineParameters = { visible: false }; else m.userData.outlineParameters = { thickness: 0.002 };
      o.material = m; mats.push(m);
    }
  });
  raiz.updateMatrixWorld(true);
  // pose de repouso de cada osso: rotação local e rotação no espaço do modelo (para girar em eixos do modelo)
  const inv = new THREE.Quaternion(); modelo.getWorldQuaternion(inv); inv.invert();
  for (const b of Object.values(osso)) {
    b.userData.q0 = b.quaternion.clone();
    const w = new THREE.Quaternion(); b.getWorldQuaternion(w); b.userData.qm = inv.clone().multiply(w);
    b.userData.qmi = b.userData.qm.clone().invert();
  }
  const pega = (n) => osso[n] || null;
  const cabeca = pega('bone16') || pega('Head0'), focinho = pega('bone18') || cabeca;
  // olhos vermelhos brilhando (os do modelo são laranja)
  const corOlho = OLHOS[f.olhos] ?? OLHOS.vermelho;
  for (const lado of ['esq', 'dir']) {
    const pm = _olhosLobo && _olhosLobo[lado]; if (!pm || !cabeca) continue;
    const pw = modelo.localToWorld(new THREE.Vector3(...pm)); const pl = cabeca.worldToLocal(pw.clone());
    const gl = sprite(manchaMacia(corOlho), true); gl.position.copy(pl);
    const esc = 0.16 / (S * cabeca.getWorldScale(new THREE.Vector3()).x / S); gl.scale.set(esc * 1.1 / S, esc * 0.6 / S, 1); cabeca.add(gl);
    const nucleo = sprite(manchaMacia(0xffd0c0), true); nucleo.position.copy(pl); nucleo.scale.set(esc * 0.3 / S, esc * 0.16 / S, 1); cabeca.add(nucleo);
  }
  // brilho vermelho dos olhos só no Vorgath (no filhote a luz vermelha pintava as patas e o chão)
  const luzOlho = f.modelo ? null : new THREE.PointLight(corOlho, 0.8, 1.6 * S, 2); if (cabeca && luzOlho) { cabeca.add(luzOlho); }
  // luzes próprias do Vorgath (preenchimento e recorte); no filhote, que é pequeno, elas ficariam coladas no corpo e estourariam a cor
  if (!f.modelo) {
    const fill = new THREE.PointLight(0xc4ccdf, 2.2, 3.4 * S, 1.6); fill.position.set(0.3, 1.9, 1.6); raiz.add(fill);
    const recorte = new THREE.PointLight(0x9aa6c8, 2.4, 3.2 * S, 1.6); recorte.position.set(-0.2, 1.9, -1.4); raiz.add(recorte);
  } else {   // filhote: as mesmas duas luzes, mas a ~1 m dele no mundo (a raiz é pequena, então divide a posição pela escala)
    const k = S * 0.78;
    const fill = new THREE.PointLight(0xe8e2d8, 2.0, 3.2, 1.4); fill.position.set(0.5 / k, 1.0 / k, 1.1 / k); raiz.add(fill);
    const recorte = new THREE.PointLight(0xa8b2d0, 1.8, 3.0, 1.4); recorte.position.set(-0.4 / k, 0.9 / k, -1.0 / k); raiz.add(recorte);
  }
  const { chao, fumaca } = corrupcao(raiz, S, f);
  const pernas = [['0LeftLimb', false], ['0RightLimb', false], ['1LeftLimb', true], ['1RightLimb', true]]
    .map(([n, tras]) => ({ a: pega(n + '0'), b: pega(n + '1'), c: pega(n + '2'), tras }));
  const cauda = ['bone19', 'bone20', 'Tail0', 'Tail1', 'Tail2', 'Tail3'].map(pega).filter(Boolean);
  return {
    id, raiz, criatura: 'lobo', modelo: true, escala: S, mats,
    B: { head: cabeca, hips: pega('Spine1') || corpo, handR: focinho, cabelo: new THREE.Group() },
    partes: { corpo, osso, pernas, cauda, pescoco: [pega('Head0'), pega('bone15')], cab: cabeca, mandibula: pega('Mandibula'), luzOlho, chao, fumaca, y0: 0.92, modelo: true, bocaFechada: !!f.modelo },
    molas() {},
  };
}
// gira um osso em torno de eixos do espaço do modelo (frente +X, cima +Y, lado +Z), a partir da pose de repouso
const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion();
const EIXO = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 1, 0), z: new THREE.Vector3(0, 0, 1) };
function girar(b, rots) {
  if (!b) return;
  _q.identity(); for (const [e, a] of rots) if (a) _q.premultiply(_q2.setFromAxisAngle(EIXO[e], a));
  b.quaternion.copy(b.userData.q0).multiply(_q2.copy(b.userData.qmi).multiply(_q).multiply(b.userData.qm));
}
function aplicarModelo(per, p, t) {
  const A = per.partes;
  const tr = p.tremor ? Math.sin(t * 47) * 0.02 * p.tremor : 0;
  A.corpo.position.y = A.y0 + p.y; A.corpo.rotation.set(p.pitch, 0, p.roll);
  // pescoço (2 ossos) e cabeça: + no eixo Z do modelo levanta o focinho
  girar(A.pescoco[0], [['z', p.pesc * 0.55 + tr], ['y', p.gira * 0.3]]);
  girar(A.pescoco[1], [['z', p.pesc * 0.45], ['y', p.gira * 0.3]]);
  girar(A.cab, [['z', -(p.cab - p.pesc * 0.2)], ['y', tr]]);
  // mandíbula (osso criado em 05/12): o modelo vem com a boca aberta. boca 0 = fechada (+0,42 rad), 0,85 = como o modelo veio, 1 = escancarada
  const bo = Math.max(0, Math.min(1.05, p.boca));
  // filhote (bocaFechada): o modelo já vem de boca fechada, então 0 = como veio e abrir é girar para baixo
  girar(A.mandibula, [['z', A.bocaFechada ? -0.5 * bo : (bo <= 0.85 ? 0.42 * (1 - bo / 0.85) : -0.44 * (bo - 0.85) / 0.15)]]);
  const bal = Math.sin(t * 3.1) * p.caudaBal;
  A.cauda.forEach((b, i) => girar(b, [['z', -p.cauda * (i < 2 ? 0.35 : 0.15)], ['y', bal * (0.15 + i * 0.08)]]));
  A.pernas.forEach((L, i) => {
    const [sw, dob] = p.pernas[i];
    girar(L.a, [['z', sw * 0.9]]);
    if (L.tras) { girar(L.b, [['z', dob * 0.55]]); girar(L.c, [['z', -dob * 0.55]]); }
    else { girar(L.b, [['z', -dob * 0.7]]); girar(L.c, [['z', dob * 0.35]]); }
  });
  if (A.luzOlho) A.luzOlho.intensity = 0.8 + 0.4 * Math.sin(t * 5);
  fumacaEChao(A, p, t);
}

// filhote (Igor, 17/12/2026): modelo próprio gerado da referência (serie/referencias/filhote_referencia.png) e montado no
// Blender com os ossos do Vorgath, então usa as mesmas animações. "tamanho": 0.32 dá um filhote de ~30 cm de ombro.
const criarFilhote = (id, f) => criarLoboModelo(id, { ...f, modelo: 'modelos/filhote.glb', corrompido: f.corrompido === true, tamanho: f.tamanho || 0.32 });
const TIPOS = { lobo: criarLoboModelo, vorgath: criarLoboModelo, warg: criarLoboModelo, filhote: criarFilhote, lobo_pecas: criarLobo, cao: criarLobo };
export const eCriatura = (f) => !!(f && f.tipo && TIPOS[f.tipo]);
export async function criarCriatura(id, f) { return await TIPOS[f.tipo](id, f); }

// ---------------- animação
// parâmetros de pose (números, para misturar entre animações)
const P0 = { y: 0, pitch: 0, roll: 0, pesc: 0, cab: 0, gira: 0, boca: 0.05, cauda: 0, caudaBal: 0.25, orelha: 0,
  pernas: [[0, 0], [0, 0], [0, 0], [0, 0]], tremor: 0 };
const lerp = (a, b, k) => a + (b - a) * k;
const sv = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
function mix(a, b, k) {
  const o = {};
  for (const key of Object.keys(P0)) o[key] = key === 'pernas' ? a.pernas.map((p, i) => [lerp(p[0], b.pernas[i][0], k), lerp(p[1], b.pernas[i][1], k)]) : lerp(a[key], b[key], k);
  return o;
}
// passada: trote (diagonais juntas). fase em radianos, amp em rad
function passada(fase, amp, dobra) {
  const L = (ph) => [Math.sin(ph) * amp, Math.max(0, Math.cos(ph)) * dobra];
  return [L(fase), L(fase + Math.PI), L(fase + Math.PI + 0.3), L(fase + 0.3)];   // fe, fd, te, td
}
// chaves no tempo: [[u, {parâmetros}], ...] -> interpola
function chaves(lista, u) {
  let a = lista[0], b = lista[lista.length - 1];
  for (let i = 0; i < lista.length - 1; i++) if (u >= lista[i][0] && u <= lista[i + 1][0]) { a = lista[i]; b = lista[i + 1]; break; }
  if (u <= lista[0][0]) return { ...P0, ...lista[0][1] };
  if (u >= lista[lista.length - 1][0]) return { ...P0, ...lista[lista.length - 1][1] };
  const k = sv((u - a[0]) / Math.max(1e-3, b[0] - a[0]));
  return mix({ ...P0, ...a[1] }, { ...P0, ...b[1] }, k);
}
const AGACHA = [[0.5, 0.9], [0.5, 0.9], [-0.6, 1.1], [-0.6, 1.1]];
function poseDe(anim, u, t, dur) {
  const resp = Math.sin(t * 2.2);
  switch (anim) {
    case 'anda': return { ...P0, y: Math.abs(Math.sin(t * 4.5)) * 0.02, pesc: -0.05, cab: 0.08, pernas: passada(t * 4.5, 0.42, 0.55), caudaBal: 0.3 };
    case 'corre': return { ...P0, y: Math.abs(Math.sin(t * 8)) * 0.06 - 0.03, pitch: Math.sin(t * 8) * 0.05, pesc: -0.25, cab: 0.22, boca: 0.3, orelha: 0.6, pernas: passada(t * 8, 0.85, 1.0), cauda: -0.3, caudaBal: 0.1 };
    case 'ataque': return chaves([
      [0, { y: 0, pesc: -0.1 }],
      [0.3, { y: -0.16, pitch: 0.12, pesc: -0.35, cab: 0.3, boca: 0.25, orelha: 0.8, pernas: AGACHA, cauda: -0.4 }],
      [0.48, { y: 0.12, pitch: -0.25, pesc: 0.1, cab: -0.1, boca: 1.0, orelha: 0.8, pernas: [[-1.0, 0.1], [-1.0, 0.1], [0.7, 0.1], [0.7, 0.1]], cauda: -0.2 }],
      [0.62, { y: 0.0, pitch: 0.08, pesc: -0.15, cab: 0.2, boca: 0.0, orelha: 0.7, pernas: [[0.3, 0.5], [0.2, 0.5], [-0.2, 0.6], [-0.2, 0.6]] }],
      [1.0, { y: 0, pesc: -0.15, cab: 0.15, boca: 0.2, orelha: 0.5, tremor: 0.4 }]], u / Math.max(0.6, dur) * 1.0);
    case 'uivo': return chaves([
      [0, {}],
      [0.15, { y: -0.1, pitch: -0.15, pesc: 0.4, cab: -0.4, boca: 0.75, orelha: -0.3, pernas: [[-0.1, 0], [-0.1, 0], [-0.9, 1.4], [-0.9, 1.4]], cauda: 0.3, caudaBal: 0 }],
      [0.85, { y: -0.1, pitch: -0.17, pesc: 0.45, cab: -0.45, boca: 0.85, orelha: -0.3, pernas: [[-0.1, 0], [-0.1, 0], [-0.9, 1.4], [-0.9, 1.4]], cauda: 0.3, caudaBal: 0, tremor: 0.35 }],
      [1, { pesc: 0, cab: 0, boca: 0.1 }]], u / Math.max(0.5, dur));
    case 'rosna': return { ...P0, y: -0.08, pitch: 0.08, pesc: -0.35, cab: 0.35, boca: 0.3 + 0.08 * Math.sin(t * 30), orelha: 0.9, pernas: [[0.2, 0.4], [0.2, 0.4], [-0.3, 0.5], [-0.3, 0.5]], cauda: -0.5, caudaBal: 0.05, tremor: 0.5 };
    case 'recua': return { ...P0, y: -0.1, pitch: 0.1, pesc: -0.3, cab: 0.3, boca: 0.35, orelha: 1, pernas: passada(t * 5, -0.35, 0.5), cauda: -0.8, caudaBal: 0 };
    case 'atingido': return chaves([[0, {}], [0.15, { y: 0.05, pitch: -0.3, pesc: 0.4, cab: -0.4, gira: 0.4, boca: 0.7, orelha: 1, pernas: [[-0.4, 0.2], [-0.4, 0.2], [0.3, 0.6], [0.3, 0.6]] }], [1, { pesc: -0.2, cab: 0.2, boca: 0.3, orelha: 0.7 }]], u / Math.max(0.4, dur));
    case 'queda': return chaves([[0, {}], [0.2, { y: -0.1, roll: 0.3, pitch: -0.2, boca: 0.6 }], [0.45, { y: -0.52, roll: 1.35, pesc: -0.2, cab: 0.3, boca: 0.4, pernas: [[0.6, 0.3], [0.3, 0.5], [-0.5, 0.5], [-0.2, 0.7]], cauda: 0.2, caudaBal: 0 }], [1, { y: -0.52, roll: 1.35, pesc: -0.15, cab: 0.3, boca: 0.3 + 0.05 * resp, pernas: [[0.6, 0.3], [0.3, 0.5], [-0.5, 0.5], [-0.2, 0.7]], cauda: 0.2, caudaBal: 0 }]], u / Math.max(0.6, dur));
    case 'levanta': return chaves([[0, { y: -0.52, roll: 1.35, pesc: -0.15, cab: 0.3, boca: 0.3, pernas: [[0.6, 0.3], [0.3, 0.5], [-0.5, 0.5], [-0.2, 0.7]], cauda: 0.2, caudaBal: 0 }], [0.5, { y: -0.2, roll: 0.3, pesc: -0.2, cab: 0.3, boca: 0.4, pernas: AGACHA, orelha: 0.8 }], [1, { y: -0.06, pesc: -0.3, cab: 0.3, boca: 0.3, orelha: 0.9, tremor: 0.4 }]], u / Math.max(0.6, dur));
    case 'morte': return chaves([[0, {}], [0.25, { y: -0.1, roll: 0.4, pitch: -0.2, boca: 0.8 }], [0.6, { y: -0.55, roll: 1.4, pesc: 0.1, cab: 0.4, boca: 0.5, pernas: [[0.7, 0.1], [0.5, 0.2], [-0.6, 0.2], [-0.4, 0.3]], cauda: 0.3, caudaBal: 0 }], [1, { y: -0.55, roll: 1.4, pesc: 0.1, cab: 0.4, boca: 0.5, pernas: [[0.7, 0.1], [0.5, 0.2], [-0.6, 0.2], [-0.4, 0.3]], cauda: 0.3, caudaBal: 0 }]], Math.min(1, u / 1.6));
    default: return { ...P0, y: resp * 0.012, pesc: -0.08 + 0.03 * resp, cab: 0.12, boca: 0.08 + 0.04 * Math.max(0, Math.sin(t * 0.9)), orelha: 0.2 };
  }
}
function aplicar(per, p, t) {
  const A = per.partes;
  const tr = p.tremor ? Math.sin(t * 47) * 0.02 * p.tremor : 0;
  A.corpo.position.y = A.y0 + p.y; A.corpo.rotation.set(p.pitch, 0, p.roll);
  A.pescoco.rotation.set(-p.pesc + tr, p.gira * 0.5, 0);
  A.cabeca.rotation.set(p.cab - p.pesc * 0.2, p.gira * 0.5 + tr, 0);
  A.mandibula.rotation.x = Math.max(0, p.boca) * 0.75;
  const bal = Math.sin(t * 3.1) * p.caudaBal;
  A.cauda.forEach((g, i) => { g.rotation.x = (i ? 0.15 : 0.55) + p.cauda * (i ? 0.25 : 0.6); g.rotation.y = bal * (0.5 + i * 0.25); });
  A.pernas.forEach((L, i) => { L.ombro.rotation.x = -p.pernas[i][0]; L.joelho.rotation.x = (L.tras ? -1 : 1) * p.pernas[i][1]; });
  A.cabeca.children.forEach(o => { if (o.geometry && o.geometry.type === 'ConeGeometry' && o.position.y > 0.2) o.rotation.x = (-8 - 40 * p.orelha) * DEG; });
  A.luzOlho.intensity = 0.8 + 0.4 * Math.sin(t * 5);
  fumacaEChao(A, p, t);
}
function fumacaEChao(A, p, t) {
  // fumaça preta subindo do corpo e das patas; rachaduras pulsando
  for (const f of A.fumaca) {
    const k = (t * f.v + f.ph) % 1;
    f.b.position.set(f.x + Math.sin(t * 1.3 + f.ph * 9) * 0.08, f.y0 * 0.6 + 0.1 + k * 1.1 + p.y, f.z);
    f.b.scale.setScalar(0.25 + k * 0.55); f.b.material.opacity = 0.75 * Math.sin(k * Math.PI);
  }
  if (A.chao) A.chao.children.forEach(o => { if (o.isPointLight) o.intensity = 1.2 + 0.5 * Math.sin(t * 3); });
}
// evs: [{t0, t1, anim, pri}] já resolvidos (sem sobreposição). movendo: se está se deslocando (investida/empurrão)
export function animarCriatura(per, t, evs, movendo) {
  let i = evs.findIndex(e => t >= e.t0 && t < e.t1);
  const atual = i >= 0 ? evs[i] : { anim: movendo ? 'corre' : 'idle', t0: t, t1: t + 1 };
  let p = poseDe(atual.anim, t - atual.t0, t, atual.t1 - atual.t0);
  // mistura com o que vinha antes nos primeiros 0,25 s
  const ant = evs.filter(e => e.t1 <= atual.t0 + 1e-3).pop();
  const prevAnim = i >= 0 ? (ant && Math.abs(ant.t1 - atual.t0) < 0.05 ? ant : null) : (evs.filter(e => e.t1 <= t).pop() || null);
  if (prevAnim) {
    const t0 = i >= 0 ? atual.t0 : prevAnim.t1;
    if (t - t0 < 0.25 && !(atual.anim === 'idle' && (prevAnim.anim === 'morte'))) {
      const pp = poseDe(prevAnim.anim, prevAnim.t1 - prevAnim.t0, t, prevAnim.t1 - prevAnim.t0);
      p = mix(pp, p, sv((t - t0) / 0.25));
    }
  }
  if (!evs.length || i < 0) { const m = evs.filter(e => e.t1 <= t).pop(); if (m && m.anim === 'morte') p = poseDe('morte', 9, t, 9); }
  (per.modelo ? aplicarModelo : aplicar)(per, p, t);
}
