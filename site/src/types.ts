export interface PropFileInfo {
  file: string;
  bytes: number;
  url?: string;
  sha256?: string;
}

export interface PropItem {
  id: string;
  name_ja: string;
  name_en: string;
  category: string;
  budget_tier: 'small' | 'medium' | 'furniture' | 'large';
  tags: string[];
  description_ja: string;
  description_en: string;
  license: string;
  triangles: number;
  lod1_triangles: number;
  collider_triangles: number;
  dimensions_m: [number, number, number];
  texture_resolution: number;
  pbr_maps: string[];
  has_lod1: boolean;
  has_glass: boolean;
  has_emission: boolean;
  formats: string[];
  files: Record<string, PropFileInfo>;
  previews: string[];
  preview_urls?: Record<string, string>;
  bundle_zip_bytes?: number;
  bundle_zip_url?: string;
  bundle_zip_sha256?: string;
  provenance: {
    origin: string;
    license: string;
    verified_date: string;
    script: string;
  };
}

export interface CategoryInfo {
  id: string;
  name_ja: string;
  name_en: string;
  order: number;
  count: number;
  pack_zip_file?: string | null;
  pack_zip_bytes?: number;
  pack_zip_sha256?: string;
}

export interface CatalogData {
  generated_at_utc: string;
  license: string;
  total_props: number;
  categories: CategoryInfo[];
  props: PropItem[];
}
