// Headless verification of MUSE-09-Visual-Board.html (file://, offline).
// Usage: NODE_PATH=~/workspace/fanren-playtest-2026-11-14-merged/node_modules node verify-board.js
const { chromium } = require('playwright-core');
const path = require('path');

(async () => {
  const browser = await chromium.launch({
    executablePath: process.env.HOME + '/.cache/ms-playwright/chromium-1254/chrome-linux64/chrome',
    args: ['--disable-background-timer-throttling', '--disable-renderer-backgrounding',
           '--disable-backgrounding-occluded-windows', '--no-sandbox'],
  });
  const page = await browser.newPage({ viewport: { width: 1280, height: 1000 } });
  const errors = [], external = [];
  page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  page.on('pageerror', e => errors.push(String(e)));
  page.on('request', r => { if (!r.url().startsWith('file://') && !r.url().startsWith('data:')) external.push(r.url()); });
  const url = 'file://' + path.join(__dirname, 'MUSE-09-Visual-Board.html');
  await page.goto(url, { waitUntil: 'load' });
  await page.waitForTimeout(600);
  const modes = [['colour', '原色'], ['grayscale', '灰階'], ['silhouette', '純黑剪影'], ['px64', '64px 縮圖']];
  for (const [mode] of modes) {
    await page.click(`button[data-mode="${mode}"]`);
    await page.waitForTimeout(350);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.screenshot({ path: path.join(__dirname, 'evidence', `board-${mode}.png`) });
    if (mode === 'px64') {
      const h = await page.evaluate(() => {
        const img = document.querySelector('.px64actual');
        return { rendered: img.getBoundingClientRect().height, natural: img.naturalHeight,
                 zoomH: document.querySelector('.px64zoom').getBoundingClientRect().height };
      });
      console.log('64px mode measured:', JSON.stringify(h));
    }
  }
  const broken = await page.evaluate(() =>
    [...document.images].filter(i => i.complete && i.naturalWidth === 0).length);
  console.log('console errors:', errors.length, errors);
  console.log('external requests:', external.length, external);
  console.log('broken images:', broken, '/', await page.evaluate(() => document.images.length));
  await browser.close();
  process.exit(errors.length || external.length || broken ? 1 : 0);
})().catch(e => { console.error('VERIFY FAILED', e); process.exit(2); });
