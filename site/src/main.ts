import './styles/main.css';
import catalogJson from './data/catalog.json';
import { DICT, type Lang } from './i18n';
import type { CatalogData, PropItem } from './types';
import { PropViewer3D, type ViewMode } from './viewer3d';

const catalog = catalogJson as unknown as CatalogData;
const categories = catalog.categories.filter((c) => c.count > 0);
const BASE = import.meta.env.BASE_URL || './';

const VIEW_LABEL_KEYS: Record<string, string> = {
  hero: 'viewHero',
  front: 'viewFront',
  back: 'viewBack',
  side: 'viewSide',
  top: 'viewTop',
  closeup: 'viewCloseup',
};

function resolveUrl(pathOrUrl: string): string {
  if (/^https?:\/\//i.test(pathOrUrl)) {
    return pathOrUrl;
  }
  return `${BASE}${pathOrUrl}`;
}

function propDedicatedPath(propId: string): string {
  return `${BASE}props/${propId}/`;
}

function categoryDedicatedPath(catId: string): string {
  return `${BASE}category/${catId}/`;
}

function isPlainPrimaryClick(ev: MouseEvent): boolean {
  return ev.button === 0 && !ev.ctrlKey && !ev.metaKey && !ev.shiftKey && !ev.altKey;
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

function syncDocumentTitle(): void {
  if (activeProp !== null) {
    document.title = `${propTitle(activeProp)} (${propSubtitle(activeProp)}) — CC0 PROPS`;
  } else {
    document.title = t('pageTitle');
  }
}

function syncSpinButton(isSpinning: boolean): void {
  const btn = document.getElementById('heroSpinBtn');
  if (btn === null) {
    return;
  }
  btn.textContent = isSpinning ? t('spinPause') : t('spinPlay');
}

function revealResults(force = false): void {
  const section = document.getElementById('catalog');
  if (section === null) {
    return;
  }
  if (force || section.getBoundingClientRect().top < 0) {
    section.scrollIntoView({ behavior: 'instant', block: 'start' });
  }
}

function t(key: string): string {
  return DICT[currentLang][key] ?? DICT.ja[key] ?? key;
}

function fmtBytes(bytes?: number): string {
  if (bytes === undefined || bytes <= 0) {
    return '';
  }
  if (bytes < 1024 * 1024) {
    return `${Math.max(1, Math.round(bytes / 1024))} KB`;
  }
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
  const found = categories.find((c) => c.id === catId);
  if (found === undefined) {
    return catId;
  }
  return currentLang === 'ja' ? found.name_ja : found.name_en;
}

function propImageAlt(p: PropItem, viewKey = 'hero'): string {
  const catLabel = categoryName(p.category);
  const viewLabel = t(VIEW_LABEL_KEYS[viewKey] ?? 'viewHero');
  if (currentLang === 'ja') {
    return `${p.name_ja}（${p.name_en}）— ${catLabel}のCC0 3Dモデル（${p.triangles.toLocaleString()} tris・${viewLabel}）`;
  }
  return `${p.name_en} (${p.name_ja}) — CC0 3D prop in ${catLabel} (${p.triangles.toLocaleString()} tris, ${viewLabel})`;
}

// ---------------- THEME TOGGLE (Modern Web Guidance compliant 2-state reverting to system) ----------------
function initThemeToggle(): void {
  const btn = document.getElementById('themeToggle');
  const meta = document.querySelector<HTMLMetaElement>('meta[name="color-scheme"]');
  if (btn === null || meta === null) {
    return;
  }

  btn.addEventListener('click', () => {
    const sysDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    const stored = localStorage.getItem('cc0-color-scheme');
    const currentDark = stored !== null ? stored === 'dark' : sysDark;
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
  if (label !== null) {
    label.textContent = currentLang === 'ja' ? 'EN' : '日本語';
  }

  document.querySelectorAll<HTMLElement>('[data-i18n]').forEach((el) => {
    const k = el.dataset.i18n;
    if (k !== undefined && DICT[currentLang][k] !== undefined) {
      el.textContent = DICT[currentLang][k]
        .replace('{{total_props}}', String(catalog.total_props))
        .replace('{{total_categories}}', String(categories.length));
    }
  });
  document.querySelectorAll<HTMLInputElement>('[data-i18n-placeholder]').forEach((el) => {
    const k = el.dataset.i18nPlaceholder;
    if (k !== undefined && DICT[currentLang][k] !== undefined) {
      el.placeholder = DICT[currentLang][k];
    }
  });

  renderStats();
  renderCategories();
  renderGrid();
  renderPacks();
  void updateHeroDisplay(false);
  if (heroViewer !== null) {
    syncSpinButton(heroViewer.isAutoRotate());
  } else {
    syncSpinButton(!window.matchMedia('(prefers-reduced-motion: reduce)').matches);
  }
  if (activeProp !== null) {
    populateDialogMeta(activeProp);
  }
  syncDocumentTitle();
}

function renderStats(): void {
  const elProps = document.getElementById('statTotalProps');
  const elCats = document.getElementById('statTotalCats');
  const elArch = document.getElementById('heroArchiveCount');
  if (elProps !== null) {
    elProps.textContent = `${catalog.total_props}`;
  }
  if (elCats !== null) {
    elCats.textContent = String(categories.length);
  }
  if (elArch !== null) {
    elArch.textContent = `${catalog.total_props} CC0 MODELS · UNITY & 3D GAMES`;
  }
}

// ---------------- HERO 3D STAGE ----------------
function getHeroCandidates(): PropItem[] {
  const preferred = [
    'oak-cafe-chair',
    'brass-bankers-lamp',
    'stone-toro-lantern',
    'retro-crt-monitor',
    'vintage-globe-brass',
    'iron-bound-treasure-chest',
    'spellbook-lectern',
  ];
  const picks = preferred
    .map((id) => catalog.props.find((p) => p.id === id))
    .filter((p): p is PropItem => p !== undefined);
  return picks.length > 0 ? picks : catalog.props.slice(0, 6);
}

async function updateHeroDisplay(reloadModel = true): Promise<void> {
  const candidates = getHeroCandidates();
  if (candidates.length === 0) {
    return;
  }
  const prop = candidates[heroIndex % candidates.length];

  const nameEl = document.getElementById('heroPropName');
  const specEl = document.getElementById('heroPropSpec');
  const fallbackImg = document.getElementById('heroFallbackImg') as HTMLImageElement | null;
  const maxDim = Math.max(...prop.dimensions_m);
  const cellCm = maxDim < 0.35 ? 5 : maxDim < 1.2 ? 10 : 50;
  if (nameEl !== null) {
    nameEl.textContent = propTitle(prop);
  }
  if (specEl !== null) {
    specEl.textContent = `${prop.triangles.toLocaleString()} tris · ${fmtDims(prop.dimensions_m)} · ${t('gridCellPrefix')} ${cellCm} cm`;
  }
  if (fallbackImg !== null) {
    fallbackImg.alt = propImageAlt(prop, 'hero');
    if (reloadModel) {
      fallbackImg.classList.remove('is-hidden');
      const targetSrc = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
      if (!fallbackImg.getAttribute('src')?.endsWith(`assets/props/${prop.id}/previews/hero.webp`)) {
        fallbackImg.src = targetSrc;
      }
    }
  }

  if (reloadModel) {
    if (!heroStageActivated) {
      return;
    }
    const canvas = document.getElementById('heroCanvas') as HTMLCanvasElement | null;
    if (canvas === null) {
      return;
    }
    if (heroViewer === null) {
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
      const ok = await heroViewer.loadGlb(prop.files.glb?.url ?? `${BASE}assets/props/${prop.id}/${prop.id}.glb`);
      if (ok) {
        fallbackImg?.classList.add('is-hidden');
      }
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
    if (candidates.length > 0) {
      void openPropDialog(candidates[heroIndex % candidates.length]);
    }
  });
  document.getElementById('heroSpinBtn')?.addEventListener('click', () => {
    if (heroViewer === null) {
      return;
    }
    heroViewer.setAutoRotate(!heroViewer.isAutoRotate());
  });
  document.querySelectorAll<HTMLButtonElement>('[data-hero-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const raw = btn.dataset.heroMode;
      const mode: ViewMode = raw === 'clay' || raw === 'wire' ? raw : 'pbr';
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
  const startHeroIfReady = (): void => {
    const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
    if (dlg?.open === true) {
      return;
    }
    if (!heroStageActivated) {
      heroStageActivated = true;
      void updateHeroDisplay(true);
    }
  };
  if (wrap !== null && typeof IntersectionObserver !== 'undefined') {
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
          if (dlg?.open !== true) {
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
    if (selectedCategory !== 'all' && p.category !== selectedCategory) {
      return false;
    }
    if (p.triangles > maxTris) {
      return false;
    }
    if (formatFilter === 'unitypackage' && !p.formats.includes('unitypackage')) {
      return false;
    }
    if (formatFilter === 'lod1' && !p.has_lod1) {
      return false;
    }
    if (formatFilter === 'fbx' && !p.formats.includes('fbx')) {
      return false;
    }
    if (formatFilter === 'glb' && !p.formats.includes('glb')) {
      return false;
    }
    if (formatFilter === 'emission' && !p.has_emission) {
      return false;
    }

    if (q.startsWith('#')) {
      return p.tags.some((tag) => tag.toLowerCase() === q.slice(1));
    }
    if (q !== '') {
      const category = categories.find((c) => c.id === p.category);
      const hay = [
        p.id,
        p.name_ja,
        p.name_en,
        p.category,
        category?.name_ja,
        category?.name_en,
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
  if (sortMode === 'curated') {
    list.sort((a, b) => featRank(a) - featRank(b));
  } else if (sortMode === 'tris_asc') {
    list.sort((a, b) => a.triangles - b.triangles);
  } else if (sortMode === 'tris_desc') {
    list.sort((a, b) => b.triangles - a.triangles);
  } else if (sortMode === 'name_asc') {
    list.sort((a, b) => propTitle(a).localeCompare(propTitle(b)));
  }
  return list;
}

function renderCategories(): void {
  const strip = document.getElementById('categoryStrip');
  if (strip === null) {
    return;
  }
  strip.innerHTML = '';

  const makePill = (id: string, label: string, count: number): HTMLButtonElement => {
    const btn = document.createElement('button');
    btn.type = 'button';
    const isActive = selectedCategory === id;
    btn.className = `cat-pill${isActive ? ' is-active' : ''}`;
    btn.setAttribute('aria-pressed', String(isActive));
    btn.innerHTML = `<span>${label}</span><span class="pill-count">${count}</span>`;
    btn.addEventListener('click', () => {
      selectedCategory = id;
      renderCategories();
      renderGrid();
      revealResults();
    });
    return btn;
  };

  strip.appendChild(makePill('all', t('allCategory'), catalog.total_props));
  for (const cat of categories) {
    strip.appendChild(makePill(cat.id, currentLang === 'ja' ? cat.name_ja : cat.name_en, cat.count));
  }
}

function renderGrid(): void {
  const grid = document.getElementById('propGrid');
  const empty = document.getElementById('emptyState');
  const countEl = document.getElementById('resultsCount');
  const resetBtn = document.getElementById('resetFiltersBtn');
  if (grid === null || empty === null || countEl === null || resetBtn === null) {
    return;
  }

  const filtered = getFilteredProps();
  const hasFilter = selectedCategory !== 'all' || searchQuery.trim() !== '' || polyLimit !== 'all' || formatFilter !== 'all';
  resetBtn.hidden = !hasFilter;
  countEl.textContent =
    currentLang === 'ja'
      ? `表示中: ${filtered.length} / ${catalog.total_props} 点（全点 CC0 1.0）`
      : `SHOWING ${filtered.length} OF ${catalog.total_props} CC0 PROPS`;

  grid.innerHTML = '';
  empty.hidden = filtered.length > 0;

  const frag = document.createDocumentFragment();
  for (const prop of filtered) {
    const card = document.createElement('article');
    card.className = 'prop-card';

    const heroSrc = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
    const altKey = prop.previews.includes('closeup') ? 'closeup' : prop.previews.includes('side') ? 'side' : '';
    const altSrc = altKey !== '' ? `${BASE}assets/props/${prop.id}/previews/${altKey}.webp` : '';
    const zipHref = resolveUrl(prop.bundle_zip_url ?? `downloads/props/${prop.id}.zip`);
    const zipSize = fmtBytes(prop.bundle_zip_bytes);
    const propHref = propDedicatedPath(prop.id);
    const catHref = categoryDedicatedPath(prop.category);
    const titleText = propTitle(prop);
    const quickAria = currentLang === 'ja' ? `3Dプレビュー: ${titleText}` : `3D preview: ${titleText}`;
    const zipLabel = `ZIP${zipSize !== '' ? ` ${zipSize}` : ''}`;
    const zipAria = currentLang === 'ja' ? `${zipLabel} ダウンロード: ${titleText}` : `${zipLabel} download: ${titleText}`;

    card.innerHTML = `
      <figure class="card-media" data-open="${prop.id}">
        <img src="${heroSrc}" alt="${propImageAlt(prop, 'hero')}" loading="lazy" decoding="async" width="480" height="360" />
        ${altSrc !== '' ? `<img class="img-alt" src="${altSrc}" alt="" aria-hidden="true" loading="lazy" decoding="async" width="480" height="360" />` : ''}
        <div class="card-badges">
          <span class="micro-tag">CC0</span>
          ${prop.formats.includes('unitypackage') ? '<span class="micro-tag">UNITY</span>' : ''}
        </div>
        <div class="card-quick">
          <button type="button" class="quick-btn" data-open="${prop.id}" aria-label="${quickAria}">3D</button>
        </div>
      </figure>
      <div class="card-info">
        <h3 class="card-heading">
          <a class="card-title-btn" href="${propHref}" data-open-link="${prop.id}">${titleText}</a>
        </h3>
        <div class="card-sub">${propSubtitle(prop)} · <a class="card-cat" href="${catHref}">${categoryName(prop.category)}</a></div>
        <div class="card-specs mono">
          <div class="card-metrics-pair">
            <span>${prop.triangles.toLocaleString()} tris</span>
            <span>${fmtDims(prop.dimensions_m)}</span>
          </div>
          <a class="quick-btn card-zip-btn" href="${zipHref}" download="${prop.id}.zip" aria-label="${zipAria}">${zipLabel}</a>
        </div>
      </div>
    `;

    card.querySelectorAll<HTMLElement>('[data-open]').forEach((el) => {
      el.addEventListener('click', (ev) => {
        if ((ev.target as HTMLElement).closest('a') !== null) {
          return;
        }
        void openPropDialog(prop);
      });
    });

    card.querySelectorAll<HTMLAnchorElement>('[data-open-link]').forEach((link) => {
      link.addEventListener('click', (ev) => {
        if (isPlainPrimaryClick(ev)) {
          ev.preventDefault();
          void openPropDialog(prop);
        }
      });
    });

    frag.appendChild(card);
  }
  grid.appendChild(frag);
}

function renderPacks(): void {
  const grid = document.getElementById('packsGrid');
  if (grid === null) {
    return;
  }
  grid.innerHTML = '';

  for (const cat of categories) {
    if (!cat.pack_zip_file) {
      continue;
    }
    const card = document.createElement('article');
    card.className = 'pack-card';
    const title = currentLang === 'ja' ? cat.name_ja : cat.name_en;
    const sub = currentLang === 'ja' ? cat.name_en : cat.name_ja;
    const packSize = fmtBytes(cat.pack_zip_bytes);
    const catHref = categoryDedicatedPath(cat.id);
    const dlAria = `${t('packDownload')} (${packSize}) — ${title}`;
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
          <h3><a class="pack-title-link" href="${catHref}">${title}</a></h3>
          <div class="pack-meta">${sub}</div>
        </div>
        <span class="mono pack-meta">${cat.count} ${t('itemsUnit')}</span>
      </div>
      <div class="pack-thumbs" aria-hidden="true">${thumbs}</div>
      <a class="pack-dl-btn" href="${resolveUrl(cat.pack_zip_file)}" download="cc0-props-${cat.id}.zip" aria-label="${dlAria}">
        <span>${t('packDownload')}</span>
        <span class="mono">${packSize}</span>
      </a>
    `;
    grid.appendChild(card);
  }
}

// ---------------- PROP INSPECTOR DIALOG ----------------
function populateDialogMeta(prop: PropItem): void {
  const setTxt = (id: string, val: string): void => {
    const el = document.getElementById(id);
    if (el !== null) {
      el.textContent = val;
    }
  };
  setTxt('dlgCategory', `${categoryName(prop.category)} · ${propSubtitle(prop)}`);
  setTxt('dlgTitle', propTitle(prop));
  setTxt('dlgDesc', propDesc(prop));

  const pageLink = document.getElementById('dlgPageLink') as HTMLAnchorElement | null;
  if (pageLink !== null) {
    pageLink.href = propDedicatedPath(prop.id);
    pageLink.textContent = t('openPage');
  }

  const shareBtn = document.getElementById('dlgShareBtn');
  if (shareBtn !== null) {
    shareBtn.textContent = t('copyLink');
  }

  // Download buttons
  const dlWrap = document.getElementById('dlgDownloads');
  if (dlWrap !== null) {
    const items: { label: string; href: string; dl: string; size: string; primary?: boolean }[] = [
      {
        label: t('downloadBundle'),
        href: resolveUrl(prop.bundle_zip_url ?? `downloads/props/${prop.id}.zip`),
        dl: `${prop.id}.zip`,
        size: fmtBytes(prop.bundle_zip_bytes),
        primary: true,
      },
    ];
    if (prop.files.unitypackage !== undefined) {
      items.push({
        label: t('downloadUnity'),
        href: prop.files.unitypackage.url ?? `${BASE}assets/props/${prop.id}/${prop.files.unitypackage.file}`,
        dl: prop.files.unitypackage.file,
        size: fmtBytes(prop.files.unitypackage.bytes),
      });
    }
    if (prop.files.glb !== undefined) {
      items.push({
        label: t('downloadGlb'),
        href: prop.files.glb.url ?? `${BASE}assets/props/${prop.id}/${prop.files.glb.file}`,
        dl: prop.files.glb.file,
        size: fmtBytes(prop.files.glb.bytes),
      });
    }
    if (prop.files.fbx !== undefined) {
      items.push({
        label: t('downloadFbx'),
        href: prop.files.fbx.url ?? `${BASE}assets/props/${prop.id}/${prop.files.fbx.file}`,
        dl: prop.files.fbx.file,
        size: fmtBytes(prop.files.fbx.bytes),
      });
    }
    dlWrap.innerHTML = items
      .map(
        (it) => `
      <a class="dl-btn${it.primary === true ? ' is-primary' : ''}" href="${it.href}" download="${it.dl}">
        <span>${it.label}</span>
        <span class="dl-size">${it.size}</span>
      </a>`
      )
      .join('');
  }

  // Tech Specs
  const specsEl = document.getElementById('dlgSpecs');
  if (specsEl !== null) {
    const [w, d, h] = prop.dimensions_m;
    const rows = [
      [t('specTris'), `${prop.triangles.toLocaleString()} tris`],
      [t('specLod'), `${prop.has_lod1 ? prop.lod1_triangles.toLocaleString() : '—'} / ${prop.collider_triangles} tris`],
      [t('specDims'), `${w.toFixed(3)} × ${d.toFixed(3)} × ${h.toFixed(3)}`],
      [t('specPivot'), 'Bottom (0,0,0) · +Z Fwd'],
      [t('specTex'), `${prop.texture_resolution}px PBR`],
      [t('specUnity'), prop.formats.includes('unitypackage') ? t('specUnityIncluded') : t('specUnityFbx')],
      [t('specPbr'), prop.pbr_maps.join(', ')],
      [t('specLic'), 'CC0 1.0 Public Domain'],
    ];
    specsEl.innerHTML = rows.map(([k, v]) => `<div class="spec-row"><dt>${k}</dt><dd>${v}</dd></div>`).join('');
  }

  // Tags
  const tagsEl = document.getElementById('dlgTags');
  if (tagsEl !== null) {
    tagsEl.innerHTML = '';
    for (const tag of prop.tags) {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = 'tag-chip';
      b.textContent = `#${tag}`;
      b.addEventListener('click', () => {
        closeDialog();
        searchQuery = `#${tag}`;
        const inp = document.getElementById('searchInput') as HTMLInputElement | null;
        if (inp !== null) {
          inp.value = searchQuery;
        }
        renderGrid();
        revealResults(true);
      });
      tagsEl.appendChild(b);
    }
  }

  // Studio renders gallery
  const mainImg = document.getElementById('dlgMainImg') as HTMLImageElement | null;
  const captionEl = document.getElementById('dlgGalleryCaption');
  const thumbs = document.getElementById('dlgThumbs');
  if (mainImg !== null && thumbs !== null) {
    const imgs = prop.previews.map((k) => ({
      key: k,
      code: k.toUpperCase(),
      viewDesc: t(VIEW_LABEL_KEYS[k] ?? 'viewHero'),
      alt: propImageAlt(prop, k),
      src: `${BASE}assets/props/${prop.id}/previews/${k}.webp`,
    }));

    const first = imgs[0];
    if (first !== undefined) {
      mainImg.src = first.src;
      mainImg.alt = first.alt;
      if (captionEl !== null) {
        captionEl.textContent = `${first.code} — ${first.viewDesc}`;
      }
    }
    thumbs.innerHTML = '';
    imgs.forEach((im, idx) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.className = `thumb-btn${idx === 0 ? ' is-active' : ''}`;
      b.setAttribute('aria-label', `${im.code}: ${im.viewDesc}`);
      b.innerHTML = `<img src="${im.src}" alt="" aria-hidden="true" loading="lazy" decoding="async" width="120" height="90" />`;
      b.addEventListener('click', () => {
        mainImg.src = im.src;
        mainImg.alt = im.alt;
        if (captionEl !== null) {
          captionEl.textContent = `${im.code} — ${im.viewDesc}`;
        }
        thumbs.querySelectorAll('.thumb-btn').forEach((x) => x.classList.remove('is-active'));
        b.classList.add('is-active');
      });
      thumbs.appendChild(b);
    });
  }
}

async function openPropDialog(prop: PropItem): Promise<void> {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (dlg === null) {
    return;
  }
  activeProp = prop;
  populateDialogMeta(prop);
  syncDocumentTitle();

  // Sync deep-link query param
  const url = new URL(window.location.href);
  url.searchParams.set('prop', prop.id);
  window.history.replaceState({}, '', url.toString());

  // Default to 3D Viewer tab
  switchDialogTab('3d');
  if (!dlg.open) {
    dlg.showModal();
  }

  const status = document.getElementById('dlgViewerStatus');
  const glbBytes = prop.files.glb?.bytes ?? 0;
  if (status !== null) {
    status.textContent = `${t('loading3d')}${glbBytes > 0 ? `（${fmtBytes(glbBytes)}）` : '...'}`;
  }

  const dlgStill = document.getElementById('dlgStill') as HTMLImageElement | null;
  if (dlgStill !== null) {
    dlgStill.src = `${BASE}assets/props/${prop.id}/previews/hero.webp`;
    dlgStill.alt = propImageAlt(prop, 'hero');
    dlgStill.classList.remove('is-hidden');
  }

  const canvas = document.getElementById('dlgCanvas') as HTMLCanvasElement | null;
  if (canvas === null) {
    return;
  }
  if (dlgViewer === null) {
    dlgViewer = new PropViewer3D(canvas, { autoRotate: false, showGrid: true });
  }
  try {
    const ok = await dlgViewer.loadGlb(prop.files.glb?.url ?? `${BASE}assets/props/${prop.id}/${prop.id}.glb`);
    if (ok) {
      dlgStill?.classList.add('is-hidden');
      dlgViewer.resize();
      if (status !== null) {
        status.textContent = `${prop.triangles.toLocaleString()} tris · ${fmtDims(prop.dimensions_m)} · ${t('gridCellPrefix')} ${dlgViewer.getGridCellCm()} cm`;
      }
    }
  } catch {
    dlgStill?.classList.remove('is-hidden');
    if (status !== null) {
      status.textContent = t('preview3dUnavailable');
    }
  }
}

function closeDialog(): void {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (dlg?.open === true) {
    dlg.close();
  }
}

function switchDialogTab(tab: '3d' | 'gallery'): void {
  const p3d = document.getElementById('dlg3dPane');
  const pGal = document.getElementById('dlgGalleryPane');
  const ctrls = document.getElementById('dlg3dControls');
  const b3d = document.getElementById('tab3dBtn');
  const bGal = document.getElementById('tabGalleryBtn');
  if (p3d === null || pGal === null || ctrls === null || b3d === null || bGal === null) {
    return;
  }

  const is3d = tab === '3d';
  p3d.hidden = !is3d;
  pGal.hidden = is3d;
  ctrls.hidden = !is3d;
  b3d.classList.toggle('is-active', is3d);
  bGal.classList.toggle('is-active', !is3d);
  b3d.setAttribute('aria-selected', String(is3d));
  bGal.setAttribute('aria-selected', String(!is3d));
  if (is3d) {
    dlgViewer?.resize();
  }
}

function initDialog(): void {
  const dlg = document.getElementById('propDialog') as HTMLDialogElement | null;
  if (dlg === null) {
    return;
  }

  // Modern Web Guidance Safari fallback for closedby="any"
  if (!('closedBy' in HTMLDialogElement.prototype)) {
    dlg.addEventListener('click', (event) => {
      if (event.target !== dlg) {
        return;
      }
      const rect = dlg.getBoundingClientRect();
      const inside =
        rect.top <= event.clientY &&
        event.clientY <= rect.top + rect.height &&
        rect.left <= event.clientX &&
        event.clientX <= rect.left + rect.width;
      if (!inside) {
        dlg.close();
      }
    });
  }

  dlg.addEventListener('close', () => {
    activeProp = null;
    syncDocumentTitle();
    const url = new URL(window.location.href);
    url.searchParams.delete('prop');
    window.history.replaceState({}, '', url.toString());
    if (!heroStageActivated) {
      heroStageActivated = true;
      void updateHeroDisplay(true);
    }
  });

  document.getElementById('dlgCloseBtn')?.addEventListener('click', closeDialog);
  const b3d = document.getElementById('tab3dBtn');
  const bGal = document.getElementById('tabGalleryBtn');
  b3d?.addEventListener('click', () => switchDialogTab('3d'));
  bGal?.addEventListener('click', () => switchDialogTab('gallery'));
  [b3d, bGal].forEach((tabEl) => {
    tabEl?.addEventListener('keydown', (ev) => {
      if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') {
        ev.preventDefault();
        const nextIs3d = tabEl !== b3d;
        switchDialogTab(nextIs3d ? '3d' : 'gallery');
        (nextIs3d ? b3d : bGal)?.focus();
      }
    });
  });

  document.querySelectorAll<HTMLButtonElement>('[data-dlg-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const raw = btn.dataset.dlgMode;
      const mode: ViewMode = raw === 'clay' || raw === 'wire' ? raw : 'pbr';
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

  // Copy dedicated static prop page URL (so X/Discord/Slack shares display the model-specific OGP card!)
  document.getElementById('dlgShareBtn')?.addEventListener('click', async () => {
    const btn = document.getElementById('dlgShareBtn');
    const shareTarget =
      activeProp !== null ? new URL(propDedicatedPath(activeProp.id), window.location.origin).toString() : window.location.href;
    try {
      await navigator.clipboard.writeText(shareTarget);
      if (btn !== null) {
        btn.textContent = t('copied');
      }
    } catch {
      // Clipboard permission unavailable
    }
  });
}

// ---------------- FILTERS & KEYBOARD SHORTCUTS ----------------
function resetFilters(): void {
  selectedCategory = 'all';
  searchQuery = '';
  polyLimit = 'all';
  formatFilter = 'all';
  sortMode = 'curated';
  const sInput = document.getElementById('searchInput') as HTMLInputElement | null;
  const pSel = document.getElementById('polyFilter') as HTMLSelectElement | null;
  const fSel = document.getElementById('formatFilter') as HTMLSelectElement | null;
  const oSel = document.getElementById('sortSelect') as HTMLSelectElement | null;
  if (sInput !== null) {
    sInput.value = '';
  }
  if (pSel !== null) {
    pSel.value = 'all';
  }
  if (fSel !== null) {
    fSel.value = 'all';
  }
  if (oSel !== null) {
    oSel.value = 'curated';
  }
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
    gBtn.setAttribute('aria-pressed', 'true');
    cBtn?.classList.remove('is-active');
    cBtn?.setAttribute('aria-pressed', 'false');
  });
  cBtn?.addEventListener('click', () => {
    grid?.classList.add('is-compact');
    cBtn.classList.add('is-active');
    cBtn.setAttribute('aria-pressed', 'true');
    gBtn?.classList.remove('is-active');
    gBtn?.setAttribute('aria-pressed', 'false');
  });

  document.getElementById('langToggle')?.addEventListener('click', () => {
    currentLang = currentLang === 'ja' ? 'en' : 'ja';
    try {
      localStorage.setItem('cc0-lang', currentLang);
    } catch {
      // Ignore storage errors
    }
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
  const params = new URLSearchParams(window.location.search);
  const initialCat = params.get('category');
  if (initialCat !== null && categories.some((c) => c.id === initialCat)) {
    selectedCategory = initialCat;
  }
  const initialQuery = params.get('q');
  if (initialQuery !== null && initialQuery.trim() !== '') {
    searchQuery = initialQuery.trim();
    const inp = document.getElementById('searchInput') as HTMLInputElement | null;
    if (inp !== null) {
      inp.value = searchQuery;
    }
  }

  initThemeToggle();
  initHeroControls();
  initControls();
  initDialog();
  applyI18n();
  void updateHeroDisplay(true);

  // Support deep link ?prop=<id>
  const deepId = params.get('prop');
  if (deepId !== null) {
    const found = catalog.props.find((p) => p.id === deepId);
    if (found !== undefined) {
      void openPropDialog(found);
    }
  }
}

boot();
