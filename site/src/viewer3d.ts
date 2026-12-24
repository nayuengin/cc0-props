import type * as THREE_NS from 'three';

export type ViewMode = 'pbr' | 'clay' | 'wire';

export class PropViewer3D {
  private canvas: HTMLCanvasElement;
  private three: typeof THREE_NS | null = null;
  private renderer: THREE_NS.WebGLRenderer | null = null;
  private scene: THREE_NS.Scene | null = null;
  private camera: THREE_NS.PerspectiveCamera | null = null;
  private controls: any = null;
  private modelGroup: THREE_NS.Group | null = null;
  private gridHelper: THREE_NS.GridHelper | null = null;
  private keyLight: THREE_NS.DirectionalLight | null = null;
  private origMaterials = new Map<THREE_NS.Mesh, THREE_NS.Material | THREE_NS.Material[]>();
  private clayMat: THREE_NS.MeshStandardMaterial | null = null;
  private wireMat: THREE_NS.MeshBasicMaterial | null = null;
  private rafId = 0;
  private mode: ViewMode = 'pbr';
  private showGrid: boolean;
  private autoRotate: boolean;
  private embedded: boolean;
  private onAutoRotateChange?: (on: boolean) => void;
  private visible = true;
  private loadSeq = 0;
  private ready: Promise<void> | null = null;
  private lastGridCellCm = 10;
  private resizeObserver: ResizeObserver | null = null;
  private intersectionObserver: IntersectionObserver | null = null;
  private defaultCamPos: [number, number, number] = [1.2, 0.9, 1.4];
  private defaultTarget: [number, number, number] = [0, 0.3, 0];
  private disposed = false;

  constructor(
    canvas: HTMLCanvasElement,
    opts: {
      autoRotate?: boolean;
      showGrid?: boolean;
      embedded?: boolean;
      onAutoRotateChange?: (on: boolean) => void;
    } = {}
  ) {
    this.canvas = canvas;
    this.autoRotate = opts.autoRotate ?? false;
    this.showGrid = opts.showGrid ?? true;
    this.embedded = opts.embedded ?? false;
    this.onAutoRotateChange = opts.onAutoRotateChange;
  }

  getGridCellCm(): number {
    return this.lastGridCellCm;
  }

  isAutoRotate(): boolean {
    return this.autoRotate;
  }

  setAutoRotate(on: boolean): void {
    this.autoRotate = on;
    if (this.controls) {
      this.controls.autoRotate = on;
    }
    this.onAutoRotateChange?.(on);
  }

  private clearModel(): void {
    if (!this.modelGroup) return;
    if (this.scene) {
      this.scene.remove(this.modelGroup);
    }
    const disposeMat = (m: THREE_NS.Material) => {
      for (const val of Object.values(m as unknown as Record<string, unknown>)) {
        if (val && typeof val === 'object' && 'isTexture' in val && typeof (val as unknown as { dispose?: () => void }).dispose === 'function') {
          (val as unknown as { dispose: () => void }).dispose();
        }
      }
      m.dispose();
    };
    this.modelGroup.traverse((child) => {
      if ((child as THREE_NS.Mesh).isMesh) {
        const mesh = child as THREE_NS.Mesh;
        mesh.geometry?.dispose();
        const orig = this.origMaterials.get(mesh) ?? mesh.material;
        if (Array.isArray(orig)) orig.forEach(disposeMat);
        else if (orig && orig !== this.clayMat && orig !== this.wireMat) disposeMat(orig);
      }
    });
    this.origMaterials.clear();
    this.modelGroup = null;
  }

  async init(): Promise<void> {
    if (this.renderer || this.disposed) return;
    const THREE = await import('three');
    const { OrbitControls } = await import('three/examples/jsm/controls/OrbitControls.js');
    const { RoomEnvironment } = await import('three/examples/jsm/environments/RoomEnvironment.js');
    this.three = THREE;

    const renderer = new THREE.WebGLRenderer({
      canvas: this.canvas,
      antialias: true,
      alpha: true,
      powerPreference: 'high-performance',
    });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.toneMapping = THREE.NeutralToneMapping;
    renderer.toneMappingExposure = 0.92;
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.shadowMap.enabled = true;
    renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer = renderer;

    const scene = new THREE.Scene();
    const pmrem = new THREE.PMREMGenerator(renderer);
    scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    scene.environmentIntensity = 0.72;
    pmrem.dispose();
    this.scene = scene;

    // Sculptural 3-point gallery lighting with steeper key for grounded, soft museum shadow
    const hemi = new THREE.HemisphereLight(0xfffaf2, 0x9c988f, 0.30);
    scene.add(hemi);

    const key = new THREE.DirectionalLight(0xfff5e8, 1.35);
    key.position.set(-1.0, 5.2, 2.0);
    key.castShadow = true;
    key.shadow.mapSize.set(512, 512);
    key.shadow.bias = -0.0001;
    key.shadow.normalBias = 0.003;
    scene.add(key);
    scene.add(key.target);
    this.keyLight = key;

    const rim = new THREE.DirectionalLight(0xdce8ff, 0.65);
    rim.position.set(2.8, 2.4, -2.5);
    scene.add(rim);

    // Shadow catcher plane at y = 0
    const shadowGeo = new THREE.PlaneGeometry(12, 12);
    const shadowMat = new THREE.ShadowMaterial({ opacity: 0.20 });
    const shadowPlane = new THREE.Mesh(shadowGeo, shadowMat);
    shadowPlane.rotation.x = -Math.PI / 2;
    shadowPlane.position.y = -0.0003;
    shadowPlane.receiveShadow = true;
    scene.add(shadowPlane);

    const grid = new THREE.GridHelper(1.0, 10, 0xc93a16, 0x8a8780);
    (grid.material as THREE_NS.Material).transparent = true;
    (grid.material as THREE_NS.Material).opacity = 0.26;
    grid.visible = this.showGrid;
    scene.add(grid);
    this.gridHelper = grid;

    const camera = new THREE.PerspectiveCamera(36, 4 / 3, 0.01, 100);
    this.camera = camera;

    const controls = new OrbitControls(camera, this.canvas);
    controls.enableDamping = true;
    controls.dampingFactor = 0.07;
    controls.autoRotate = this.autoRotate;
    controls.autoRotateSpeed = 1.4;
    controls.minDistance = 0.08;
    controls.maxDistance = 12;
    if (this.embedded) {
      controls.enableZoom = false;
      controls.enablePan = false;
      this.canvas.style.touchAction = 'pan-y';
      controls.addEventListener('start', () => {
        if (this.autoRotate) this.setAutoRotate(false);
      });
    }
    this.controls = controls;

    this.clayMat = new THREE.MeshStandardMaterial({
      color: 0xb8b4ac,
      roughness: 0.58,
      metalness: 0.02,
    });
    this.wireMat = new THREE.MeshBasicMaterial({
      color: 0xe5461f,
      wireframe: true,
    });

    this.resize();
    this.resizeObserver = new ResizeObserver(() => this.resize());
    if (this.canvas.parentElement) {
      this.resizeObserver.observe(this.canvas.parentElement);
    }

    if (typeof IntersectionObserver !== 'undefined') {
      this.intersectionObserver = new IntersectionObserver(
        (entries) => {
          this.visible = entries.some((e) => e.isIntersecting);
        },
        { threshold: 0.01 }
      );
      this.intersectionObserver.observe(this.canvas);
    }

    const animate = () => {
      if (this.disposed) return;
      this.rafId = requestAnimationFrame(animate);
      if (!this.visible) return;
      this.controls?.update();
      if (this.renderer && this.scene && this.camera) {
        this.renderer.render(this.scene, this.camera);
      }
    };
    animate();
  }

  resize(): void {
    if (!this.renderer || !this.camera) return;
    const parent = this.canvas.parentElement;
    if (!parent) return;
    const w = Math.max(120, parent.clientWidth);
    const h = Math.max(120, parent.clientHeight);
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
  }

  async loadGlb(url: string): Promise<boolean> {
    const seq = ++this.loadSeq;
    this.clearModel();
    await (this.ready ??= this.init().catch((e) => {
      this.ready = null;
      throw e;
    }));
    if (!this.three || !this.scene || !this.camera || !this.controls || seq !== this.loadSeq) return false;
    const THREE = this.three;
    const { GLTFLoader } = await import('three/examples/jsm/loaders/GLTFLoader.js');

    const loader = new GLTFLoader();
    const gltf = await loader.loadAsync(url);
    if (seq !== this.loadSeq || this.disposed) return false;

    this.clearModel();

    const root = gltf.scene;
    const group = new THREE.Group();
    group.add(root);
    this.scene.add(group);
    this.modelGroup = group;

    root.traverse((child) => {
      if ((child as THREE_NS.Mesh).isMesh) {
        const mesh = child as THREE_NS.Mesh;
        mesh.castShadow = true;
        mesh.receiveShadow = true;
        this.origMaterials.set(mesh, mesh.material);
      }
    });

    // Fit camera and tight shadow frustum cleanly to bounding box
    const box = new THREE.Box3().setFromObject(root);
    const size = new THREE.Vector3();
    const center = new THREE.Vector3();
    box.getSize(size);
    box.getCenter(center);

    const maxDim = Math.max(size.x, size.y, size.z, 0.08);
    const radius = Math.max(0.05, size.length() * 0.5);
    const fovRad = (this.camera.fov * Math.PI) / 180;
    const dist = (radius / Math.sin(fovRad / 2)) * 1.18;

    if (this.keyLight) {
      const key = this.keyLight;
      const cam = key.shadow.camera;
      const r = radius * 1.15;
      key.target.position.copy(center);
      key.position.set(-1.0, 5.2, 2.0).setLength(radius * 4.0).add(center);
      cam.left = cam.bottom = -r;
      cam.right = cam.top = r;
      cam.near = radius * 1.5;
      cam.far = radius * 8.5;
      cam.updateProjectionMatrix();
      key.shadow.normalBias = radius * 0.004;
    }

    // Exact metric ruler floor grid: 5 cm, 10 cm, or 50 cm cells
    const gridSpan = maxDim < 0.35 ? 0.5 : maxDim < 1.2 ? 1.0 : 5.0;
    this.lastGridCellCm = Math.round((gridSpan / 10) * 100);
    if (this.gridHelper) {
      this.scene.remove(this.gridHelper);
      const nextGrid = new THREE.GridHelper(gridSpan, 10, 0xc93a16, 0x8a8780);
      (nextGrid.material as THREE_NS.Material).transparent = true;
      (nextGrid.material as THREE_NS.Material).opacity = 0.26;
      nextGrid.visible = this.showGrid;
      this.scene.add(nextGrid);
      this.gridHelper = nextGrid;
    }

    this.defaultTarget = [center.x, center.y, center.z];
    this.defaultCamPos = [center.x + dist * 0.62, center.y + dist * 0.36, center.z + dist * 0.78];
    this.resetCamera();
    this.setMode(this.mode);
    return true;
  }

  setMode(mode: ViewMode): void {
    this.mode = mode;
    if (!this.modelGroup) return;
    this.origMaterials.forEach((origMat, mesh) => {
      if (mode === 'pbr') mesh.material = origMat;
      else if (mode === 'clay' && this.clayMat) mesh.material = this.clayMat;
      else if (mode === 'wire' && this.wireMat) mesh.material = this.wireMat;
    });
  }

  setGridVisible(visible: boolean): void {
    this.showGrid = visible;
    if (this.gridHelper) this.gridHelper.visible = visible;
  }

  resetCamera(): void {
    if (!this.camera || !this.controls) return;
    this.camera.position.set(...this.defaultCamPos);
    this.controls.target.set(...this.defaultTarget);
    this.controls.update();
  }

  dispose(): void {
    this.disposed = true;
    cancelAnimationFrame(this.rafId);
    this.clearModel();
    this.resizeObserver?.disconnect();
    this.intersectionObserver?.disconnect();
    this.controls?.dispose();
    this.clayMat?.dispose();
    this.wireMat?.dispose();
    this.renderer?.dispose();
    this.renderer = null;
  }
}
