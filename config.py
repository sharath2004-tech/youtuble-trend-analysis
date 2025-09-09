import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # YouTube API Configuration
    YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY')
    YOUTUBE_API_SERVICE_NAME = 'youtube'
    YOUTUBE_API_VERSION = 'v3'
    
    # Firebase Configuration
    FIREBASE_SERVICE_ACCOUNT_PATH = os.getenv('FIREBASE_SERVICE_ACCOUNT_PATH')
    
    # Streamlit Configuration
    STREAMLIT_SERVER_PORT = int(os.getenv('STREAMLIT_SERVER_PORT', 8501))
    STREAMLIT_SERVER_ADDRESS = os.getenv('STREAMLIT_SERVER_ADDRESS', 'localhost')
    
    # ML Model Configuration
    RANDOM_STATE = 42
    TEST_SIZE = 0.2
    
    # Data Configuration
    DEFAULT_REGION = 'US'
    DEFAULT_MAX_RESULTS = 50
    MAX_VIDEOS_LIMIT = 200
    
    # UI Configuration
    PAGE_TITLE = "YouTube Trending Analysis ML Platform"
    PAGE_ICON = "📊"
    LAYOUT = "wide"
    
    # Color Palette
    COLOR_PALETTE = [
        '#667eea', '#764ba2', '#f093fb', '#f5576c',
        '#4facfe', '#00f2fe', '#43e97b', '#38f9d7'
    ]
    
    # Feature Columns for ML
    FEATURE_COLUMNS = [
        'duration_seconds', 'title_length', 'description_length', 'tags_count',
        'publish_hour', 'publish_day', 'publish_month', 'like_ratio', 
        'comment_ratio', 'engagement_rate', 'duration_minutes', 
        'is_short_video', 'is_long_video', 'category_encoded'
    ]
    
    # Category Mapping
    CATEGORY_MAPPING = {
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
    
    @classmethod
    def validate_config(cls):
        """Validate configuration settings"""
        warnings = []
        
        if not cls.YOUTUBE_API_KEY:
            warnings.append("YouTube API key not found. Using mock data.")
        
        if not cls.FIREBASE_SERVICE_ACCOUNT_PATH:
            warnings.append("Firebase service account path not found. Using mock data.")
        
        return warnings