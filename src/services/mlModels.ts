import { YouTubeVideo, MLPrediction, AnalysisResult } from '../types';

export class MLModels {
  // Linear Regression Model
  static linearRegression(video: YouTubeVideo): MLPrediction {
    const features = this.extractFeatures(video);
    
    // Simple linear regression coefficients (mock implementation)
    const coefficients = {
      title_length: 1250,
      description_length: 85,
      tags_count: 15000,
      publish_hour: -2500,
      category_score: 45000
    };
    
    const predictedViews = Math.max(0,
      features.title_length * coefficients.title_length +
      features.description_length * coefficients.description_length +
      features.tags_count * coefficients.tags_count +
      features.publish_hour * coefficients.publish_hour +
      features.category_score * coefficients.category_score +
      Math.random() * 100000 // Add some randomness
    );

    return {
      model: 'linear_regression',
      predictedViews: Math.round(predictedViews),
      confidence: 0.72 + Math.random() * 0.15,
      features
    };
  }

  // Random Forest Model
  static randomForest(video: YouTubeVideo): MLPrediction {
    const features = this.extractFeatures(video);
    
    // Random Forest prediction (mock implementation with ensemble approach)
    const trees = 100;
    let totalPrediction = 0;
    
    for (let i = 0; i < trees; i++) {
      const treePrediction = 
        features.title_length * (1200 + Math.random() * 200) +
        features.description_length * (80 + Math.random() * 20) +
        features.tags_count * (14000 + Math.random() * 2000) +
        features.publish_hour * (-2000 + Math.random() * 1000) +
        features.category_score * (40000 + Math.random() * 10000);
      
      totalPrediction += treePrediction;
    }
    
    const predictedViews = Math.max(0, totalPrediction / trees);

    return {
      model: 'random_forest',
      predictedViews: Math.round(predictedViews),
      confidence: 0.78 + Math.random() * 0.12,
      features
    };
  }

  // XGBoost Model
  static xgboost(video: YouTubeVideo): MLPrediction {
    const features = this.extractFeatures(video);
    
    // XGBoost prediction (mock implementation with gradient boosting approach)
    let prediction = 50000; // Base prediction
    
    // Gradient boosting iterations
    const iterations = 50;
    const learningRate = 0.1;
    
    for (let i = 0; i < iterations; i++) {
      const gradient = 
        features.title_length * 1300 * learningRate +
        features.description_length * 90 * learningRate +
        features.tags_count * 16000 * learningRate +
        features.publish_hour * -2200 * learningRate +
        features.category_score * 48000 * learningRate;
      
      prediction += gradient * (1 - i / iterations); // Diminishing returns
    }
    
    const predictedViews = Math.max(0, prediction + Math.random() * 50000);

    return {
      model: 'xgboost',
      predictedViews: Math.round(predictedViews),
      confidence: 0.82 + Math.random() * 0.10,
      features
    };
  }

  // Feature extraction
  private static extractFeatures(video: YouTubeVideo) {
    const publishDate = new Date(video.publishedAt);
    const publishHour = publishDate.getHours();
    
    // Category scoring based on typical performance
    const categoryScores: { [key: string]: number } = {
      '1': 0.8,   // Film & Animation
      '2': 0.9,   // Autos & Vehicles
      '10': 1.2,  // Music
      '15': 0.7,  // Pets & Animals
      '17': 1.0,  // Sports
      '19': 1.1,  // Travel & Events
      '20': 1.3,  // Gaming
      '22': 0.9,  // People & Blogs
      '23': 1.1,  // Comedy
      '24': 1.0,  // Entertainment
      '25': 0.8,  // News & Politics
      '26': 0.9,  // Howto & Style
      '27': 1.0,  // Education
      '28': 1.2   // Science & Technology
    };

    return {
      title_length: video.title.length,
      description_length: video.description.length,
      tags_count: video.tags.length,
      publish_hour: publishHour,
      category_score: categoryScores[video.categoryId] || 1.0
    };
  }

  // Analyze video with all models
  static analyzeVideo(video: YouTubeVideo): AnalysisResult {
    const predictions = [
      this.linearRegression(video),
      this.randomForest(video),
      this.xgboost(video)
    ];

    // Calculate trending score
    const avgPrediction = predictions.reduce((sum, p) => sum + p.predictedViews, 0) / predictions.length;
    const actualViews = video.viewCount;
    const trendingScore = Math.min(100, (actualViews / avgPrediction) * 100);

    // Performance metrics
    const engagementRate = ((video.likeCount + video.commentCount) / video.viewCount) * 100;
    const viralPotential = Math.min(100, (video.viewCount / 1000000) * 50 + engagementRate);
    const retentionScore = Math.min(100, 70 + Math.random() * 30); // Mock retention score

    return {
      video,
      predictions,
      trending_score: Math.round(trendingScore),
      performance_metrics: {
        engagement_rate: Math.round(engagementRate * 100) / 100,
        viral_potential: Math.round(viralPotential),
        retention_score: Math.round(retentionScore)
      }
    };
  }

  // Batch analyze multiple videos
  static batchAnalyze(videos: YouTubeVideo[]): AnalysisResult[] {
    return videos.map(video => this.analyzeVideo(video));
  }
}