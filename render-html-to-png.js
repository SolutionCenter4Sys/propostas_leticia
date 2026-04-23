// Renders an HTML slide to PNG using system Chrome via puppeteer-core
// Usage: node render-html-to-png.js <html_file> <out_png> [width] [height]

const puppeteer = require('puppeteer-core');
const path = require('path');

async function main() {
  const [, , htmlArg, outArg, wArg, hArg] = process.argv;
  if (!htmlArg || !outArg) {
    console.error('Usage: node render-html-to-png.js <html> <out.png> [width=1920] [height=1080]');
    process.exit(1);
  }
  const width = parseInt(wArg || '1920', 10);
  const height = parseInt(hArg || '1080', 10);

  const htmlAbs = path.resolve(htmlArg);
  const outAbs = path.resolve(outArg);
  const fileUrl = 'file:///' + htmlAbs.replace(/\\/g, '/').replace(/^\/+/, '');

  const browser = await puppeteer.launch({
    executablePath: 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-dev-shm-usage', '--hide-scrollbars'],
    defaultViewport: { width, height, deviceScaleFactor: 2 },
  });

  try {
    const page = await browser.newPage();
    await page.goto(fileUrl, { waitUntil: 'networkidle0', timeout: 60000 });
    await page.evaluate(() => document.fonts.ready);
    await new Promise((r) => setTimeout(r, 1200));

    const slide = await page.$('.slide');
    if (slide) {
      await slide.screenshot({ path: outAbs, omitBackground: false });
    } else {
      await page.screenshot({ path: outAbs, fullPage: false });
    }
    console.log(`OK  ${width}x${height}@2x  ->  ${outAbs}`);
  } finally {
    await browser.close();
  }
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
