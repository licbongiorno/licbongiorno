/* Genera la imagen para compartir (1200×630) de cada artículo: assets/img/og/<artículo>.jpg
   Composición: a la izquierda, disciplina, título y firma en texto; a la derecha, la ilustración
   propia del artículo (la misma del sistema visual de ilustraciones.py, en su formato «og»).
   Uso (desde la carpeta del proyecto): node herramientas/generar_og_articulos.js [--todo] [slug…]
   Sin --todo solo genera las que faltan. Requiere Playwright y python3.
   Después, correr python3 build.py (la usa automáticamente si existe). */
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const raiz = path.resolve(__dirname, '..');
const f64 = (n) => fs.readFileSync(path.join(raiz, 'assets/fonts', n)).toString('base64');
const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');

(async () => {
  const lista = JSON.parse(execFileSync('python3', [path.join(raiz, 'ilustraciones.py'), 'og'], { maxBuffer: 1 << 28 }).toString());
  const pedidos = process.argv.slice(2).filter((x) => !x.startsWith('--'));
  fs.mkdirSync(path.join(raiz, 'assets/img/og'), { recursive: true });
  const fuentes = `@font-face{font-family:PF;src:url(data:font/woff2;base64,${f64('playfair-display-normal.woff2')})}
    @font-face{font-family:PFI;src:url(data:font/woff2;base64,${f64('playfair-display-italic.woff2')})}
    @font-face{font-family:MS;src:url(data:font/woff2;base64,${f64('montserrat-normal.woff2')})}`;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  let n = 0;
  for (const a of lista) {
    const destino = path.join(raiz, 'assets/img/og', `${a.slug}.jpg`);
    if (pedidos.length && !pedidos.includes(a.slug)) continue;
    if (!pedidos.length && !process.argv.includes('--todo') && fs.existsSync(destino)) continue;
    const [titulo, ...resto] = a.titulo.split(':');
    const sub = resto.join(':').trim();
    const largo = titulo.length;
    const html = `<style>${fuentes}
      body{margin:0;width:1200px;height:630px;background:#F6F1EB;position:relative;overflow:hidden}
      .t{position:absolute;left:72px;top:68px;width:500px;height:494px;display:flex;flex-direction:column}
      .k{font-family:MS;font-size:15px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:#4A5A3C}
      .k i{font-style:normal;color:#8A8478;letter-spacing:.1em}
      h1{font-family:PF;font-weight:400;font-size:${largo > 46 ? 46 : largo > 30 ? 54 : 62}px;line-height:1.07;color:#26241F;margin:24px 0 0;letter-spacing:-.8px}
      .sub{font-family:PFI;font-size:${sub.length > 60 ? 23 : 27}px;line-height:1.28;color:#4A5A3C;margin-top:18px}
      .pie{margin-top:auto;font-family:MS;font-size:16px;color:#4D493F;display:flex;align-items:center;gap:14px}
      .pie span{width:34px;height:34px;border-radius:50%;background:#F4A261;flex:none}
      .pie b{font-family:PF;font-weight:400;font-size:22px;color:#26241F;display:block;margin-bottom:3px}
      .ilus{position:absolute;right:0;top:0;width:600px;height:630px;background:${a.fondo}}
      .ilus svg{width:600px;height:630px;display:block}
    </style>
    <div class="t"><div class="k">${esc(a.disciplina)}${a.categoria && a.categoria !== a.disciplina ? ` <i>· ${esc(a.categoria)}</i>` : ""}</div><h1>${esc(titulo)}</h1>${sub ? `<div class="sub">${esc(sub.charAt(0).toUpperCase() + sub.slice(1))}</div>` : ''}
    <div class="pie"><span></span><div><b>Lic. Nicolás Bongiorno</b>Psicólogo clínico · M.P. 8209 · loquetehabita.com</div></div></div>
    <div class="ilus">${a.svg}</div>`;
    await p.setContent(html);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: destino, type: 'jpeg', quality: 80 });
    n++;
  }
  await b.close();
  console.log(`Imágenes para redes generadas: ${n}`);
})();
