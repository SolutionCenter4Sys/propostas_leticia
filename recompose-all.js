const { execSync } = require('child_process');
const path = require('path');

const assetsRoot = 'C:\\Users\\LetíciaGonçalvesdeOl\\.cursor\\projects\\c-Users-Let-ciaGon-alvesdeOl-OneDrive-Foursys-rea-de-Trabalho-propostas-leticia\\assets';
const logoDark = 'Propostas Leticia/BMADS/pre sales/tema escuro.png';
const logoLight = 'Propostas Leticia/BMADS/pre sales/tema claro.png';
const outDir = 'Propostas Leticia/PROJETOS/unidade 6 EUA/slides';

const slides = [
  { base: 'slide-01-capa-base.png', out: 'slide-01-capa.png', theme: 'dark' },
  { base: 'slide-02-linha-pensamento-base.png', out: 'slide-02-linha-pensamento.png', theme: 'light' },
  { base: 'slide-03-visao-geral-base.png', out: 'slide-03-visao-geral.png', theme: 'dark' },
  { base: 'slide-04-bloco1-base.png', out: 'slide-04-bloco1.png', theme: 'light' },
  { base: 'slide-05-bloco2-base.png', out: 'slide-05-bloco2.png', theme: 'light' },
  { base: 'slide-07-receita-federal-base.png', out: 'slide-07-receita-federal.png', theme: 'light' },
  { base: 'slide-09-pep-sancoes-base.png', out: 'slide-09-pep-sancoes.png', theme: 'light' },
  { base: 'slide-10-ocr-base.png', out: 'slide-10-ocr.png', theme: 'light' },
  { base: 'slide-11-comprovante-base.png', out: 'slide-11-comprovante.png', theme: 'light' },
];

for (const s of slides) {
  const basePath = path.join(assetsRoot, s.base);
  const outPath = path.join(outDir, s.out);
  const logo = s.theme === 'dark' ? logoDark : logoLight;
  const cmd = `node compose-slide.js "${basePath}" "${logo}" "${outPath}" ${s.theme}`;
  try {
    const out = execSync(cmd, { encoding: 'utf8' });
    console.log(s.out.padEnd(40), '->', out.trim().split('\n').pop());
  } catch (e) {
    console.error(s.out, 'FAILED:', e.message.split('\n')[0]);
  }
}
