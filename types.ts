
export interface DocumentItem {
  id: string;
  type: 'pdf' | 'csv' | 'txt' | 'email';
  title: string;
  content: string;
  isMessy: boolean;
}

export interface StructuredData {
  summary: string;
  entities: { name: string; type: string }[];
  key_metrics: Record<string, any>;
  metadata: {
    confidence: number;
    schema_version: string;
  };
}

export enum AppSection {
  HERO = 'hero',
  VISUALIZER = 'visualizer',
  DEMO = 'demo'
}
