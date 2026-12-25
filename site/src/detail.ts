import './styles/main.css';
import { DICT, type Lang } from './i18n';
import type { ViewMode } from './viewer3d';

let currentLang: Lang = localStorage.getItem('cc0-lang') === 'en' ? 'en' : 'ja';

function t(key: string): string {
  return DICT[currentLang][key] ?? DICT.ja[key] ?? key;
}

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

function applyHeaderI18n(): void {
  document.documentElement.lang = currentLang;
  const label = document.getElementById('langLabel');
  if (label !== null) {
    label.textContent = currentLang === 'ja' ? 'EN' : '日本語';
  }
  document.querySelectorAll<HTMLElement>('[data-i18n]').forEach((el) => {
    const k = el.dataset.i18n;
    if (k !== undefined && DICT[currentLang][k] !== undefined) {
      el.textContent = DICT[currentLang][k];
    }
  });
}

function initLangToggle(): void {
  const btn = document.getElementById('langToggle');
  if (btn === null) {
    return;
  }
  btn.addEventListener('click', () => {
    currentLang = currentLang === 'ja' ? 'en' : 'ja';
    try {
      localStorage.setItem('cc0-lang', currentLang);
    } catch {
      // Ignore storage quota / private-mode restrictions
    }
    applyHeaderI18n();
  });
}

async function initPropDetailViewer(): Promise<void> {
  const container = document.querySelector<HTMLElement>('[data-prop-detail]');
  if (container === null) {
    return;
  }

  const shareBtn = document.getElementById('detailShareBtn');
  if (shareBtn !== null) {
    shareBtn.addEventListener('click', async () => {
      const shareUrl = shareBtn.dataset.shareUrl ?? window.location.href;
      try {
        await navigator.clipboard.writeText(shareUrl);
        shareBtn.textContent = t('copied');
      } catch {
        // Clipboard permission denied
      }
    });
  }

  // Studio renders thumbnail switcher
  const mainImg = document.getElementById('detailMainImg') as HTMLImageElement | null;
  const captionEl = document.getElementById('detailGalleryCaption');
  const thumbBtns = document.querySelectorAll<HTMLButtonElement>('#detailThumbs .thumb-btn');
  thumbBtns.forEach((btn) => {
    btn.addEventListener('click', () => {
      const nextSrc = btn.dataset.gallerySrc;
      const nextAlt = btn.dataset.galleryAlt;
      const nextCap = btn.dataset.galleryCaption;
      if (mainImg !== null && nextSrc !== undefined) {
        mainImg.src = nextSrc;
        if (nextAlt !== undefined) {
          mainImg.alt = nextAlt;
        }
      }
      if (captionEl !== null && nextCap !== undefined) {
        captionEl.textContent = nextCap;
      }
      thumbBtns.forEach((b) => {
        b.classList.toggle('is-active', b === btn);
      });
    });
  });

  const tab3d = document.getElementById('detailTab3d');
  const tabGal = document.getElementById('detailTabGallery');
  const pane3d = document.getElementById('detail3dPane');
  const paneGal = document.getElementById('detailGalleryPane');
  const ctrls = document.getElementById('detail3dControls');

  const canvas = document.getElementById('detailCanvas') as HTMLCanvasElement | null;
  const still = document.getElementById('detailStill');
  const status = document.getElementById('detailViewerStatus');
  const glbUrl = container.dataset.glbUrl ?? '';
  const tris = Number(container.dataset.tris ?? '0');
  const dims = container.dataset.dims ?? '';

  if (canvas === null || glbUrl === '') {
    return;
  }

  const { PropViewer3D } = await import('./viewer3d');
  const viewer = new PropViewer3D(canvas, { autoRotate: false, showGrid: true });

  const switchTab = (mode: '3d' | 'gallery'): void => {
    if (pane3d === null || paneGal === null || ctrls === null || tab3d === null || tabGal === null) {
      return;
    }
    const is3d = mode === '3d';
    pane3d.hidden = !is3d;
    paneGal.hidden = is3d;
    ctrls.hidden = !is3d;
    tab3d.classList.toggle('is-active', is3d);
    tabGal.classList.toggle('is-active', !is3d);
    tab3d.setAttribute('aria-selected', String(is3d));
    tabGal.setAttribute('aria-selected', String(!is3d));
    if (is3d) {
      viewer.resize();
    }
  };

  tab3d?.addEventListener('click', () => switchTab('3d'));
  tabGal?.addEventListener('click', () => switchTab('gallery'));
  [tab3d, tabGal].forEach((tabEl) => {
    tabEl?.addEventListener('keydown', (ev) => {
      if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') {
        ev.preventDefault();
        const nextIs3d = tabEl !== tab3d;
        switchTab(nextIs3d ? '3d' : 'gallery');
        (nextIs3d ? tab3d : tabGal)?.focus();
      }
    });
  });

  document.querySelectorAll<HTMLButtonElement>('[data-detail-mode]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const raw = btn.dataset.detailMode;
      const mode: ViewMode = raw === 'clay' || raw === 'wire' ? raw : 'pbr';
      document.querySelectorAll<HTMLButtonElement>('[data-detail-mode]').forEach((b) => {
        const active = b === btn;
        b.classList.toggle('is-active', active);
        b.setAttribute('aria-pressed', String(active));
      });
      viewer.setMode(mode);
    });
  });

  const gridBtn = document.getElementById('detailGridBtn');
  let gridOn = true;
  gridBtn?.addEventListener('click', () => {
    gridOn = !gridOn;
    gridBtn.classList.toggle('is-active', gridOn);
    gridBtn.setAttribute('aria-pressed', String(gridOn));
    viewer.setGridVisible(gridOn);
  });

  document.getElementById('detailResetCamBtn')?.addEventListener('click', () => {
    viewer.resetCamera();
  });

  try {
    const ok = await viewer.loadGlb(glbUrl);
    if (ok) {
      still?.classList.add('is-hidden');
      viewer.resize();
      if (status !== null) {
        status.textContent = `${tris.toLocaleString()} tris · ${dims} · ${t('gridCellPrefix')} ${viewer.getGridCellCm()} cm`;
      }
    }
  } catch {
    still?.classList.remove('is-hidden');
    if (status !== null) {
      status.textContent = t('preview3dUnavailable');
    }
  }
}

initThemeToggle();
initLangToggle();
applyHeaderI18n();
void initPropDetailViewer();
