// node errores.js <base> <lec...> → recorre todas las páginas y cuenta errores de JavaScript (página y marcos)
const { chromium } = require('playwright');
(async () => {
  const [base, ...lecs] = process.argv.slice(2); const b = await chromium.launch();
  for (const lec of lecs) {
    const p = await b.newPage({ viewport: { width: 1200, height: 675 } }); const err = [];
    p.on('pageerror', (e) => err.push(String(e).slice(0, 120)));
    p.on('console', (m) => { if (m.type() === 'error' && !/favicon|net::ERR_FILE|Failed to load resource/.test(m.text())) err.push('console ' + m.text().slice(0, 120)); });
    await p.goto(`${base}/${lec}/index.html`); await p.waitForTimeout(700);
    const n = await p.evaluate(() => document.querySelectorAll('.pg').length);
    for (let k = 1; k < n; k++) { await p.evaluate((k) => { const d = document.createElement('div'); d.dataset.ir = k; document.body.appendChild(d); d.click(); d.remove(); }, k); await p.waitForTimeout(650); }
    console.log(lec, n, 'páginas', err.length ? 'ERRORES ' + JSON.stringify([...new Set(err)]) : 'sin errores'); await p.close();
  }
  await b.close();
})();
