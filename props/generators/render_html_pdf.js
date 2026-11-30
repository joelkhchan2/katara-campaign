// Usage: node render_html_pdf.js input.html output.pdf
// Renders a print-ready HTML handout to a US Letter PDF with the pre-installed Chromium.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [inp, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(inp));
  await p.pdf({ path: out, format: 'Letter', printBackground: false, preferCSSPageSize: true });
  await b.close();
})();
