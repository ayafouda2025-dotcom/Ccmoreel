// Prints the A1 sheets to one vector PDF and PNG previews.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [html, out, prefix] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + html);
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(out, `${prefix}_drawings_A1.pdf`), width: '841mm', height: '594mm', printBackground: true });
  // previews: 1 sheet = 841mm -> 3179 css px at 96dpi
  await p.setViewportSize({ width: 3179, height: 2245 });
  const pages = await p.$$('.pg');
  for (let i = 0; i < pages.length; i++) {
    await pages[i].screenshot({ path: path.join(out, `${prefix}_preview_sheet0${i + 1}.png`) });
  }
  await b.close();
})();
