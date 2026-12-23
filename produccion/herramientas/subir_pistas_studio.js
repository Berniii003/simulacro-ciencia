// Pega este archivo en la página https://studio.youtube.com/video/<ID>/translations y llama a go().
//   go(['la','en'], 'Y4_sol_apagado', null, '<commit>')   audio + subtítulos + título y descripción
//   resto('en', 'Y4_sol_apagado', '<commit>')             solo los subtítulos que falten
//   solotexto(['la','en'], 'C1_rayo', '<commit>')         canales sin «Funciones avanzadas»: sin audio
// El tercer argumento de go: null = <base>_meta.json, 'keep' = no tocar, o {title, desc}.
// Estado en S (S.fin=1 al acabar, S.e si falla) y filas en tabla(). Ver DOBLAJE.md.
window.zz = ms => new Promise(r => setTimeout(r, ms));
window.vis = x => x && x.getClientRects().length;
// Al cambiar de vídeo sin recargar, los diálogos anteriores se quedan ocultos en la página: se mira solo lo visible.
window.q = s => [...document.querySelectorAll(s)].filter(vis).pop();
window.btn = t => [...document.querySelectorAll('ytcp-button')].filter(x => x.innerText.trim() == t && vis(x)).pop();
window.on = t => { const b = btn(t); return b && !b.hasAttribute('disabled') && b; };
window.has = async (f, n = 160) => { for (let i = 0; i < n; i++) { const v = f(); if (v) return v; await zz(500); } throw Error('espera agotada: ' + f); };
window.S = {}; window.log = []; window.NF = null;
if (!window.OC) {
  window.OC = HTMLInputElement.prototype.click;
  HTMLInputElement.prototype.click = function () {
    if (this.type != 'file') return OC.call(this);
    log.push((NF && NF.name) || 'nada');
    if (NF) { const d = new DataTransfer(); d.items.add(NF); NF = null; this.files = d.files; this.dispatchEvent(new Event('change', { bubbles: true })); }
  };
}
window.B = 'https://raw.githubusercontent.com/Berniii003/simulacro-ciencia/';
window.IDI = { la: 'Español (Latinoamérica)', en: 'Inglés' };
window.filas = () => [...document.querySelectorAll('ytgn-video-translation-row')];
window.fila = l => filas().find(x => x.innerText.trim().startsWith(IDI[l]));
window.tabla = () => filas().map(x => x.innerText.replace(/\s+/g, ' '));
window.item = t => [...document.querySelectorAll('tp-yt-paper-item')].find(x => vis(x) && x.innerText.trim() == t);
window.baja = async (base, l, e, sha) => {
  const r = await fetch(B + sha + '/produccion/doblajes/' + base + '_' + l + e);
  if (!r.ok) throw Error(base + l + e + ' ' + r.status);
  return new File([await r.blob()], base + '_' + l + e, { type: e == '.m4a' ? 'audio/mp4' : '' });
};
// Los Shorts no traen descripción latina: se usa la original, guardada antes desde /video/<ID>/edit
// en sessionStorage['meta_<ID>'] = {"title","desc"}.
window.textos = async (l, base, m, sha, vacia) => {
  if (m == 'keep') return m;
  if (!m) m = (await fetch(B + sha + '/produccion/doblajes/' + base + '_meta.json').then(r => r.json()))[l];
  if (l == 'la' && !m.desc && !vacia) {
    const o = sessionStorage['meta_' + location.pathname.split('/')[2]];
    if (!o) throw Error('sin descripción original');
    m = { title: m.title, desc: JSON.parse(o).desc };
  }
  return m;
};
window.escribe = m => {
  const [a, b] = [...document.querySelectorAll('#textbox')].filter(vis).slice(-2);
  // YouTube rechaza < y > en la descripción sin avisar.
  for (const [e, t] of [[a, m.title], [b, m.desc.replace(/>/g, '→').replace(/</g, '←')]]) {
    e.focus(); e.innerText = t;
    e.dispatchEvent(new InputEvent('input', { bubbles: true, composed: true }));
    e.dispatchEvent(new Event('change', { bubbles: true })); e.blur();
  }
};
window.anade = async l => {
  btn('Añadir idioma').click();
  (await has(() => [...document.querySelectorAll('yt-formatted-string.item-text')].find(x => vis(x) && x.textContent.trim() == IDI[l]))).closest('tp-yt-paper-item').click();
};
window.subir = async f => {
  let n = 0;
  await has(() => {
    const g = btn('Guardar cambios'); if (g) { g.click(); return 0; }
    const c = q('#choose-upload-file'); if (c) { c.click(); return 1; }
    const i = item('Subir archivo'); if (i) { i.click(); return 1; }
    // YouTube a veces abre el editor con una traducción automática: el archivo se sube desde el menú de tres puntos.
    if ((btn('Editar tiempos') || btn('Editar como texto')) && ++n % 4 == 0) { const m = [...document.querySelectorAll('#more-actions-menu')].filter(vis).pop(); if (m) m.click(); }
    return 0;
  });
  await zz(1000); NF = f; (await has(() => btn('Continuar'))).click(); await zz(4000);
  (await has(() => on('Publicar'))).click(); await cierra();
};
// Si se publica antes de que carguen, avisa de «subtítulos vacíos»: se cancela y se repite.
window.cierra = () => has(() => {
  const c = btn('Cancelar');
  if (c && /vacíos/.test(document.body.innerText)) { S.vacios = (S.vacios || 0) + 1; c.click(); setTimeout(() => { const p = on('Publicar'); if (p) p.click(); }, 2500); return 0; }
  return !btn('Publicar');
}, 300);
window.lang = async (l, base, m, sha) => {
  S[l] = 'descarga'; const au = await baja(base, l, '.m4a', sha), su = await baja(base, l, '.srt', sha); m = await textos(l, base, m, sha);
  S[l] = 'abrir'; await has(() => btn('Añadir idioma'));
  if (!q('#textbox')) { const f = fila(l); if (f) f.querySelector('button').click(); else await anade(l); }
  await has(() => q('#textbox')); await zz(2000);
  S[l] = 'texto'; if (m != 'keep') escribe(m); await zz(800);
  S[l] = 'audio'; NF = au; q('#language-details-text-button-audio').click();
  (await has(() => btn('Seleccionar archivo'))).click(); (await has(() => on('Publicar'), 300)).click();
  S[l] = 'subiendo'; await has(() => !btn('Seleccionar archivo'), 900); await zz(1500);
  S[l] = 'subs'; q('#language-details-text-button-subtitles').click(); await subir(su);
  await zz(3000); S[l] = 'hecho';
};
window.todo = async (ls, base, m, sha) => { for (const l of ls) await lang(l, base, m, sha); S.fin = 1; };
// Sin idioma del vídeo no deja añadir ninguno. No toca el valor por defecto del canal.
window.espanol = async () => {
  const cf = () => [...document.querySelectorAll('#confirm-button')].find(vis), ES = /Español \(España\)/;
  await has(() => btn('Añadir idioma') || cf()); if (!cf()) return;
  S.idioma = 'poniendo'; const tr = [...document.querySelectorAll('main ytcp-dropdown-trigger')].filter(vis).pop();
  if (!ES.test(tr.innerText)) { tr.click(); (await has(() => item('Español (España)'))).click(); await zz(1500); }
  const c = [...document.querySelectorAll('main ytcp-checkbox-lit')].filter(vis).pop();
  if (c.hasAttribute('checked')) (c.querySelector('#checkbox') || c).click(); await zz(700);
  if (c.hasAttribute('checked')) throw Error('casilla del canal marcada');
  if (!ES.test(tr.innerText)) throw Error('idioma sin elegir');
  cf().click(); await has(() => btn('Añadir idioma')); await zz(1500); S.idioma = 'ok';
};
// Cambia de vídeo sin recargar, así no hay que volver a pegar el archivo (sirve entre canales).
window.ir = async id => { history.pushState({}, '', '/video/' + id + '/translations'); window.dispatchEvent(new PopStateEvent('popstate', { state: {} })); await zz(6000); };
// Miniatura por idioma (solo largos). Si ya hay una, no la toca: cambiarla exige el visto bueno del dueño.
window.mini = async (l, n, sha) => {
  await has(() => fila(l)); if (fila(l).querySelector('.tablecell-thumbnail img')) { S[n] = 'ya hay una'; return; }
  const r = await fetch(B + sha + '/videos/' + n + '.jpg'); if (!r.ok) throw Error(n + ' ' + r.status);
  const f = new File([await r.blob()], n + '.jpg', { type: 'image/jpeg' }), bt = t => [...document.querySelectorAll('button')].filter(x => vis(x) && x.innerText.trim() == t).pop();
  fila(l).querySelector('button').click(); await has(() => q('#textbox')); await zz(2000);
  NF = f; q('#language-details-text-button-localized-thumbnail').querySelector('button').click();
  await has(() => bt('Eliminar')); await zz(1500); (await has(() => on('Actualizar'))).click(); await has(() => !q('#textbox')); await zz(2500); S[n] = 'hecho';
};
// varios([[id, base], …], sha): audio, subtítulos y texto en latino e inglés de muchos vídeos seguidos. Salta lo que ya tenga audio.
window.hechos = [];
window.varios = (lista, sha, ls = ['la', 'en']) => lanza((async () => {
  for (const [id, base] of lista) {
    S = { base }; if (!location.pathname.includes(id)) await ir(id);
    await has(() => location.pathname.includes(id)); await zz(2500); await espanol();
    for (const l of ls) { const f = fila(l); if (f && !/^–$/.test(f.querySelectorAll('td')[1]?.innerText.trim() || '–')) { S[l] = 'ya tenía audio'; continue; } await lang(l, base, null, sha); }
    hechos.push([base, ...tabla()]);
  }
  S.fin = 1;
})());
window.lanza = p => { p.catch(e => S.e = String(e)); return 'en marcha'; };
window.go = (...a) => lanza(espanol().then(() => todo(...a)));
window.resto = (l, base, sha) => lanza((async () => {
  S[l] = 'resto'; const f = await baja(base, l, '.srt', sha); (await has(() => fila(l))).querySelector('button').click();
  await has(() => q('#textbox')); await zz(2500);
  q('#language-details-text-button-subtitles').click(); await subir(f); await zz(3000); S[l] = 'hecho'; S.fin = 1;
})());
// Pantalla antigua («Subtítulos del vídeo»): los botones de cada celda solo existen con el ratón encima.
window.celda = async (l, tipo) => {
  const h = fila(l).querySelector('ytgn-video-translation-cell-' + tipo + ' ytgn-video-translation-hover-cell');
  for (const e of [h, h.querySelector('#cell-container')]) for (const t of ['mouseenter', 'mouseover']) e.dispatchEvent(new MouseEvent(t, { bubbles: true, composed: true }));
  (await has(() => h.querySelector('ytcp-icon-button'))).click();
};
window.pon = (e, t) => { e.focus(); e.value = t; e.dispatchEvent(new InputEvent('input', { bubbles: true, composed: true })); e.dispatchEvent(new Event('change', { bubbles: true })); e.blur(); };
// tit = {la:'…', en:'…'} opcional, si el título del vídeo ha cambiado respecto al _meta.json.
window.solotexto = (ls, base, sha, tit = {}) => lanza((async () => {
  await espanol();
  for (const l of ls) {
    S[l] = 'descarga'; const su = await baja(base, l, '.srt', sha), m = await textos(l, base, null, sha, true);
    if (!fila(l)) { S[l] = 'idioma'; await anade(l); await has(() => fila(l)); await zz(1000); }
    const celdas = () => fila(l).querySelectorAll('td'), hecho = i => /Publicados/.test(celdas()[i].innerText) || celdas()[i].querySelectorAll('ytcp-icon-button').length > 1;
    if (!hecho(2)) {
      S[l] = 'texto'; await celda(l, 'metadata');
      const ta = await has(() => { const x = [...document.querySelectorAll('textarea')].filter(vis); return x.length >= 4 && x; });
      await zz(800); pon(ta[1], tit[l] || m.title); pon(ta[3], (m.desc || ta[2].value).replace(/>/g, '→').replace(/</g, '←')); await zz(1200);
      (await has(() => on('Publicar'))).click(); await has(() => !btn('Publicar')); await has(() => hecho(2)); await zz(1500);
    }
    if (!hecho(1)) { S[l] = 'subs'; await celda(l, 'captions'); await subir(su); await zz(3000); }
    S[l] = 'hecho';
  }
  S.fin = 1;
})());

// Sustituye los subtítulos ya publicados de un idioma por <base>_<l>.srt, editándolos (no borra la pista).
window.cambiasubs = (l, base, sha) => lanza((async () => {
  const f = await baja(base, l, '.srt', sha); (await has(() => fila(l))).querySelector('button').click();
  await has(() => q('#textbox')); await zz(2000); q('#language-details-more-options-button-subtitles').click();
  (await has(() => item('Editar'))).click(); await has(() => btn('Editar tiempos') || btn('Editar como texto')); await zz(3000);
  await subir(f); await zz(3000); S[l] = 'hecho'; S.fin = 1;
})());
// Sustituye la miniatura de un idioma. La vieja se borra de YouTube: solo con el visto bueno del dueño para ese vídeo.
window.cambiamini = async (l, n, sha) => {
  const r = await fetch(B + sha + '/videos/' + n + '.jpg'); if (!r.ok) throw Error(n + ' ' + r.status);
  const f = new File([await r.blob()], n + '.jpg', { type: 'image/jpeg' }), bt = t => [...document.querySelectorAll('button')].filter(x => vis(x) && x.innerText.trim() == t).pop();
  (await has(() => fila(l))).querySelector('button').click(); await has(() => q('#textbox')); await zz(2000);
  (await has(() => bt('Eliminar'), 20)).click(); await has(() => !bt('Eliminar'), 20); await zz(1000);
  NF = f; q('#language-details-text-button-localized-thumbnail').querySelector('button').click();
  await has(() => bt('Eliminar')); await zz(1500); (await has(() => on('Actualizar'))).click(); await has(() => !q('#textbox')); await zz(2500); S[n] = 'hecho';
};
