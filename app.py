import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt
from streamlit_option_menu import option_menu
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import custom modules
from services.youtube_api import YouTubeAPI
from services.ml_models import MLModels
from services.firebase_service import FirebaseService
from utils.data_processor import DataProcessor
from utils.visualizations import Visualizations

# Page configuration
st.set_page_config(
    page_title="YouTube Trending Analysis ML Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
    
    .prediction-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding-left: 20px;
        padding-right: 20px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px 10px 0 0;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

class YouTubeMLApp:
    def __init__(self):
        self.youtube_api = YouTubeAPI()
        self.ml_models = MLModels()
        self.firebase_service = FirebaseService()
        self.data_processor = DataProcessor()
        self.visualizations = Visualizations()
        
        # Initialize session state
        if 'authenticated' not in st.session_state:
            st.session_state.authenticated = False
        if 'user_data' not in st.session_state:
            st.session_state.user_data = None
        if 'trending_data' not in st.session_state:
            st.session_state.trending_data = None
        if 'analysis_results' not in st.session_state:
            st.session_state.analysis_results = None

    def run(self):
        if not st.session_state.authenticated:
            self.show_auth_page()
        else:
            self.show_main_app()

    def show_auth_page(self):
        st.markdown("""
        <div class="main-header">
            <h1>🎥 YouTube Trending Analysis ML Platform</h1>
            <p>Advanced Machine Learning Analytics for YouTube Trending Videos</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            auth_tab = st.selectbox("Choose Action", ["Login", "Register"])
            
            if auth_tab == "Login":
                self.show_login_form()
            else:
                self.show_register_form()

    def show_login_form(self):
        st.subheader("🔐 Login to Your Account")
        
        with st.form("login_form"):
            email = st.text_input("Email Address", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            
            if st.form_submit_button("Login", width='stretch'):
                if self.authenticate_user(email, password):
                    st.session_state.authenticated = True
                    st.session_state.user_data = {"email": email}
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error("Invalid credentials. Please try again.")

    def show_register_form(self):
        st.subheader("📝 Create New Account")
        
        with st.form("register_form"):
            name = st.text_input("Full Name", placeholder="Enter your full name")
            email = st.text_input("Email Address", placeholder="Enter your email")
            password = st.text_input("Password", type="password", placeholder="Create a password")
            confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
            
            if st.form_submit_button("Create Account", width='stretch'):
                if password != confirm_password:
                    st.error("Passwords do not match!")
                elif len(password) < 6:
                    st.error("Password must be at least 6 characters long!")
                else:
                    if self.register_user(name, email, password):
                        st.success("Account created successfully! Please login.")
                    else:
                        st.error("Registration failed. Please try again.")

    def authenticate_user(self, email, password):
        # Mock authentication - replace with Firebase Auth
        return email and password and len(password) >= 6

    def register_user(self, name, email, password):
        # Mock registration - replace with Firebase Auth
        return name and email and password and len(password) >= 6

    def show_main_app(self):
        # Header
        st.markdown("""
        <div class="main-header">
            <h1>🎥 YouTube Trending Analysis ML Platform</h1>
            <p>Advanced Machine Learning Analytics for YouTube Trending Videos</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Sidebar
        with st.sidebar:
            st.image("https://images.pexels.com/photos/1591056/pexels-photo-1591056.jpeg?auto=compress&cs=tinysrgb&w=300&h=200", width=280)
            
            st.markdown("### 👤 User Profile")
            st.write(f"**Email:** {st.session_state.user_data['email']}")
            
            if st.button("🚪 Logout", width='stretch'):
                st.session_state.authenticated = False
                st.session_state.user_data = None
                st.rerun()
            
            st.markdown("---")
            
            # Data Controls
            st.markdown("### 🎛️ Data Controls")
            region = st.selectbox("Region", ["US", "GB", "CA", "AU", "IN", "DE", "FR", "JP"])
            max_results = st.slider("Max Videos", 10, 50, 25)
            
            if st.button("🔄 Fetch Trending Data", width='stretch'):
                with st.spinner("Fetching trending videos..."):
                    st.session_state.trending_data = self.youtube_api.get_trending_videos(region, max_results)
                    st.success(f"Fetched {len(st.session_state.trending_data)} videos!")

        # Main content tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📊 Dashboard", 
            "🤖 ML Analysis", 
            "📈 Visualizations", 
            "📋 Data Explorer", 
            "⚙️ Model Comparison"
        ])
        
        with tab1:
            self.show_dashboard()
        
        with tab2:
            self.show_ml_analysis()
        
        with tab3:
            self.show_visualizations()
        
        with tab4:
            self.show_data_explorer()
        
        with tab5:
            self.show_model_comparison()

    def show_dashboard(self):
        st.header("📊 Analytics Dashboard")
        
        if st.session_state.trending_data is None:
            st.info("👈 Please fetch trending data from the sidebar to view analytics.")
            return
        
        df = pd.DataFrame(st.session_state.trending_data)
        
        # Key Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_videos = len(df)
            st.metric("Total Videos", total_videos)
        
        with col2:
            avg_views = df['view_count'].mean()
            st.metric("Avg Views", f"{avg_views:,.0f}")
        
        with col3:
            total_engagement = (df['like_count'] + df['comment_count']).sum()
            st.metric("Total Engagement", f"{total_engagement:,.0f}")
        
        with col4:
            avg_duration = df['duration_seconds'].mean() / 60
            st.metric("Avg Duration", f"{avg_duration:.1f} min")
        
        st.markdown("---")
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Views Distribution")
            fig = px.histogram(df, x='view_count', nbins=20, 
                             title="Distribution of Video Views")
            fig.update_layout(height=400)
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            st.subheader("🏷️ Category Performance")
            category_stats = df.groupby('category')['view_count'].mean().sort_values(ascending=False)
            fig = px.bar(x=category_stats.index, y=category_stats.values,
                        title="Average Views by Category")
            fig.update_layout(height=400)
            st.plotly_chart(fig, width='stretch')

    def show_ml_analysis(self):
        st.header("🤖 Machine Learning Analysis")
        
        if st.session_state.trending_data is None:
            st.info("👈 Please fetch trending data from the sidebar to perform ML analysis.")
            return
        
        df = pd.DataFrame(st.session_state.trending_data)
        
        # Model Selection
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Model Configuration")
            selected_models = st.multiselect(
                "Select ML Models",
                ["Linear Regression", "Random Forest", "XGBoost"],
                default=["Linear Regression", "Random Forest", "XGBoost"]
            )
            
            target_variable = st.selectbox(
                "Target Variable",
                ["view_count", "like_count", "comment_count"]
            )
            
            if st.button("🚀 Run Analysis", width='stretch'):
                with st.spinner("Running ML analysis..."):
                    results = self.ml_models.analyze_videos(df, selected_models, target_variable)
                    st.session_state.analysis_results = results
                    st.success("Analysis completed!")
        
        with col2:
            if st.session_state.analysis_results:
                st.subheader("📊 Model Performance")
                results = st.session_state.analysis_results
                
                # Performance metrics
                metrics_df = pd.DataFrame({
                    'Model': list(results.keys()),
                    'R² Score': [results[model]['r2_score'] for model in results.keys()],
                    'RMSE': [results[model]['rmse'] for model in results.keys()],
                    'MAE': [results[model]['mae'] for model in results.keys()]
                })
                
                st.dataframe(metrics_df, width='stretch')
                # Best model highlight
                if metrics_df['R² Score'].notna().any():
                    best_model_idx = metrics_df['R² Score'].idxmax()
                    best_model = metrics_df.loc[best_model_idx, 'Model']
                    st.success(f"🏆 Best performing model: **{best_model}**")
                else:
                    st.info("No valid model results to display.")

    def show_visualizations(self):
        st.header("📈 Data Visualizations")
        
        if st.session_state.trending_data is None:
            st.info("👈 Please fetch trending data from the sidebar to view visualizations.")
            return
        
        df = pd.DataFrame(st.session_state.trending_data)
        
        # Visualization options
        viz_type = st.selectbox(
            "Select Visualization Type",
            ["Correlation Heatmap", "Engagement Analysis", "Trending Timeline", "Channel Performance"]
        )
        
        if viz_type == "Correlation Heatmap":
            st.subheader("🔥 Feature Correlation Heatmap")
            numeric_cols = ['view_count', 'like_count', 'comment_count', 'duration_seconds']
            corr_matrix = df[numeric_cols].corr()
            
            fig = px.imshow(corr_matrix, 
                           text_auto=True, 
                           aspect="auto",
                           title="Feature Correlation Matrix")
            st.plotly_chart(fig, width='stretch')
        
        elif viz_type == "Engagement Analysis":
            st.subheader("💬 Engagement Analysis")
            df['engagement_rate'] = (df['like_count'] + df['comment_count']) / df['view_count'] * 100
            
            fig = px.scatter(df, x='view_count', y='engagement_rate',
                           size='comment_count', color='category',
                           title="Engagement Rate vs Views",
                           hover_data=['title'])
            st.plotly_chart(fig, width='stretch')
        
        elif viz_type == "Trending Timeline":
            st.subheader("⏰ Trending Timeline")
            df['published_date'] = pd.to_datetime(df['published_at'])
            timeline_data = df.groupby(df['published_date'].dt.date)['view_count'].sum().reset_index()
            
            fig = px.line(timeline_data, x='published_date', y='view_count',
                         title="Views Over Time")
            st.plotly_chart(fig, width='stretch')
        
        elif viz_type == "Channel Performance":
            st.subheader("📺 Top Performing Channels")
            channel_stats = df.groupby('channel_title').agg({
                'view_count': 'sum',
                'like_count': 'sum',
                'comment_count': 'sum'
            }).sort_values('view_count', ascending=False).head(10)
            
            fig = px.bar(channel_stats, x=channel_stats.index, y='view_count',
                        title="Top 10 Channels by Total Views")
            fig.update_xaxes(tickangle=45)
            st.plotly_chart(fig, width='stretch')

    def show_data_explorer(self):
        st.header("📋 Data Explorer")
        
        if st.session_state.trending_data is None:
            st.info("👈 Please fetch trending data from the sidebar to explore data.")
            return
        
        df = pd.DataFrame(st.session_state.trending_data)
        
        # Data overview
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("📊 Dataset Overview")
            st.dataframe(df, width='stretch', height=400)
        
        with col2:
            st.subheader("📈 Dataset Statistics")
            st.write(f"**Total Videos:** {len(df)}")
            st.write(f"**Columns:** {len(df.columns)}")
            st.write(f"**Date Range:** {df['published_at'].min()} to {df['published_at'].max()}")
            
            # Download button
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"youtube_trending_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                width='stretch'
            )
        
        # Detailed statistics
        st.subheader("📊 Detailed Statistics")
        if 'df' in locals() and not df.empty:
            st.dataframe(df.describe(), width='stretch')
        else:
            st.info("No data available to show statistics.")

    def show_model_comparison(self):
        st.header("⚙️ Model Comparison")
        
        if st.session_state.analysis_results is None:
            st.info("👈 Please run ML analysis first to compare models.")
            return
        
        results = st.session_state.analysis_results
        
        # Performance comparison chart
        st.subheader("📊 Model Performance Comparison")
        
        models = list(results.keys())
        r2_scores = [results[model]['r2_score'] for model in models]
        rmse_scores = [results[model]['rmse'] for model in models]
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('R² Score (Higher is Better)', 'RMSE (Lower is Better)')
        )
        
        fig.add_trace(
            go.Bar(x=models, y=r2_scores, name='R² Score', marker_color='lightblue'),
            row=1, col=1
        )
        
        fig.add_trace(
            go.Bar(x=models, y=rmse_scores, name='RMSE', marker_color='lightcoral'),
            row=1, col=2
        )
        
        fig.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig, width='stretch')
        # Feature importance (if available)
        st.subheader("🎯 Feature Importance")
        for model_name in models:
            if 'feature_importance' in results[model_name]:
                st.write(f"**{model_name}**")
                importance_df = pd.DataFrame({
                    'Feature': results[model_name]['features'],
                    'Importance': results[model_name]['feature_importance']
                }).sort_values('Importance', ascending=False)
                fig = px.bar(importance_df, x='Importance', y='Feature',
                           orientation='h', title=f"{model_name} - Feature Importance")
                st.plotly_chart(fig, width='stretch')

if __name__ == "__main__":
    app = YouTubeMLApp()
    app.run()