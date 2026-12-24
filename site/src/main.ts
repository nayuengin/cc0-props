import './styles/main.css';
import catalogJson from './data/catalog.json';
import { DICT, type Lang } from './i18n';
import type { CatalogData, PropItem } from './types';
import { PropViewer3D, type ViewMode } from './viewer3d';

const catalog = catalogJson as unknown as CatalogData;
const BASE = import.meta.env.BASE_URL || './';

function resolveUrl(pathOrUrl: string): string {
  if (/^https?:\/\//i.test(pathOrUrl)) return pathOrUrl;
  return `${BASE}${pathOrUrl}`;
}

let currentLang: Lang = (localStorage.getItem('cc0-lang') === 'en' ? 'en' : 'ja') as Lang;
let selectedCategory = 'all';
let searchQuery = '';
let polyLimit = 'all';
let formatFilter = 'all';
let sortMode = 'curated';
let heroIndex = 0;

let heroViewer: PropViewer3D | null = null;
let heroStageActivated = false;
let dlgViewer: PropViewer3D | null = null;
let activeProp: PropItem | null = null;

function syncSpinButton(isSpinning: boolean): void {
  const btn = document.getElementById('heroSpinBtn');
  if (!btn) return;
  btn.textContent = isSpinning ? t('spinPause') : t('spinPlay');
}

function revealResults(force = false): void {
  const section = document.getElementById('catalog');
  if (!section) return;
  if (force || section.getBoundingClientRect().top < 0) {
    section.scrollIntoView({ behavior: 'instant', block: 'start' });
  }
}

function t(key: string): string {
  return DICT[currentLang][key] ?? DICT.ja[key] ?? key;
}

function fmtBytes(bytes?: number): string {
  if (!bytes || bytes <= 0) return '';
  if (bytes < 1024 * 1024) return `${Math.max(1, Math.round(bytes / 1024))} KB`;
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function fmtDims(dims: [number, number, number]): string {
  const [w, d, h] = dims;
  if (Math.max(w, d, h) < 0.6) {
    return `${Math.round(w * 100)}×${Math.round(d * 100)}×${Math.round(h * 100)} cm`;
  }
  return `${w.toFixed(2)}×${d.toFixed(2)}×${h.toFixed(2)} m`;
}

function propTitle(p: PropItem): string {
  return currentLang === 'ja' ? p.name_ja : p.name_en;
}

function propSubtitle(p: PropItem): string {
  return currentLang === 'ja' ? p.name_en : p.name_ja;
}

function propDesc(p: PropItem): string {
  return currentLang === 'ja' ? p.description_ja || p.description_en : p.description_en || p.description_ja;
}

function categoryName(catId: string): string {
  const found = catalog.categories.find((c) => c.id === catId);
  if (!found) return catId;
  return currentLang === 'ja' ? found.name_ja : found.name_en;
}

// ---------------- THEME TOGGLE (Modern Web Guidance compliant 2-state reverting to system) ----------------
function initThemeToggle(): void {
  const btn = document.getElementById('themeToggle');
  const meta = document.querySelector<HTMLMetaElement>('meta[name="color-scheme"]');
  if (!btn || !meta) return;

  btn.addEventListener('click', () => {
    const sysDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const stored = localStorage.getItem('cc0-color-scheme');
    const currentDark = stored ? stored === 'dark' : sysDark;
    const target = currentDark ? 'light' : 'dark';
    const matchesSys = (target === 'dark') === sysDark;
    try {
      if (matchesSys) {
        localStorage.removeItem('cc0-color-scheme');
        meta.content = 'light dark';
      } else {
        localStorage.setItem('cc0-color-scheme', target);
        meta.content = target;
      }
    } catch {
      meta.content = target;
    }
  });

  window.addEventListener('storage', (ev) => {
    if (ev.key === 'cc0-color-scheme') {
      meta.content = ev.newValue === 'light' || ev.newValue === 'dark' ? ev.newValue : 'light dark';
    }
  });
}

// ---------------- LANGUAGE TOGGLE ----------------
function applyI18n(): void {
  document.documentElement.lang = currentLang;
  const label = document.getElementById('langLabel');
  if (label) label.textContent = currentLang === 'ja' ? 'EN' : '日本語';

  document.querySelectorAll<HTMLElement>('[data-i18n]').forEach((el) => {
    const k = el.dataset.i18n;
    if (k && DICT[currentLang][k]) el.textContent = DICT[currentLang][k];
  });
  document.querySelectorAll<HTMLInputElement>('[data-i18n-placeholder]').forEach((el) => {
    const k = el.dataset.i18nPlaceholder;
    if (k && DICT[currentLang][k]) el.placeholder = DICT[currentLang][k];
  });

  renderStats();
  renderCategories();
  renderGrid();
  renderPacks();
  updateHeroDisplay(false);
  if (heroViewer) syncSpinButton(heroViewer.isAutoRotate());
  else syncSpinButton(!window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  if (activeProp) populateDialogMeta(activeProp);
}

function renderStats(): void {
  const nonEmptyCats = catalog.categories.filter((c) => c.count > 0).length;
  const qaPassed = catalog.props.filter(
    (p) =>
      p.review.severity_counts.S0 === 0 &&
      p.review.severity_counts.S1 === 0 &&
      p.review.severity_counts.S2 === 0
  ).length;
  const elProps = document.getElementById('statTotalProps');
  const elCats = document.getElementById('statTotalCats');
  const elQa = document.getElementById('statQaPass');
  const elArch = document.getElementById('heroArchiveCount');
  if (elProps) elProps.textContent = `${catalog.total_props}`;
  if (elCats) elCats.textContent = `${nonEmptyCats}`;
  if (elQa) elQa.textContent = currentLang === 'ja' ? `${qaPassed} / ${catalog.total_props} 合格` : `${qaPassed} / ${catalog.total_props} PASS`;
  if (elArch) elArch.textContent = `${catalog.total_props} VERIFIED MODELS · UNITY & VRCHAT`;
}

// ---------------- HERO 3D STAGE ----------------
function getHeroCandidates(): PropItem[] {
  const preferred = ['oak-cafe-chair', 'brass-bankers-lamp', 'stone-toro-lantern', 'retro-crt-monitor', 'vintage-globe-brass', 'iron-bound-treasure-chest', 'spellbook-lectern'];
  const picks = preferred
    .map((id) => catalog.props.find((p) => p.id === id))
    .filter((p): p is PropItem => Boolean(p));
  return picks.length > 0 ? picks : catalog.props.slice(0, 6);
}

async function updateHeroDisplay(reloadModel = true): Promise<void> {
  const candidates = getHeroCandidates();
  if (candidates.length === 0) return;
  const prop = candidates[heroIndex % candidates.length];

  const nameEl = document.getElementById('heroPropName');
  const specEl = document.getElementById('heroPropSpec');
  const fallbackImg = document.getElementById('heroFallbackImg') as HTMLImageElement | null;
  const maxDim = Math.max(...prop.dimensions_m);
  const cellCm = maxDim < 0.35 ? 5 : maxDim < 1.2 ? 10 : 50;
  if (nameEl) nameEl.textContent = propTitle(prop);
  if (specEl)
    specEl.textContent = `${prop.triangles.toLocaleString()} tris · ${fmtDims(prop.dimensions_m)} · ${t('gridCellPrefix')} ${cellCm} cm`;
  if (fallbackImg && reloadModel) {
    fallbackImg.classList.remove('is-hidden');
    fallbackImg.src = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
    fallbackImg.alt = propTitle(prop);
  }

  if (reloadModel) {
    if (!heroStageActivated) return;
    const canvas = document.getElementById('heroCanvas') as HTMLCanvasElement | null;
    if (!canvas) return;
    if (!heroViewer) {
      const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      heroViewer = new PropViewer3D(canvas, {
        autoRotate: !reduced,
        showGrid: true,
        embedded: true,
        onAutoRotateChange: (on) => syncSpinButton(on),
      });
      syncSpinButton(!reduced);
    }
    try {
      const ok = await heroViewer.loadGlb(`${BASE}assets/props/${prop.id}/${prop.id}.glb`);
      if (ok) fallbackImg?.classList.add('is-hidden');
    } catch {
      fallbackImg?.classList.remove('is-hidden');
    }
  }
}

function initHeroControls(): void {
  document.getElementById('heroNextBtn')?.addEventListener('click', () => {
    heroIndex++;
    heroStageActivated = true;
    void updateHeroDisplay(true);
  });
  document.getElementById('heroInspectBtn')?.addEventListener('click', () => {
    const candidates = getHeroCandidates();
    if (candidates.length > 0) openPropDialog(candidates[heroIndex % candidates.length]);
  });
  document.getElementById('heroSpinBtn')?.addEventListener('click', () => {
    if (!heroViewer) return;
    heroViewer.setAutoRotate(!heroViewer.isAutoRotate());
  });
  document.querySelectorAll<HTMLButtonElement>('[data-hero-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const mode = (btn.dataset.heroMode || 'pbr') as ViewMode;
      document.querySelectorAll('[data-hero-mode]').forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      heroViewer?.setMode(mode);
    });
  });

  // Lazy-activate Hero 3D GLB only when stage enters/nears viewport and no prop dialog is open
  const wrap = document.getElementById('heroStageWrap');
  const startHeroIfReady = () => {
    const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
    if (dlg?.open) return;
    if (!heroStageActivated) {
      heroStageActivated = true;
      void updateHeroDisplay(true);
    }
  };
  if (wrap && typeof IntersectionObserver !== 'undefined') {
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
          if (!dlg?.open) {
            io.disconnect();
            startHeroIfReady();
          }
        }
      },
      { rootMargin: '120px' }
    );
    io.observe(wrap);
  } else {
    startHeroIfReady();
  }
}

// ---------------- FILTERING & GRID ----------------
function getFilteredProps(): PropItem[] {
  const q = searchQuery.trim().toLowerCase();
  const maxTris = polyLimit === 'all' ? Infinity : Number(polyLimit);

  const list = catalog.props.filter((p) => {
    if (selectedCategory !== 'all' && p.category !== selectedCategory) return false;
    if (p.triangles > maxTris) return false;
    if (formatFilter === 'unitypackage' && !p.formats.includes('unitypackage')) return false;
    if (formatFilter === 'lod1' && !p.has_lod1) return false;
    if (formatFilter === 'fbx' && !p.formats.includes('fbx')) return false;
    if (formatFilter === 'glb' && !p.formats.includes('glb')) return false;
    if (formatFilter === 'emission' && !p.has_emission) return false;

    if (q) {
      const hay = [
        p.id,
        p.name_ja,
        p.name_en,
        p.category,
        categoryName(p.category),
        p.description_ja,
        p.description_en,
        ...p.tags,
      ]
        .join(' ')
        .toLowerCase();
      return q.split(/\s+/).every((tok) => hay.includes(tok));
    }
    return true;
  });

  const FEATURED = [
    'oak-cafe-chair',
    'brass-bankers-lamp',
    'stone-toro-lantern',
    'strawberry-shortcake-slice',
    'retro-crt-monitor',
    'vintage-globe-brass',
    'iron-bound-treasure-chest',
    'paper-chochin-lantern',
    'beach-parasol-striped',
    'spellbook-lectern',
    'espresso-machine-compact',
    'pour-over-kettle-copper',
  ];
  const featRank = (p: PropItem): number => {
    const idx = FEATURED.indexOf(p.id);
    return idx >= 0 ? idx : FEATURED.length;
  };
  if (sortMode === 'curated') list.sort((a, b) => featRank(a) - featRank(b));
  else if (sortMode === 'tris_asc') list.sort((a, b) => a.triangles - b.triangles);
  else if (sortMode === 'tris_desc') list.sort((a, b) => b.triangles - a.triangles);
  else if (sortMode === 'name_asc') list.sort((a, b) => propTitle(a).localeCompare(propTitle(b)));
  return list;
}

function renderCategories(): void {
  const strip = document.getElementById('categoryStrip');
  if (!strip) return;
  strip.innerHTML = '';

  const makePill = (id: string, label: string, count: number) => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.role = 'tab';
    btn.className = `cat-pill${selectedCategory === id ? ' is-active' : ''}`;
    btn.setAttribute('aria-selected', String(selectedCategory === id));
    btn.innerHTML = `<span>${label}</span><span class="pill-count">${count}</span>`;
    btn.addEventListener('click', () => {
      selectedCategory = id;
      renderCategories();
      renderGrid();
      revealResults();
      document.querySelector<HTMLButtonElement>('.cat-pill.is-active')?.focus({ preventScroll: true });
    });
    return btn;
  };

  strip.appendChild(makePill('all', t('allCategory'), catalog.total_props));
  for (const cat of catalog.categories) {
    if (cat.count === 0) continue;
    strip.appendChild(makePill(cat.id, currentLang === 'ja' ? cat.name_ja : cat.name_en, cat.count));
  }
}

function renderGrid(): void {
  const grid = document.getElementById('propGrid');
  const empty = document.getElementById('emptyState');
  const countEl = document.getElementById('resultsCount');
  const resetBtn = document.getElementById('resetFiltersBtn');
  if (!grid || !empty || !countEl || !resetBtn) return;

  const filtered = getFilteredProps();
  const hasFilter = selectedCategory !== 'all' || searchQuery.trim() !== '' || polyLimit !== 'all' || formatFilter !== 'all';
  resetBtn.hidden = !hasFilter;
  countEl.textContent =
    currentLang === 'ja'
      ? `表示中: ${filtered.length} / ${catalog.total_props} 点（全点 CC0 1.0・検査済み）`
      : `SHOWING ${filtered.length} OF ${catalog.total_props} VERIFIED CC0 PROPS`;

  grid.innerHTML = '';
  empty.hidden = filtered.length > 0;

  const frag = document.createDocumentFragment();
  for (const prop of filtered) {
    const card = document.createElement('article');
    card.className = 'prop-card';

    const heroSrc = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
    const altKey = prop.previews.includes('closeup') ? 'closeup' : prop.previews.includes('side') ? 'side' : '';
    const altSrc = altKey ? `${BASE}assets/props/${prop.id}/previews/${altKey}.webp` : '';
    const zipHref = resolveUrl(prop.bundle_zip_url || `downloads/props/${prop.id}.zip`);
    const zipSize = fmtBytes(prop.bundle_zip_bytes);

    card.innerHTML = `
      <div class="card-media" data-open="${prop.id}">
        <img src="${heroSrc}" alt="${propTitle(prop)}" loading="lazy" decoding="async" width="480" height="360" />
        ${altSrc ? `<img class="img-alt" src="${altSrc}" alt="" aria-hidden="true" loading="lazy" fetchpriority="low" decoding="async" width="480" height="360" />` : ''}
        <div class="card-badges">
          <span class="micro-tag">CC0</span>
          ${prop.unity_verified ? '<span class="micro-tag is-pass">UNITY OK</span>' : ''}
        </div>
        <div class="card-quick">
          <button type="button" class="quick-btn" data-open="${prop.id}">3D</button>
        </div>
      </div>
      <div class="card-info">
        <button type="button" class="card-title-btn" data-open="${prop.id}">${propTitle(prop)}</button>
        <div class="card-sub">${propSubtitle(prop)} · <span class="card-cat">${categoryName(prop.category)}</span></div>
        <div class="card-specs mono">
          <div class="card-metrics-pair">
            <span>${prop.triangles.toLocaleString()} tris</span>
            <span>${fmtDims(prop.dimensions_m)}</span>
          </div>
          <a class="quick-btn card-zip-btn" href="${zipHref}" download="${prop.id}.zip">ZIP${zipSize ? ` ${zipSize}` : ''}</a>
        </div>
      </div>
    `;

    card.querySelectorAll<HTMLElement>('[data-open]').forEach((el) => {
      el.addEventListener('click', (ev) => {
        if ((ev.target as HTMLElement).closest('a')) return;
        openPropDialog(prop);
      });
    });

    frag.appendChild(card);
  }
  grid.appendChild(frag);
}

function renderPacks(): void {
  const grid = document.getElementById('packsGrid');
  if (!grid) return;
  grid.innerHTML = '';

  for (const cat of catalog.categories) {
    if (cat.count === 0 || !cat.pack_zip_file) continue;
    const card = document.createElement('article');
    card.className = 'pack-card';
    const title = currentLang === 'ja' ? cat.name_ja : cat.name_en;
    const sub = currentLang === 'ja' ? cat.name_en : cat.name_ja;
    const thumbs = catalog.props
      .filter((p) => p.category === cat.id)
      .slice(0, 4)
      .map(
        (p) =>
          `<img src="${BASE}assets/props/${p.id}/previews/hero.webp" alt="" loading="lazy" decoding="async" width="120" height="90" />`
      )
      .join('');
    card.innerHTML = `
      <div class="pack-card-top">
        <div>
          <h3>${title}</h3>
          <div class="pack-meta">${sub}</div>
        </div>
        <span class="mono pack-meta">${cat.count} ${t('itemsUnit')}</span>
      </div>
      <div class="pack-thumbs">${thumbs}</div>
      <a class="pack-dl-btn" href="${resolveUrl(cat.pack_zip_file)}" download="cc0-props-${cat.id}.zip">
        <span>${t('packDownload')}</span>
        <span class="mono">${fmtBytes(cat.pack_zip_bytes)}</span>
      </a>
    `;
    grid.appendChild(card);
  }
}

// ---------------- PROP INSPECTOR DIALOG ----------------
function populateDialogMeta(prop: PropItem): void {
  const setTxt = (id: string, val: string) => {
    const el = document.getElementById(id);
    if (el) el.textContent = val;
  };
  setTxt('dlgCategory', `${categoryName(prop.category)} · ${propSubtitle(prop)}`);
  setTxt('dlgTitle', propTitle(prop));
  setTxt('dlgDesc', propDesc(prop));

  // Download buttons
  const dlWrap = document.getElementById('dlgDownloads');
  if (dlWrap) {
    const items: { label: string; href: string; dl: string; size: string; primary?: boolean }[] = [
      {
        label: t('downloadBundle'),
        href: resolveUrl(prop.bundle_zip_url || `downloads/props/${prop.id}.zip`),
        dl: `${prop.id}.zip`,
        size: fmtBytes(prop.bundle_zip_bytes),
        primary: true,
      },
    ];
    if (prop.files.unitypackage) {
      items.push({
        label: t('downloadUnity'),
        href: prop.files.unitypackage.url || `${BASE}assets/props/${prop.id}/${prop.files.unitypackage.file}`,
        dl: prop.files.unitypackage.file,
        size: fmtBytes(prop.files.unitypackage.bytes),
      });
    }
    if (prop.files.glb) {
      items.push({
        label: t('downloadGlb'),
        href: prop.files.glb.url || `${BASE}assets/props/${prop.id}/${prop.files.glb.file}`,
        dl: prop.files.glb.file,
        size: fmtBytes(prop.files.glb.bytes),
      });
    }
    if (prop.files.fbx) {
      items.push({
        label: t('downloadFbx'),
        href: prop.files.fbx.url || `${BASE}assets/props/${prop.id}/${prop.files.fbx.file}`,
        dl: prop.files.fbx.file,
        size: fmtBytes(prop.files.fbx.bytes),
      });
    }
    dlWrap.innerHTML = items
      .map(
        (it) => `
      <a class="dl-btn${it.primary ? ' is-primary' : ''}" href="${it.href}" download="${it.dl}">
        <span>${it.label}</span>
        <span class="dl-size">${it.size}</span>
      </a>`
      )
      .join('');
  }

  // Tech Specs
  const specsEl = document.getElementById('dlgSpecs');
  if (specsEl) {
    const [w, d, h] = prop.dimensions_m;
    const rows = [
      [t('specTris'), `${prop.triangles.toLocaleString()} tris`],
      [t('specLod'), `${prop.has_lod1 ? prop.lod1_triangles.toLocaleString() : '—'} / ${prop.collider_triangles} tris`],
      [t('specDims'), `${w.toFixed(3)} × ${d.toFixed(3)} × ${h.toFixed(3)}`],
      [t('specPivot'), 'Bottom (0,0,0) · +Z Fwd'],
      [t('specTex'), `${prop.texture_resolution}px PBR`],
      [t('specUnity'), prop.unity_verified ? 'VERIFIED PASS' : 'FBX Standard Ready'],
      [t('specPbr'), prop.pbr_maps.join(', ')],
      [t('specLic'), 'CC0 1.0 Public Domain'],
    ];
    specsEl.innerHTML = rows
      .map(([k, v]) => `<div class="spec-row"><dt>${k}</dt><dd>${v}</dd></div>`)
      .join('');
  }

  // QA Audit accordion
  setTxt('dlgQaSummary', t('qaSummaryPassed'));
  const qaBody = document.getElementById('dlgQaBody');
  if (qaBody) {
    qaBody.innerHTML = `
      <div><strong>${t('qaGateLabel')}:</strong> ${t('qaGatePass')} (R${prop.review.rounds})</div>
      <div><strong>${t('qaBlindLabel')}:</strong> ${prop.review.blind_identification || '—'}</div>
      <div><strong>${t('qaSummaryLabel')}:</strong> ${prop.review.summary}</div>
      <div><strong>${t('qaProvLabel')}:</strong> ${prop.provenance.origin} (${prop.provenance.verified_date})</div>
      <div>
        <a href="${BASE}reviews/${prop.id}/review.md" target="_blank" rel="noopener noreferrer">review.md</a> ·
        <a href="${BASE}reviews/${prop.id}/contact_sheet.webp" target="_blank" rel="noopener noreferrer">QA contact sheet</a>
      </div>
    `;
  }

  // Tags
  const tagsEl = document.getElementById('dlgTags');
  if (tagsEl) {
    tagsEl.innerHTML = '';
    for (const tag of prop.tags) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'tag-chip';
      b.textContent = `#${tag}`;
      b.addEventListener('click', () => {
        closeDialog();
        const inp = document.getElementById('searchInput') as HTMLInputElement | null;
        if (inp) inp.value = tag;
        searchQuery = tag;
        renderGrid();
        revealResults(true);
      });
      tagsEl.appendChild(b);
    }
  }

  // Studio renders gallery
  const mainImg = document.getElementById('dlgMainImg') as HTMLImageElement | null;
  const thumbs = document.getElementById('dlgThumbs');
  if (mainImg && thumbs) {
    const imgs: { label: string; src: string }[] = prop.previews.map((k) => ({
      label: k.toUpperCase(),
      src: `${BASE}assets/props/${prop.id}/previews/${k}.webp`,
    }));
    imgs.push({ label: 'QA SHEET', src: `${BASE}reviews/${prop.id}/contact_sheet.webp` });

    mainImg.src = imgs[0]?.src || '';
    mainImg.alt = propTitle(prop);
    thumbs.innerHTML = '';
    imgs.forEach((im, idx) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = `thumb-btn${idx === 0 ? ' is-active' : ''}`;
      b.title = im.label;
      b.innerHTML = `<img src="${im.src}" alt="${im.label}" loading="lazy" width="120" height="90" />`;
      b.addEventListener('click', () => {
        mainImg.src = im.src;
        thumbs.querySelectorAll('.thumb-btn').forEach((x) => x.classList.remove('is-active'));
        b.classList.add('is-active');
      });
      thumbs.appendChild(b);
    });
  }
}

async function openPropDialog(prop: PropItem): Promise<void> {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (!dlg) return;
  activeProp = prop;
  populateDialogMeta(prop);

  // Sync deep-link query param
  const url = new URL(window.location.href);
  url.searchParams.set('prop', prop.id);
  window.history.replaceState({}, '', url.toString());

  // Default to 3D Viewer tab
  switchDialogTab('3d');
  if (!dlg.open) dlg.showModal();

  const status = document.getElementById('dlgViewerStatus');
  const glbBytes = prop.files.glb?.bytes ?? 0;
  if (status) status.textContent = `${t('loading3d')}${glbBytes ? `（${fmtBytes(glbBytes)}）` : '...'}`;

  const dlgStill = document.getElementById('dlgStill') as HTMLImageElement | null;
  if (dlgStill) {
    dlgStill.src = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
    dlgStill.alt = propTitle(prop);
    dlgStill.classList.remove('is-hidden');
  }

  const canvas = document.getElementById('dlgCanvas') as HTMLCanvasElement | null;
  if (!canvas) return;
  if (!dlgViewer) {
    dlgViewer = new PropViewer3D(canvas, { autoRotate: false, showGrid: true });
  }
  try {
    const ok = await dlgViewer.loadGlb(`${BASE}assets/props/${prop.id}/${prop.id}.glb`);
    if (ok) {
      dlgStill?.classList.add('is-hidden');
      dlgViewer.resize();
      if (status)
        status.textContent = `${prop.triangles.toLocaleString()} tris · ${fmtDims(prop.dimensions_m)} · ${t('gridCellPrefix')} ${dlgViewer.getGridCellCm()} cm`;
    }
  } catch {
    dlgStill?.classList.remove('is-hidden');
    if (status) status.textContent = t('preview3dUnavailable');
  }
}

function closeDialog(): void {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (dlg?.open) dlg.close();
}

function switchDialogTab(tab: '3d' | 'gallery'): void {
  const p3d = document.getElementById('dlg3dPane');
  const pGal = document.getElementById('dlgGalleryPane');
  const ctrls = document.getElementById('dlg3dControls');
  const b3d = document.getElementById('tab3dBtn');
  const bGal = document.getElementById('tabGalleryBtn');
  if (!p3d || !pGal || !ctrls || !b3d || !bGal) return;

  const is3d = tab === '3d';
  p3d.hidden = !is3d;
  pGal.hidden = is3d;
  ctrls.hidden = !is3d;
  b3d.classList.toggle('is-active', is3d);
  bGal.classList.toggle('is-active', !is3d);
  b3d.setAttribute('aria-selected', String(is3d));
  bGal.setAttribute('aria-selected', String(!is3d));
  if (is3d) dlgViewer?.resize();
}

function initDialog(): void {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (!dlg) return;

  // Modern Web Guidance Safari fallback for closedby="any"
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    dlg.addEventListener('click', (event) => {
      if (event.target !== dlg) return;
      const rect = dlg.getBoundingClientRect();
      const inside =
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width;
      if (!inside) dlg.close();
    });
  }

  dlg.addEventListener('close', () => {
    const url = new URL(window.location.href);
    url.searchParams.delete('prop');
    window.history.replaceState({}, '', url.toString());
    if (!heroStageActivated) {
      heroStageActivated = true;
      void updateHeroDisplay(true);
    }
  });

  document.getElementById('dlgCloseBtn')?.addEventListener('click', closeDialog);
  document.getElementById('tab3dBtn')?.addEventListener('click', () => switchDialogTab('3d'));
  document.getElementById('tabGalleryBtn')?.addEventListener('click', () => switchDialogTab('gallery'));

  document.querySelectorAll<HTMLButtonElement>('[data-dlg-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const mode = (btn.dataset.dlgMode || 'pbr') as ViewMode;
      document.querySelectorAll('[data-dlg-mode]').forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      dlgViewer?.setMode(mode);
    });
  });

  const gridBtn = document.getElementById('dlgGridBtn');
  let gridOn = true;
  gridBtn?.addEventListener('click', () => {
    gridOn = !gridOn;
    gridBtn.classList.toggle('is-active', gridOn);
    gridBtn.setAttribute('aria-pressed', String(gridOn));
    dlgViewer?.setGridVisible(gridOn);
  });

  document.getElementById('dlgResetCamBtn')?.addEventListener('click', () => dlgViewer?.resetCamera());

  document.getElementById('dlgShareBtn')?.addEventListener('click', async () => {
    const btn = document.getElementById('dlgShareBtn');
    try {
      await navigator.clipboard.writeText(window.location.href);
      if (btn) {
        btn.textContent = t('copied');
        setTimeout(() => {
          btn.textContent = t('copyLink');
        }, 1600);
      }
    } catch {}
  });
}

// ---------------- FILTERS & KEYBOARD SHORTCUTS ----------------
function resetFilters(): void {
  selectedCategory = 'all';
  searchQuery = '';
  polyLimit = 'all';
  formatFilter = 'all';
  sortMode = 'curated';
  (document.getElementById('searchInput') as HTMLInputElement).value = '';
  (document.getElementById('polyFilter') as HTMLSelectElement).value = 'all';
  (document.getElementById('formatFilter') as HTMLSelectElement).value = 'all';
  (document.getElementById('sortSelect') as HTMLSelectElement).value = 'curated';
  renderCategories();
  renderGrid();
  revealResults();
}

function initControls(): void {
  const searchInp = document.getElementById('searchInput') as HTMLInputElement | null;
  searchInp?.addEventListener('input', () => {
    searchQuery = searchInp.value;
    renderGrid();
    revealResults();
  });

  document.getElementById('polyFilter')?.addEventListener('change', (ev) => {
    polyLimit = (ev.target as HTMLSelectElement).value;
    renderGrid();
    revealResults();
  });
  document.getElementById('formatFilter')?.addEventListener('change', (ev) => {
    formatFilter = (ev.target as HTMLSelectElement).value;
    renderGrid();
    revealResults();
  });
  document.getElementById('sortSelect')?.addEventListener('change', (ev) => {
    sortMode = (ev.target as HTMLSelectElement).value;
    renderGrid();
    revealResults();
  });

  document.getElementById('resetFiltersBtn')?.addEventListener('click', resetFilters);
  document.getElementById('emptyResetBtn')?.addEventListener('click', resetFilters);

  const gBtn = document.getElementById('densityGallery');
  const cBtn = document.getElementById('densityCompact');
  const grid = document.getElementById('propGrid');
  gBtn?.addEventListener('click', () => {
    grid?.classList.remove('is-compact');
    gBtn.classList.add('is-active');
    cBtn?.classList.remove('is-active');
  });
  cBtn?.addEventListener('click', () => {
    grid?.classList.add('is-compact');
    cBtn.classList.add('is-active');
    gBtn?.classList.remove('is-active');
  });

  document.getElementById('langToggle')?.addEventListener('click', () => {
    currentLang = currentLang === 'ja' ? 'en' : 'ja';
    try {
      localStorage.setItem('cc0-lang', currentLang);
    } catch {}
    applyI18n();
  });

  // Keyboard "/" focuses search bar
  window.addEventListener('keydown', (ev) => {
    if (ev.key === '/' && document.activeElement?.tagName !== 'INPUT' && document.activeElement?.tagName !== 'TEXTAREA') {
      ev.preventDefault();
      searchInp?.focus();
    }
  });
}

// ---------------- BOOT ----------------
function boot(): void {
  initThemeToggle();
  initHeroControls();
  initControls();
  initDialog();
  applyI18n();
  void updateHeroDisplay(true);

  // Support deep link ?prop=<id>
  const deepId = new URLSearchParams(window.location.search).get('prop');
  if (deepId) {
    const found = catalog.props.find((p) => p.id === deepId);
    if (found) void openPropDialog(found);
  }
}

boot();
