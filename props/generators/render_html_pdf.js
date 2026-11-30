// Usage: node render_html_pdf.js input.html output.pdf [--bg]
// --bg embeds background colors and images (needed for filled dots and ruled-line fills).
// Renders a print-ready HTML handout to a US Letter PDF with the pre-installed Chromium.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const args = process.argv.slice(2);
  const bg = args.includes('--bg');
  const [inp, out] = args.filter(a => a !== '--bg');
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp));
  await p.pdf({ path: out, format: 'Letter', printBackground: bg, preferCSSPageSize: true });
  await b.close();
})();
