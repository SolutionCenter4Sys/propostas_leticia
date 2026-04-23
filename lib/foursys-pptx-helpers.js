/**
 * Shared helpers for Foursys native PPTX builders (templates + project decks).
 */
const lucide = require('lucide-static');
const fs = require('fs');
const path = require('path');

const COLORS = {
  NAVY: '222239',
  ORANGE: 'FF5315',
  WHITE: 'FFFFFF',
  OFFWHITE: 'FAFAF7',
  CREAM: 'FFE2A9',
  MENTA: '89BAB1',
  GRAY_BODY: '666666',
};

const FONT = { family: 'Nunito', fallback: 'Helvetica' };
const SLIDE_W = 13.333;
const SLIDE_H = 7.5;

function ensureIconsDir() {
  const ICONS_DIR = path.resolve('assets/icons-pptx');
  if (!fs.existsSync(ICONS_DIR)) fs.mkdirSync(ICONS_DIR, { recursive: true });
  return ICONS_DIR;
}

function toPascalCase(kebab) {
  return kebab
    .split('-')
    .map((p) => p[0].toUpperCase() + p.slice(1))
    .join('');
}

function getIconPath(iconKebabName, strokeHex = 'FFFFFF') {
  const ICONS_DIR = ensureIconsDir();
  const pascal = toPascalCase(iconKebabName);
  const raw = lucide[pascal];
  if (!raw) throw new Error(`Lucide icon not found: ${iconKebabName} (${pascal})`);
  let svg = raw.replace(/stroke="currentColor"/g, `stroke="#${strokeHex}"`);
  svg = svg.replace(/stroke-width="2"/g, 'stroke-width="2.2"');
  const file = path.join(ICONS_DIR, `${pascal}-${strokeHex}.svg`);
  fs.writeFileSync(file, svg);
  return file;
}

function addDarkBg(slide, bgPath, navyScrimTransparency = 55) {
  slide.background = { path: bgPath };
  slide.addShape('rect', {
    x: 0, y: 0, w: SLIDE_W, h: SLIDE_H,
    fill: { color: COLORS.NAVY, transparency: navyScrimTransparency },
    line: { type: 'none' },
  });
}

function addLightBg(slide, bgPath, whiteScrimTransparency = 45) {
  slide.background = { path: bgPath };
  slide.addShape('rect', {
    x: 0, y: 0, w: SLIDE_W, h: SLIDE_H,
    fill: { color: COLORS.WHITE, transparency: whiteScrimTransparency },
    line: { type: 'none' },
  });
}

function addSolidDarkBg(slide) {
  slide.background = { color: COLORS.NAVY };
}

function addSolidLightBg(slide) {
  slide.background = { color: COLORS.OFFWHITE };
}

function addLogo(slide, theme, logoDark, logoLight, opts = {}) {
  const logoPath = theme === 'dark' ? logoDark : logoLight;
  const aspect = theme === 'dark' ? 703 / 220 : 146 / 54;
  const w = opts.w || 1.4;
  const h = w / aspect;
  const x = opts.x != null ? opts.x : SLIDE_W - w - 0.45;
  const y = opts.y != null ? opts.y : 0.38;
  slide.addImage({ path: logoPath, x, y, w, h });
}

function addWatermark(slide, theme) {
  const color = theme === 'dark' ? 'AAAAAA' : 'BBBBBB';
  slide.addText('powered by solution center', {
    x: SLIDE_W - 2.2, y: SLIDE_H - 0.35, w: 2.0, h: 0.25,
    fontFace: FONT.family, fontSize: 8, color,
    italic: true, align: 'right', valign: 'middle',
  });
}

function addLabel(slide, text, { x, y, w, color = COLORS.ORANGE }) {
  slide.addText(text, {
    x, y, w, h: 0.3,
    fontFace: FONT.family, fontSize: 11, bold: true, color,
    charSpacing: 4,
  });
}

function addTitle(slide, text, { x, y, w, h = 1.3, color, size = 32 }) {
  slide.addText(text, {
    x, y, w, h,
    fontFace: FONT.family, fontSize: size, bold: true,
    color: color || COLORS.NAVY,
  });
}

function addTitleMixed(slide, parts, { x, y, w, h = 1.3, size = 32 }) {
  const runs = parts.map((p) => ({
    text: p.text,
    options: {
      fontFace: FONT.family,
      fontSize: size,
      bold: p.bold !== false,
      color: p.color || COLORS.WHITE,
    },
  }));
  slide.addText(runs, { x, y, w, h });
}

function addSubtitle(slide, text, { x, y, w, color }) {
  slide.addText(text, {
    x, y, w, h: 0.45,
    fontFace: FONT.family, fontSize: 14,
    color: color || COLORS.GRAY_BODY,
  });
}

function addGlassCard(slide, { x, y, w, h, theme, accent = 'left', accentColor = COLORS.ORANGE, accentW = 0.06 }) {
  const isDark = theme === 'dark';
  slide.addShape('roundRect', {
    x, y, w, h,
    rectRadius: 0.18,
    fill: { color: COLORS.WHITE, transparency: isDark ? 90 : 30 },
    line: { color: COLORS.WHITE, transparency: isDark ? 80 : 18, width: 0.75 },
    shadow: {
      type: 'outer',
      color: isDark ? '000000' : '1A1A3A',
      opacity: isDark ? 0.45 : 0.12,
      blur: 18,
      offset: 5,
      angle: 90,
    },
  });
  if (accent === 'left') {
    slide.addShape('rect', {
      x: x + 0.02, y: y + 0.15, w: accentW, h: h - 0.3,
      fill: { color: accentColor },
      line: { type: 'none' },
    });
  } else if (accent === 'top') {
    slide.addShape('rect', {
      x: x + 0.25, y: y + 0.02, w: w - 0.5, h: accentW,
      fill: { color: accentColor },
      line: { type: 'none' },
    });
  }
}

function addOrangeCircleIcon(slide, { x, y, d = 0.7, iconName }) {
  slide.addShape('ellipse', {
    x, y, w: d, h: d,
    fill: { color: COLORS.ORANGE },
    line: { type: 'none' },
    shadow: { type: 'outer', color: 'FF5315', opacity: 0.25, blur: 10, offset: 0, angle: 90 },
  });
  const iconSize = d * 0.52;
  const ix = x + (d - iconSize) / 2;
  const iy = y + (d - iconSize) / 2;
  slide.addImage({ path: getIconPath(iconName, 'FFFFFF'), x: ix, y: iy, w: iconSize, h: iconSize });
}

function addChip(slide, { x, y, w, h = 0.4, text, style = 'navy', align = 'center' }) {
  const isNavy = style === 'navy';
  slide.addShape('roundRect', {
    x, y, w, h,
    rectRadius: 0.18,
    fill: { color: isNavy ? COLORS.NAVY : COLORS.WHITE, transparency: isNavy ? 0 : 20 },
    line: { color: isNavy ? COLORS.NAVY : COLORS.ORANGE, width: 0.75 },
  });
  slide.addText(text, {
    x, y, w, h,
    fontFace: FONT.family, fontSize: 10, bold: true,
    color: isNavy ? COLORS.WHITE : COLORS.NAVY,
    align, valign: 'middle',
  });
}

function addRhombusCluster(slide, { x, y, size = 1.2 }) {
  const s = size;
  slide.addShape('diamond', {
    x, y, w: s, h: s,
    fill: { color: COLORS.ORANGE, transparency: 40 },
    line: { type: 'none' },
  });
  slide.addShape('diamond', {
    x: x + s * 0.35, y: y + s * 0.15, w: s * 0.85, h: s * 0.85,
    fill: { color: COLORS.ORANGE, transparency: 20 },
    line: { type: 'none' },
  });
  slide.addShape('diamond', {
    x: x + s * 0.1, y: y + s * 0.35, w: s * 0.7, h: s * 0.7,
    fill: { color: COLORS.ORANGE },
    line: { type: 'none' },
  });
}

function addArrow(slide, { x, y, w = 0.3, h = 0.2, color = COLORS.ORANGE, transparency = 50 }) {
  slide.addShape('rightArrow', {
    x, y, w, h,
    fill: { color, transparency },
    line: { type: 'none' },
  });
}

/**
 * Add PNG if file exists; else dashed placeholder + hint text.
 */
function addIllustrationOptional(slide, imagePath, { x, y, w, h }, theme) {
  if (!imagePath || typeof imagePath !== 'string') {
    const isDark = theme === 'dark';
    slide.addShape('roundRect', {
      x, y, w, h,
      rectRadius: 0.15,
      fill: { color: isDark ? 'FFFFFF' : 'E8E8EF', transparency: isDark ? 92 : 25 },
      line: { color: COLORS.ORANGE, width: 1.25, dashType: 'dash' },
    });
    slide.addText('Ilustração opcional\n(PNG com alpha real — sem xadrez)', {
      x: x + 0.15, y: y + h * 0.25, w: w - 0.3, h: h * 0.5,
      fontFace: FONT.family, fontSize: 9, color: isDark ? 'CCCCCC' : COLORS.NAVY,
      align: 'center', valign: 'middle',
    });
    return false;
  }
  const p = path.resolve(imagePath);
  if (fs.existsSync(p)) {
    slide.addImage({ path: p, x, y, w, h });
    return true;
  }
  const isDark = theme === 'dark';
  slide.addShape('roundRect', {
    x, y, w, h,
    rectRadius: 0.15,
    fill: { color: isDark ? 'FFFFFF' : 'E8E8EF', transparency: isDark ? 92 : 25 },
    line: { color: COLORS.ORANGE, width: 1.25, dashType: 'dash' },
  });
  const hint = 'Substituir ilustração\n(PNG transparente recomendado)';
  slide.addText(hint, {
    x: x + 0.15, y: y + h * 0.25, w: w - 0.3, h: h * 0.5,
    fontFace: FONT.family, fontSize: 10, color: isDark ? 'CCCCCC' : COLORS.NAVY,
    align: 'center', valign: 'middle',
  });
  return false;
}

module.exports = {
  COLORS,
  FONT,
  SLIDE_W,
  SLIDE_H,
  ensureIconsDir,
  toPascalCase,
  getIconPath,
  addDarkBg,
  addLightBg,
  addSolidDarkBg,
  addSolidLightBg,
  addLogo,
  addWatermark,
  addLabel,
  addTitle,
  addTitleMixed,
  addSubtitle,
  addGlassCard,
  addOrangeCircleIcon,
  addChip,
  addRhombusCluster,
  addArrow,
  addIllustrationOptional,
};
