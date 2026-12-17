// Personagens com modelo próprio (Igor, 17/12/2026): o Ren do VRoid (.vrm) e o esqueleto gerado por referência e montado no
// Blender (blender/rig_humano.py). No elenco: { "modelo": "modelos/ren_vroid.vrm" } ou { "modelo": "modelos/esqueleto.glb" }.
// Usam as MESMAS animações do Mixamo do motor (mixamo.js): o modelo está em T-pose no arquivo, então o T-pose de referência
// é a própria pose do arquivo. Os ossos que não estão no mapa (UpperChest, ombro, dedos...) ficam na pose do arquivo, e a
// rotação local de cada osso do mapa é calculada a partir do pai de verdade (assim o cotovelo não vira para fora).
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MAPA } from './mixamo.js';

// osso do motor -> nomes possíveis no arquivo (VRoid ou rig_humano.py; o GLTFLoader tira os pontos dos nomes)
const NOMES = {
  hips: ['J_Bip_C_Hips', 'hips'], spine: ['J_Bip_C_Spine', 'spine'], chest: ['J_Bip_C_UpperChest', 'chest'],
  neck: ['J_Bip_C_Neck', 'neck'], head: ['J_Bip_C_Head', 'head'],
  uaL: ['J_Bip_L_UpperArm', 'upper_armL'], faL: ['J_Bip_L_LowerArm', 'forearmL'], handL: ['J_Bip_L_Hand', 'handL'],
  uaR: ['J_Bip_R_UpperArm', 'upper_armR'], faR: ['J_Bip_R_LowerArm', 'forearmR'], handR: ['J_Bip_R_Hand', 'handR'],
  thL: ['J_Bip_L_UpperLeg', 'thighL'], shL: ['J_Bip_L_LowerLeg', 'shinL'], ftL: ['J_Bip_L_Foot', 'footL'],
  thR: ['J_Bip_R_UpperLeg', 'thighR'], shR: ['J_Bip_R_LowerLeg', 'shinR'], ftR: ['J_Bip_R_Foot', 'footR'],
};
const _cache = {};
const _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _v = new THREE.Vector3(), _m = new THREE.Matrix4();

export async function criarDoModelo(id, f) {
  if (!_cache[f.modelo]) _cache[f.modelo] = await new GLTFLoader().loadAsync(f.modelo);
  const { clone } = await import('three/addons/utils/SkeletonUtils.js');
  const modelo = clone(_cache[f.modelo].scene);
  const raiz = new THREE.Group(); raiz.add(modelo);
  if (f.altura_m) {   // escala opcional para uma altura em metros
    const bb = new THREE.Box3().setFromObject(modelo); modelo.scale.setScalar(f.altura_m / (bb.max.y - bb.min.y));
  }
  const ossos = {}; modelo.traverse(o => { if (o.isBone) ossos[o.name] = o; });
  const B = {};
  for (const [r, cands] of Object.entries(NOMES)) B[r] = cands.map(n => ossos[n] || ossos[n.replace(/[.]/g, '')]).find(Boolean);
  const falta = Object.entries(B).filter(([, b]) => !b).map(([r]) => r);
  if (falta.length) throw new Error(`modelo ${f.modelo}: faltam os ossos ${falta.join(', ')}`);
  // materiais: o VRoid vem sem luz (MToon -> unlit); troca por toon que recebe a luz da cena e aceita o contorno
  const mats = [];
  let rostoMalhas = [];
  modelo.traverse(o => {
    if (!o.isMesh) return;
    o.castShadow = true; o.frustumCulled = false;
    const conv = (m) => {
      if (!m) return m;
      const n = new THREE.MeshToonMaterial({ map: m.map || null, color: m.color ? m.color.clone() : 0xffffff, transparent: m.transparent,
        alphaTest: m.alphaTest || (m.transparent ? 0.5 : 0), side: m.side, emissive: 0x000000 });
      if (f.clarear) n.color.multiplyScalar(f.clarear);
      n.userData.outlineParameters = { thickness: 0.0025 }; mats.push(n); return n;
    };
    o.material = Array.isArray(o.material) ? o.material.map(conv) : conv(o.material);
    if (o.morphTargetDictionary && Object.keys(o.morphTargetDictionary).some(k => k.includes('Fcl_'))) rostoMalhas.push(o);
  });
  raiz.updateMatrixWorld(true);
  // T-pose de referência = pose do arquivo, no espaço do personagem (raiz sem giro)
  const restRen = {};
  for (const [r] of MAPA) restRen[r] = B[r].getWorldQuaternion(new THREE.Quaternion());
  const ph = B.hips.parent; const paiQuadril = new THREE.Matrix4().copy(ph.matrixWorld).invert();
  const alturaQuadril = B.hips.getWorldPosition(new THREE.Vector3()).y;
  // mão segurando objeto: um "pegador" no osso da mão com o mesmo jeito da mão do boneco antigo
  // (no T-pose: -Y do pegador aponta para os dedos, +Z para a frente), um pouco para dentro da palma
  const pegador = {};
  for (const s of ['L', 'R']) {
    const mao = B['hand' + s]; const g = new THREE.Object3D(); mao.add(g);
    const alvoQ = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), s === 'R' ? -Math.PI / 2 : Math.PI / 2);
    const mq = mao.getWorldQuaternion(new THREE.Quaternion()); g.quaternion.copy(mq.clone().invert().multiply(alvoQ));
    const ms = mao.getWorldScale(new THREE.Vector3()).x || 1;
    const dentro = new THREE.Vector3(s === 'R' ? -0.02 : 0.02, -0.025, 0).applyQuaternion(mq.clone().invert());
    g.position.copy(dentro.divideScalar(ms));
    pegador[s] = g;
  }
  // dedos fechados (o Mixamo não mexe nos dedos): fecha em punho em volta do cabo
  dobrarDedos(ossos, raiz);
  const per = {
    id, raiz, modelo3d: true, B: { ...B, handR: pegador.R, handL: pegador.L, maoR: B.handR, maoL: B.handL },
    restRen, alturaQuadril, mats, rostoMalhas,
    molas() {},
    // pose do Mixamo (mixamo.js: poseDoClipe) -> ossos do modelo, com o pai de verdade de cada osso
    aplicar(p, base) {
      raiz.position.set(base.x, 0, base.z); raiz.rotation.set(0, base.ry, 0); raiz.updateMatrixWorld(true);
      const rq = raiz.getWorldQuaternion(new THREE.Quaternion()), rqi = rq.clone().invert();
      // quadril: a posição vem no espaço da raiz; passa para o espaço do pai do quadril (fixo)
      _v.copy(p.hips); B.hips.position.copy(_v.applyMatrix4(_m.copy(raiz.matrixWorld)).applyMatrix4(_m.copy(ph.matrixWorld).invert()));
      const mundo = p.mundo;   // rotação de cada osso no espaço do personagem (mixamo.js: delta do Mixamo * T-pose do modelo)
      for (const [r] of MAPA) {
        const b = B[r]; b.parent.updateWorldMatrix(true, false);
        b.parent.getWorldQuaternion(_q); _q.premultiply(rqi);            // pai no espaço do personagem
        b.quaternion.copy(_q.invert().multiply(mundo[r]));
      }
    },
    // expressões do kit -> expressões do VRoid; piscar; boca falando
    rosto(e, piscar, fala) {
      const brava = clamp((e.sob - 0.15) / 0.35), triste = clamp((-e.sob - 0.15) / 0.25), susto = clamp((e.boca[1] - 1.5) / 0.7);
      const feliz = clamp((e.boca[0] - 1.3) / 0.3) * (1 - brava);
      for (const m of rostoMalhas) {
        const d = m.morphTargetDictionary, w = m.morphTargetInfluences, set = (n, x) => { const i = d[n]; if (i !== undefined) w[i] = x; };
        set('Fcl_ALL_Angry', brava * 0.9); set('Fcl_ALL_Sorrow', triste * 0.9); set('Fcl_ALL_Surprised', susto * 0.9); set('Fcl_ALL_Joy', feliz * 0.7);
        set('Fcl_EYE_Close', Math.min(1, piscar));
        set('Fcl_MTH_A', Math.min(1, fala || 0));
      }
    },
  };
  return per;
}
function clamp(x) { return Math.max(0, Math.min(1, x)); }
function dobrarDedos(ossos, raiz) {
  // gira cada falange em volta de um eixo do personagem: dedos (que apontam para fora no T-pose) dobram para baixo (palma)
  const rq = raiz.getWorldQuaternion(new THREE.Quaternion());
  for (const s of ['L', 'R']) {
    const k = s === 'L' ? 1 : -1;
    for (const dedo of ['Index', 'Middle', 'Ring', 'Little', 'Thumb']) {
      for (let j = 1; j <= 3; j++) {
        const b = ossos[`J_Bip_${s}_${dedo}${j}`]; if (!b) continue;
        const ang = dedo === 'Thumb' ? [0, 0.5, 0.6, 0.5][j] : [0, 1.25, 1.5, 1.0][j];
        const eixo = dedo === 'Thumb' ? new THREE.Vector3(0, k, 0) : new THREE.Vector3(0, 0, -k);
        // rotação no mundo em volta do eixo, levada para o espaço local do osso
        b.updateWorldMatrix(true, false);
        const wq = b.getWorldQuaternion(new THREE.Quaternion());
        const R = new THREE.Quaternion().setFromAxisAngle(eixo.applyQuaternion(rq), ang);
        const loc = wq.clone().invert().multiply(R).multiply(wq);
        b.quaternion.multiply(loc);
      }
    }
  }
}
