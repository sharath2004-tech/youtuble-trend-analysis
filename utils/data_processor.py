import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import re

class DataProcessor:
    def __init__(self):
        self.category_mapping = {
            '1': 'Film & Animation',
            '2': 'Autos & Vehicles',
            '10': 'Music',
            '15': 'Pets & Animals',
            '17': 'Sports',
            '19': 'Travel & Events',
            '20': 'Gaming',
            '22': 'People & Blogs',
            '23': 'Comedy',
            '24': 'Entertainment',
            '25': 'News & Politics',
            '26': 'Howto & Style',
            '27': 'Education',
            '28': 'Science & Technology'
        }
    
    def clean_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess the data"""
        data = df.copy()
        
        # Handle missing values
        numeric_columns = ['view_count', 'like_count', 'comment_count', 'duration_seconds']
        for col in numeric_columns:
            if col in data.columns:
                data[col] = pd.to_numeric(data[col], errors='coerce').fillna(0)
        
        # Clean text columns
        text_columns = ['title', 'description', 'channel_title']
        for col in text_columns:
            if col in data.columns:
                data[col] = data[col].astype(str).fillna('')
        
        # Convert published_at to datetime
        if 'published_at' in data.columns:
            data['published_at'] = pd.to_datetime(data['published_at'], errors='coerce')
        
        # Map category IDs to names
        if 'category' in data.columns:
            data['category'] = data['category'].map(self.category_mapping).fillna('Unknown')
        
        # Remove duplicates
        if 'video_id' in data.columns:
            data = data.drop_duplicates(subset=['video_id'])
        
        return data
    
    def extract_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Extract additional features from the data"""
        data = df.copy()
        
        # Time-based features
        if 'published_at' in data.columns:
            data['publish_hour'] = data['published_at'].dt.hour
            data['publish_day'] = data['published_at'].dt.dayofweek
            data['publish_month'] = data['published_at'].dt.month
            data['is_weekend'] = (data['publish_day'] >= 5).astype(int)
            
            # Time since publication
            now = datetime.now()
            data['hours_since_publish'] = (now - data['published_at']).dt.total_seconds() / 3600
        
        # Text features
        if 'title' in data.columns:
            data['title_length'] = data['title'].str.len()
            data['title_word_count'] = data['title'].str.split().str.len()
            data['has_question_mark'] = data['title'].str.contains('\?').astype(int)
            data['has_exclamation'] = data['title'].str.contains('!').astype(int)
            data['title_caps_ratio'] = data['title'].apply(self._calculate_caps_ratio)
        
        if 'description' in data.columns:
            data['description_length'] = data['description'].str.len()
            data['description_word_count'] = data['description'].str.split().str.len()
        
        # Tags features
        if 'tags' in data.columns:
            data['tags_count'] = data['tags'].apply(lambda x: len(x) if isinstance(x, list) else 0)
        
        # Engagement features
        numeric_cols = ['view_count', 'like_count', 'comment_count']
        if all(col in data.columns for col in numeric_cols):
            data['like_rate'] = data['like_count'] / (data['view_count'] + 1)
            data['comment_rate'] = data['comment_count'] / (data['view_count'] + 1)
            data['engagement_rate'] = (data['like_count'] + data['comment_count']) / (data['view_count'] + 1)
            data['like_comment_ratio'] = data['like_count'] / (data['comment_count'] + 1)
        
        # Duration features
        if 'duration_seconds' in data.columns:
            data['duration_minutes'] = data['duration_seconds'] / 60
            data['is_short'] = (data['duration_seconds'] < 60).astype(int)
            data['is_medium'] = ((data['duration_seconds'] >= 60) & (data['duration_seconds'] <= 600)).astype(int)
            data['is_long'] = (data['duration_seconds'] > 600).astype(int)
        
        return data
    
    def _calculate_caps_ratio(self, text: str) -> float:
        """Calculate ratio of capital letters in text"""
        if not text:
            return 0.0
        caps_count = sum(1 for c in text if c.isupper())
        return caps_count / len(text)
    
    def detect_outliers(self, df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """Detect outliers using IQR method"""
        data = df.copy()
        outlier_info = {}
        
        for col in columns:
            if col in data.columns:
                Q1 = data[col].quantile(0.25)
                Q3 = data[col].quantile(0.75)
                IQR = Q3 - Q1
                
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                outliers = (data[col] < lower_bound) | (data[col] > upper_bound)
                outlier_info[col] = {
                    'count': outliers.sum(),
                    'percentage': (outliers.sum() / len(data)) * 100,
                    'lower_bound': lower_bound,
                    'upper_bound': upper_bound
                }
                
                data[f'{col}_is_outlier'] = outliers.astype(int)
        
        data.outlier_info = outlier_info
        return data
    
    def create_performance_categories(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create performance categories based on view counts"""
        data = df.copy()
        
        if 'view_count' in data.columns:
            # Define percentiles for performance categories
            low_threshold = data['view_count'].quantile(0.33)
            high_threshold = data['view_count'].quantile(0.67)
            
            def categorize_performance(views):
                if views <= low_threshold:
                    return 'Low'
                elif views <= high_threshold:
                    return 'Medium'
                else:
                    return 'High'
            
            data['performance_category'] = data['view_count'].apply(categorize_performance)
        
        return data
    
    def calculate_trending_score(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate a trending score based on multiple factors"""
        data = df.copy()
        
        required_cols = ['view_count', 'like_count', 'comment_count', 'hours_since_publish']
        if not all(col in data.columns for col in required_cols):
            return data
        
        # Normalize metrics (0-1 scale)
        data['view_score'] = (data['view_count'] - data['view_count'].min()) / (data['view_count'].max() - data['view_count'].min())
        data['engagement_score'] = data['engagement_rate'] / data['engagement_rate'].max()
        
        # Time decay factor (newer videos get higher scores)
        max_hours = data['hours_since_publish'].max()
        data['recency_score'] = 1 - (data['hours_since_publish'] / max_hours)
        
        # Combined trending score
        data['trending_score'] = (
            0.4 * data['view_score'] +
            0.3 * data['engagement_score'] +
            0.3 * data['recency_score']
        ) * 100
        
        return data
    
    def get_data_summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        """Get comprehensive data summary"""
        summary = {
            'basic_info': {
                'total_videos': len(df),
                'columns': list(df.columns),
                'memory_usage': df.memory_usage(deep=True).sum(),
                'date_range': {}
            },
            'numeric_summary': {},
            'categorical_summary': {},
            'missing_values': {},
            'data_quality': {}
        }
        
        # Date range
        if 'published_at' in df.columns:
            summary['basic_info']['date_range'] = {
                'earliest': df['published_at'].min(),
                'latest': df['published_at'].max(),
                'span_days': (df['published_at'].max() - df['published_at'].min()).days
            }
        
        # Numeric columns summary
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            summary['numeric_summary'] = df[numeric_cols].describe().to_dict()
        
        # Categorical columns summary
        categorical_cols = df.select_dtypes(include=['object']).columns
        for col in categorical_cols:
            summary['categorical_summary'][col] = {
                'unique_values': df[col].nunique(),
                'top_values': df[col].value_counts().head().to_dict()
            }
        
        # Missing values
        missing = df.isnull().sum()
        summary['missing_values'] = {
            col: {'count': int(missing[col]), 'percentage': float(missing[col] / len(df) * 100)}
            for col in missing.index if missing[col] > 0
        }
        
        # Data quality metrics
        summary['data_quality'] = {
            'completeness': float((1 - df.isnull().sum().sum() / (len(df) * len(df.columns))) * 100),
            'duplicates': int(df.duplicated().sum()),
            'unique_videos': int(df['video_id'].nunique()) if 'video_id' in df.columns else 'N/A'
        }
        
        return summary
    
    def export_processed_data(self, df: pd.DataFrame, filename: str = None) -> str:
        """Export processed data to CSV"""
        if filename is None:
            filename = f"processed_youtube_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        df.to_csv(filename, index=False)
        return filename