export interface YouTubeVideo {
  id: string;
  title: string;
  channelTitle: string;
  publishedAt: string;
  viewCount: number;
  likeCount: number;
  commentCount: number;
  duration: string;
  categoryId: string;
  tags: string[];
  description: string;
  thumbnailUrl: string;
}

export interface MLPrediction {
  model: 'linear_regression' | 'random_forest' | 'xgboost';
  predictedViews: number;
  confidence: number;
  features: {
    title_length: number;
    description_length: number;
    tags_count: number;
    publish_hour: number;
    category_score: number;
  };
}

export interface AnalysisResult {
  video: YouTubeVideo;
  predictions: MLPrediction[];
  trending_score: number;
  performance_metrics: {
    engagement_rate: number;
    viral_potential: number;
    retention_score: number;
  };
}

export interface User {
  uid: string;
  email: string;
  displayName: string;
  photoURL?: string;
  createdAt: string;
}