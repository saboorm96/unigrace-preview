// usage: node render.js <html> <out.png> <width> <height> [scale]
const { chromium } = require('playwright');
(async () => {
  const [html, out, w, h, scale] = process.argv.slice(2);
  const browser = await chromium.launch();
  const full = (h === 'auto');
  const page = await browser.newPage({ viewport: { width: +w, height: full ? 1000 : +h }, deviceScaleFactor: +(scale || 1) });
  await page.goto('file://' + html, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(150);
  const overflow = await page.evaluate(() => {
    const bad = [];
    document.querySelectorAll('[data-check]').forEach(el => {
      const r = el.getBoundingClientRect();
      const lim = el.getAttribute('data-check').split(',').map(Number); // minX,minY,maxX,maxY
      if (r.left < lim[0] || r.top < lim[1] || r.right > lim[2] || r.bottom > lim[3] || el.scrollWidth > el.clientWidth + 1)
        bad.push(`${el.className}: ${Math.round(r.left)},${Math.round(r.top)},${Math.round(r.right)},${Math.round(r.bottom)} sw=${el.scrollWidth} cw=${el.clientWidth}`);
    });
    return bad;
  });
  await page.screenshot({ path: out, fullPage: full });
  await browser.close();
  console.log(out, overflow.length ? 'OVERFLOW: ' + overflow.join(' | ') : 'bounds ok');
})();
