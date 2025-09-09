import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
import seaborn as sns
import matplotlib.pyplot as plt

class Visualizations:
    def __init__(self):
        self.color_palette = [
            '#667eea', '#764ba2', '#f093fb', '#f5576c',
            '#4facfe', '#00f2fe', '#43e97b', '#38f9d7'
        ]
        
        # Set default plotly theme
        self.default_layout = {
            'font': {'family': 'Arial, sans-serif', 'size': 12},
            'plot_bgcolor': 'rgba(0,0,0,0)',
            'paper_bgcolor': 'rgba(0,0,0,0)',
            'margin': {'l': 50, 'r': 50, 't': 80, 'b': 50}
        }
    
    def create_views_distribution(self, df: pd.DataFrame) -> go.Figure:
        """Create views distribution histogram"""
        fig = px.histogram(
            df, 
            x='view_count',
            nbins=30,
            title='Distribution of Video Views',
            labels={'view_count': 'View Count', 'count': 'Number of Videos'},
            color_discrete_sequence=[self.color_palette[0]]
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400)
        
        return fig
    
    def create_category_performance(self, df: pd.DataFrame) -> go.Figure:
        """Create category performance bar chart"""
        category_stats = df.groupby('category').agg({
            'view_count': 'mean',
            'like_count': 'mean',
            'comment_count': 'mean'
        }).round(0)
        
        fig = px.bar(
            x=category_stats.index,
            y=category_stats['view_count'],
            title='Average Views by Category',
            labels={'x': 'Category', 'y': 'Average Views'},
            color=category_stats['view_count'],
            color_continuous_scale='Viridis'
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400)
        fig.update_xaxes(tickangle=45)
        
        return fig
    
    def create_engagement_scatter(self, df: pd.DataFrame) -> go.Figure:
        """Create engagement vs views scatter plot"""
        df_plot = df.copy()
        df_plot['engagement_rate'] = (df_plot['like_count'] + df_plot['comment_count']) / df_plot['view_count'] * 100
        
        fig = px.scatter(
            df_plot,
            x='view_count',
            y='engagement_rate',
            size='comment_count',
            color='category',
            hover_data=['title', 'channel_title'],
            title='Engagement Rate vs Views',
            labels={'view_count': 'View Count', 'engagement_rate': 'Engagement Rate (%)'},
            color_discrete_sequence=self.color_palette
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=500)
        
        return fig
    
    def create_time_series(self, df: pd.DataFrame) -> go.Figure:
        """Create time series of video publications"""
        df_time = df.copy()
        df_time['published_date'] = pd.to_datetime(df_time['published_at']).dt.date
        
        time_stats = df_time.groupby('published_date').agg({
            'view_count': ['count', 'sum', 'mean']
        }).round(0)
        
        time_stats.columns = ['video_count', 'total_views', 'avg_views']
        time_stats = time_stats.reset_index()
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Videos Published Over Time', 'Total Views Over Time'),
            vertical_spacing=0.1
        )
        
        fig.add_trace(
            go.Scatter(
                x=time_stats['published_date'],
                y=time_stats['video_count'],
                mode='lines+markers',
                name='Videos Published',
                line=dict(color=self.color_palette[0])
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Scatter(
                x=time_stats['published_date'],
                y=time_stats['total_views'],
                mode='lines+markers',
                name='Total Views',
                line=dict(color=self.color_palette[1])
            ),
            row=2, col=1
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=600, title_text="Video Publishing and Views Timeline")
        
        return fig
    
    def create_duration_analysis(self, df: pd.DataFrame) -> go.Figure:
        """Create duration analysis visualization"""
        df_duration = df.copy()
        df_duration['duration_minutes'] = df_duration['duration_seconds'] / 60
        
        # Create duration bins
        bins = [0, 1, 5, 10, 20, 60, float('inf')]
        labels = ['<1min', '1-5min', '5-10min', '10-20min', '20-60min', '>60min']
        df_duration['duration_category'] = pd.cut(df_duration['duration_minutes'], bins=bins, labels=labels)
        
        duration_stats = df_duration.groupby('duration_category').agg({
            'view_count': ['count', 'mean'],
            'like_count': 'mean',
            'comment_count': 'mean'
        }).round(0)
        
        duration_stats.columns = ['video_count', 'avg_views', 'avg_likes', 'avg_comments']
        duration_stats = duration_stats.reset_index()
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Video Count by Duration', 'Average Performance by Duration')
        )
        
        fig.add_trace(
            go.Bar(
                x=duration_stats['duration_category'],
                y=duration_stats['video_count'],
                name='Video Count',
                marker_color=self.color_palette[0]
            ),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(
                x=duration_stats['duration_category'],
                y=duration_stats['avg_views'],
                name='Avg Views',
                marker_color=self.color_palette[1]
            ),
            row=1, col=2
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400, title_text="Video Duration Analysis")
        
        return fig
    
    def create_correlation_heatmap(self, df: pd.DataFrame) -> go.Figure:
        """Create correlation heatmap"""
        numeric_cols = ['view_count', 'like_count', 'comment_count', 'duration_seconds', 
                       'title_length', 'description_length', 'tags_count']
        
        # Filter columns that exist in the dataframe
        available_cols = [col for col in numeric_cols if col in df.columns]
        
        if len(available_cols) < 2:
            # Return empty figure if not enough numeric columns
            fig = go.Figure()
            fig.add_annotation(text="Not enough numeric columns for correlation analysis", 
                             xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
            return fig
        
        corr_matrix = df[available_cols].corr()
        
        fig = px.imshow(
            corr_matrix,
            text_auto=True,
            aspect="auto",
            title="Feature Correlation Matrix",
            color_continuous_scale='RdBu_r'
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=500)
        
        return fig
    
    def create_channel_performance(self, df: pd.DataFrame, top_n: int = 10) -> go.Figure:
        """Create top channels performance chart"""
        channel_stats = df.groupby('channel_title').agg({
            'view_count': ['count', 'sum', 'mean'],
            'like_count': 'sum',
            'comment_count': 'sum'
        }).round(0)
        
        channel_stats.columns = ['video_count', 'total_views', 'avg_views', 'total_likes', 'total_comments']
        channel_stats = channel_stats.sort_values('total_views', ascending=False).head(top_n)
        channel_stats = channel_stats.reset_index()
        
        fig = px.bar(
            channel_stats,
            x='channel_title',
            y='total_views',
            title=f'Top {top_n} Channels by Total Views',
            labels={'channel_title': 'Channel', 'total_views': 'Total Views'},
            color='total_views',
            color_continuous_scale='Viridis'
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400)
        fig.update_xaxes(tickangle=45)
        
        return fig
    
    def create_model_comparison(self, results: Dict[str, Any]) -> go.Figure:
        """Create model performance comparison chart"""
        models = list(results.keys())
        r2_scores = [results[model]['r2_score'] for model in models]
        rmse_scores = [results[model]['rmse'] for model in models]
        mae_scores = [results[model]['mae'] for model in models]
        
        fig = make_subplots(
            rows=1, cols=3,
            subplot_titles=('R² Score', 'RMSE', 'MAE'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}, {"secondary_y": False}]]
        )
        
        fig.add_trace(
            go.Bar(x=models, y=r2_scores, name='R² Score', marker_color=self.color_palette[0]),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(x=models, y=rmse_scores, name='RMSE', marker_color=self.color_palette[1]),
            row=1, col=2
        )
        
        fig.add_trace(
            go.Bar(x=models, y=mae_scores, name='MAE', marker_color=self.color_palette[2]),
            row=1, col=3
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400, title_text="Model Performance Comparison", showlegend=False)
        
        return fig
    
    def create_feature_importance(self, model_results: Dict[str, Any], model_name: str) -> go.Figure:
        """Create feature importance chart"""
        if 'feature_importance' not in model_results or 'features' not in model_results:
            fig = go.Figure()
            fig.add_annotation(text="Feature importance data not available", 
                             xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
            return fig
        
        features = model_results['features']
        importance = model_results['feature_importance']
        
        # Create DataFrame and sort by importance
        importance_df = pd.DataFrame({
            'feature': features,
            'importance': importance
        }).sort_values('importance', ascending=True)
        
        fig = px.bar(
            importance_df,
            x='importance',
            y='feature',
            orientation='h',
            title=f'{model_name} - Feature Importance',
            labels={'importance': 'Importance', 'feature': 'Feature'},
            color='importance',
            color_continuous_scale='Viridis'
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400)
        
        return fig
    
    def create_prediction_vs_actual(self, model_results: Dict[str, Any], model_name: str) -> go.Figure:
        """Create prediction vs actual scatter plot"""
        if 'predictions' not in model_results or 'actual' not in model_results:
            fig = go.Figure()
            fig.add_annotation(text="Prediction data not available", 
                             xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False)
            return fig
        
        actual = model_results['actual']
        predicted = model_results['predictions']
        
        fig = px.scatter(
            x=actual,
            y=predicted,
            title=f'{model_name} - Predictions vs Actual',
            labels={'x': 'Actual Values', 'y': 'Predicted Values'},
            color_discrete_sequence=[self.color_palette[0]]
        )
        
        # Add perfect prediction line
        min_val = min(min(actual), min(predicted))
        max_val = max(max(actual), max(predicted))
        fig.add_trace(
            go.Scatter(
                x=[min_val, max_val],
                y=[min_val, max_val],
                mode='lines',
                name='Perfect Prediction',
                line=dict(dash='dash', color='red')
            )
        )
        
        fig.update_layout(**self.default_layout)
        fig.update_layout(height=400)
        
        return fig