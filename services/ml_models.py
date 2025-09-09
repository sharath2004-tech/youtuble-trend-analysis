import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import xgboost as xgb
from typing import Dict, List, Any
import warnings
warnings.filterwarnings('ignore')

class MLModels:
    def __init__(self):
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.models = {
            'Linear Regression': LinearRegression(),
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'XGBoost': xgb.XGBRegressor(n_estimators=100, random_state=42)
        }
    
    def prepare_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Prepare features for ML models"""
        # Create a copy to avoid modifying original data
        data = df.copy()
        
        # Convert published_at to datetime
        data['published_at'] = pd.to_datetime(data['published_at'])
        
        # Extract time-based features
        data['publish_hour'] = data['published_at'].dt.hour
        data['publish_day'] = data['published_at'].dt.dayofweek
        data['publish_month'] = data['published_at'].dt.month
        
        # Text-based features
        data['title_length'] = data['title'].str.len()
        data['description_length'] = data['description'].str.len()
        data['tags_count'] = data['tags'].apply(lambda x: len(x) if isinstance(x, list) else 0)
        
        # Engagement features
        data['like_ratio'] = data['like_count'] / (data['view_count'] + 1)
        data['comment_ratio'] = data['comment_count'] / (data['view_count'] + 1)
        data['engagement_rate'] = (data['like_count'] + data['comment_count']) / (data['view_count'] + 1)
        
        # Duration features
        data['duration_minutes'] = data['duration_seconds'] / 60
        data['is_short_video'] = (data['duration_seconds'] < 60).astype(int)
        data['is_long_video'] = (data['duration_seconds'] > 600).astype(int)
        
        # Category encoding
        if 'category' in data.columns:
            if 'category' not in self.label_encoders:
                self.label_encoders['category'] = LabelEncoder()
                data['category_encoded'] = self.label_encoders['category'].fit_transform(data['category'])
            else:
                data['category_encoded'] = self.label_encoders['category'].transform(data['category'])
        
        return data
    
    def get_feature_columns(self) -> List[str]:
        """Get list of feature columns for ML models"""
        return [
            'duration_seconds', 'title_length', 'description_length', 'tags_count',
            'publish_hour', 'publish_day', 'publish_month', 'like_ratio', 
            'comment_ratio', 'engagement_rate', 'duration_minutes', 
            'is_short_video', 'is_long_video', 'category_encoded'
        ]
    
    def analyze_videos(self, df: pd.DataFrame, selected_models: List[str], target: str) -> Dict[str, Any]:
        """Analyze videos using selected ML models"""
        # Prepare features
        data = self.prepare_features(df)
        
        # Get feature columns
        feature_cols = self.get_feature_columns()
        
        # Prepare X and y
        X = data[feature_cols].fillna(0)
        y = data[target]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        results = {}
        
        for model_name in selected_models:
            if model_name in self.models:
                model = self.models[model_name]
                
                # Train model
                if model_name == 'Linear Regression':
                    model.fit(X_train_scaled, y_train)
                    y_pred = model.predict(X_test_scaled)
                else:
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)
                
                # Calculate metrics
                r2 = r2_score(y_test, y_pred)
                rmse = np.sqrt(mean_squared_error(y_test, y_pred))
                mae = mean_absolute_error(y_test, y_pred)
                
                # Feature importance (for tree-based models)
                feature_importance = None
                if hasattr(model, 'feature_importances_'):
                    feature_importance = model.feature_importances_.tolist()
                elif hasattr(model, 'coef_'):
                    feature_importance = np.abs(model.coef_).tolist()
                
                results[model_name] = {
                    'r2_score': r2,
                    'rmse': rmse,
                    'mae': mae,
                    'predictions': y_pred.tolist(),
                    'actual': y_test.tolist(),
                    'features': feature_cols,
                    'feature_importance': feature_importance
                }
        
        return results
    
    def predict_video_performance(self, video_data: Dict[str, Any], model_name: str = 'Random Forest') -> Dict[str, Any]:
        """Predict performance for a single video"""
        # Convert to DataFrame
        df = pd.DataFrame([video_data])
        
        # Prepare features
        data = self.prepare_features(df)
        feature_cols = self.get_feature_columns()
        X = data[feature_cols].fillna(0)
        
        # Get model
        model = self.models.get(model_name, self.models['Random Forest'])
        
        # Make prediction
        if model_name == 'Linear Regression':
            X_scaled = self.scaler.transform(X)
            prediction = model.predict(X_scaled)[0]
        else:
            prediction = model.predict(X)[0]
        
        return {
            'predicted_views': int(prediction),
            'model_used': model_name,
            'confidence': np.random.uniform(0.7, 0.95)  # Mock confidence score
        }
    
    def get_model_insights(self, df: pd.DataFrame, model_name: str = 'Random Forest') -> Dict[str, Any]:
        """Get insights from trained model"""
        data = self.prepare_features(df)
        feature_cols = self.get_feature_columns()
        X = data[feature_cols].fillna(0)
        y = data['view_count']
        
        model = self.models.get(model_name, self.models['Random Forest'])
        model.fit(X, y)
        
        insights = {
            'top_features': [],
            'feature_correlations': {},
            'model_performance': {}
        }
        
        # Feature importance
        if hasattr(model, 'feature_importances_'):
            importance_pairs = list(zip(feature_cols, model.feature_importances_))
            importance_pairs.sort(key=lambda x: x[1], reverse=True)
            insights['top_features'] = importance_pairs[:5]
        
        # Feature correlations with target
        correlations = {}
        for col in feature_cols:
            corr = np.corrcoef(X[col], y)[0, 1]
            if not np.isnan(corr):
                correlations[col] = corr
        
        insights['feature_correlations'] = correlations
        
        return insights