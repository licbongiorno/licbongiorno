/* Atlas del cerebro: modelo 3D (BodyParts3D, CC BY-SA 2.1 JP). Se carga solo al pedir la vista 3D. */
import * as THREE from "../vendor/three/three.module.min.js";
import { GLTFLoader } from "../vendor/three/GLTFLoader.js";
import { OrbitControls } from "../vendor/three/OrbitControls.js";

const TEJIDO = 0xe6cdb8, PROFUNDO = 0xc9a48c, LIQUIDO = 0x9fc3d1, SEL = 0xe08e4f;
const PROF = { hipocampo: 0xd7a46f, amigdala: 0xc98a6b, talamo: 0xb9a3c9, hipotalamo: 0xc8a2b4, caudado: 0x9fb48a, putamen: 0x8fa878,
  "globo-palido": 0xb7c49d, fornix: 0xefe3d0, "cuerpo-calloso": 0xf1e6d6, septum: 0xe2d2bf, "cuerpos-mamilares": 0xd4a7a0,
  pineal: 0xd9b99b, hipofisis: 0xd59f93, mesencefalo: 0xd2b29a, puente: 0xd8bba3, bulbo: 0xd2b29a, cerebelo: 0xdcc0a8, insula: 0xd8b49c };

export function iniciar(cont, op) {
  cont.innerHTML = "";
  cont.classList.remove("cargando");
  const barra = document.createElement("div");
  barra.className = "cz3d-barra";
  barra.innerHTML = [["lat-izq", "Lateral izq."], ["lat-der", "Lateral der."], ["sup", "Superior"], ["inf", "Inferior"], ["fro", "Frontal"], ["pos", "Posterior"], ["med", "Medial"]]
    .map(([k, n]) => `<button type="button" data-v3="${k}">${n}</button>`).join("") +
    '<label><input type="checkbox" data-corteza checked> Corteza</label><label><input type="checkbox" data-giro> Girar</label>';
  const lienzo = document.createElement("div");
  lienzo.className = "cz3d-lienzo";
  const tip = document.createElement("div");
  tip.className = "cz3d-tip"; tip.hidden = true;
  lienzo.appendChild(tip);
  cont.append(barra, lienzo);
  let ancho = lienzo.clientWidth || 600, alto = lienzo.clientHeight || 460;
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.setSize(ancho, alto);
  renderer.localClippingEnabled = true;
  renderer.domElement.setAttribute("aria-label", "Modelo 3D del encéfalo: arrastrá para rotar, pellizcá o usá la rueda para acercar, tocá una estructura para ver su ficha");
  renderer.domElement.setAttribute("role", "img");
  lienzo.appendChild(renderer.domElement);
  const escena = new THREE.Scene();
  const camara = new THREE.PerspectiveCamera(35, ancho / alto, 0.01, 50);
  camara.position.set(4.2, 0.4, 0.6);
  escena.add(new THREE.HemisphereLight(0xfff6ea, 0x8a7465, 1.25));
  const luz = new THREE.DirectionalLight(0xffffff, 1.6); luz.position.set(-3, 4, 3); escena.add(luz);
  const luz2 = new THREE.DirectionalLight(0xffe8d6, .7); luz2.position.set(3, -1, -3); escena.add(luz2);
  const ctl = new OrbitControls(camara, renderer.domElement);
  ctl.enableDamping = true; ctl.dampingFactor = .08; ctl.minDistance = 1.2; ctl.maxDistance = 8; ctl.rotateSpeed = .8;
  const corte = new THREE.Plane(new THREE.Vector3(-1, 0, 0), 0);
  let nodos = {}, mapa = {}, inverso = {}, corteza = new Set(), mallas = [];
  let est = op.estado || { colores: {}, sel: "", atenuar: false }, medial = false, mostrarCorteza = true;

  const aviso = document.createElement("p"); aviso.className = "cz3d-cargando"; aviso.textContent = "Cargando el modelo 3D…"; lienzo.appendChild(aviso);
  Promise.all([fetch(op.mapa).then(r => r.json()), new GLTFLoader().loadAsync(op.glb)]).then(([m, gltf]) => {
    mapa = m.mapa; corteza = new Set(m.corteza);
    for (const [id, v] of Object.entries(mapa)) for (const n of v.nodos) (inverso[n] = inverso[n] || []).push(id);
    gltf.scene.traverse(o => {
      if (!o.isMesh) return;
      const n = o.name || (o.parent && o.parent.name);
      if (!o.geometry.attributes.normal) o.geometry.computeVertexNormals();
      const base = n === "ventriculos" ? LIQUIDO : corteza.has(n) ? TEJIDO : (PROF[n] || PROFUNDO);
      o.material = new THREE.MeshStandardMaterial({ color: base, roughness: .78, metalness: 0, transparent: n === "ventriculos", opacity: n === "ventriculos" ? .55 : 1, side: THREE.DoubleSide });
      o.userData = { nodo: n, base };
      nodos[n] = o; mallas.push(o);
    });
    escena.add(gltf.scene);
    aviso.remove();
    actualizar(est);
    vista("lat-izq");
  }).catch(() => { aviso.textContent = "No se pudo cargar el modelo 3D."; });

  function idsDeNodo(n) {
    const ids = (inverso[n] || []).filter(id => !/^lobulo-/.test(id));
    const exacto = ids.find(id => mapa[id] && mapa[id].nodos.length === 1 && !mapa[id].aprox);
    return exacto || ids.find(id => mapa[id] && mapa[id].nodos.length === 1) || ids[0] || (inverso[n] || [])[0];
  }
  function actualizar(e) {
    est = e;
    const color = {}, selN = new Set();
    for (const [id, c] of Object.entries(e.colores || {})) for (const n of (mapa[id] ? mapa[id].nodos : [])) color[n] = c;
    if (e.sel && mapa[e.sel]) mapa[e.sel].nodos.forEach(n => selN.add(n));
    const hay = Object.keys(color).length > 0 || selN.size > 0;
    for (const o of mallas) {
      const n = o.userData.nodo, mat = o.material;
      const visible = mostrarCorteza || !corteza.has(n) || selN.has(n) || color[n];
      o.visible = !!visible;
      mat.color.set(selN.has(n) ? SEL : color[n] ? color[n] : o.userData.base);
      mat.emissive.set(selN.has(n) ? 0x5a2a0c : 0x000000);
      const fantasma = hay && (e.atenuar || selN.size) && !selN.has(n) && !color[n] && n !== "ventriculos";
      mat.transparent = fantasma || n === "ventriculos";
      mat.opacity = n === "ventriculos" ? .55 : fantasma ? (corteza.has(n) ? .12 : .35) : 1;
      mat.depthWrite = !fantasma;
      mat.clippingPlanes = medial ? [corte] : [];
      mat.needsUpdate = true;
    }
  }
  const D0 = 4.3;
  // El modelo está en ejes anatómicos: +x = izquierda del cuerpo, +y = arriba, +z = adelante.
  const VISTAS = { "lat-izq": [D0, .3, .4], "lat-der": [-D0, .3, .4], sup: [0, D0, .01], inf: [0, -D0, .01], fro: [0, .2, D0], pos: [0, .2, -D0], med: [D0, .2, .3] };
  function vista(k) {
    medial = k === "med";
    const [x, y, z] = VISTAS[k];
    camara.position.set(x, y, z); camara.up.set(0, 1, 0);
    if (k === "sup" || k === "inf") camara.up.set(0, 0, 1);
    ctl.target.set(0, 0, 0); ctl.update(); actualizar(est);
    barra.querySelectorAll("[data-v3]").forEach(b => b.setAttribute("aria-pressed", b.getAttribute("data-v3") === k ? "true" : "false"));
  }
  barra.addEventListener("click", ev => { const b = ev.target.closest("[data-v3]"); if (b) vista(b.getAttribute("data-v3")); });
  barra.querySelector("[data-corteza]").addEventListener("change", ev => { mostrarCorteza = ev.target.checked; actualizar(est); });
  barra.querySelector("[data-giro]").addEventListener("change", ev => { ctl.autoRotate = ev.target.checked; ctl.autoRotateSpeed = 1.2; });
  // Selección y nombre al pasar el puntero.
  const ray = new THREE.Raycaster(), p = new THREE.Vector2();
  let abajo = null;
  function pick(ev) {
    const r = renderer.domElement.getBoundingClientRect();
    p.set(((ev.clientX - r.left) / r.width) * 2 - 1, -((ev.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(p, camara);
    const hits = ray.intersectObjects(mallas.filter(o => o.visible && !(o.material.transparent && o.material.opacity < .5)), false)
      .filter(h => !medial || h.point.x <= 0.001);
    return hits[0] ? hits[0].object.userData.nodo : null;
  }
  renderer.domElement.addEventListener("pointerdown", ev => { abajo = [ev.clientX, ev.clientY]; });
  renderer.domElement.addEventListener("pointerup", ev => {
    if (!abajo || Math.hypot(ev.clientX - abajo[0], ev.clientY - abajo[1]) > 5) return;
    const n = pick(ev); if (n && n !== "ventriculos") op.elegir(idsDeNodo(n));
  });
  renderer.domElement.addEventListener("pointermove", ev => {
    if (ev.pointerType !== "mouse") return;
    const n = pick(ev);
    if (!n || n === "ventriculos") { tip.hidden = true; renderer.domElement.style.cursor = ""; return; }
    const r = lienzo.getBoundingClientRect();
    tip.textContent = op.nombre(idsDeNodo(n)) || n; tip.hidden = false;
    tip.style.left = (ev.clientX - r.left + 12) + "px"; tip.style.top = (ev.clientY - r.top + 12) + "px";
    renderer.domElement.style.cursor = "pointer";
  });
  renderer.domElement.addEventListener("pointerleave", () => { tip.hidden = true; });
  function tamanio() {
    ancho = lienzo.clientWidth; alto = lienzo.clientHeight;
    if (!ancho || !alto) return;
    renderer.setSize(ancho, alto); camara.aspect = ancho / alto; camara.updateProjectionMatrix();
  }
  new ResizeObserver(tamanio).observe(lienzo);
  const reducir = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reducir) ctl.enableDamping = false;
  (function bucle() { requestAnimationFrame(bucle); if (!lienzo.isConnected || lienzo.offsetParent === null) return; ctl.update(); renderer.render(escena, camara); })();
  return {
    actualizar,
    zoom(d) { if (d === 0) return vista("lat-izq"); const f = d > 0 ? .8 : 1.25; camara.position.multiplyScalar(f); ctl.update(); },
  };
}
