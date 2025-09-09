# YouTube Trending Videos Analysis ML Platform

A comprehensive Streamlit application for analyzing YouTube trending videos using machine learning models including Linear Regression, Random Forest, and XGBoost.

## Features

- **YouTube API Integration**: Fetch real-time trending videos data
- **Machine Learning Models**: 
  - Linear Regression
  - Random Forest Regressor
  - XGBoost Regressor
- **Firebase Integration**: Data storage and user authentication
- **Interactive Visualizations**: Charts and graphs for data analysis
- **User Authentication**: Secure login and registration system
- **Tabbed Interface**: Easy navigation between different analysis views
- **Data Export**: Download processed data and analysis results

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd youtube-ml-analysis
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
```

Edit `.env` file with your API keys:
- `YOUTUBE_API_KEY`: Your YouTube Data API v3 key
- `FIREBASE_SERVICE_ACCOUNT_PATH`: Path to your Firebase service account JSON file

## Getting API Keys

### YouTube API Key
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable YouTube Data API v3
4. Create credentials (API Key)
5. Copy the API key to your `.env` file

### Firebase Setup
1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project
3. Enable Firestore Database
4. Enable Authentication
5. Generate service account key
6. Download the JSON file and update the path in `.env`

## Usage

1. **Run the application**
```bash
streamlit run app.py
```

2. **Access the application**
Open your browser and go to `http://localhost:8501`

3. **Login/Register**
Create an account or login with existing credentials

4. **Fetch Data**
Use the sidebar to fetch trending videos data from YouTube

5. **Analyze Data**
Navigate through different tabs to:
- View dashboard analytics
- Run ML analysis
- Explore visualizations
- Browse raw data
- Compare model performance

## Project Structure

```
youtube-ml-analysis/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # Project documentation
├── services/             # Core services
│   ├── __init__.py
│   ├── youtube_api.py    # YouTube API integration
│   ├── ml_models.py      # Machine learning models
│   └── firebase_service.py # Firebase integration
└── utils/                # Utility functions
    ├── __init__.py
    ├── data_processor.py # Data processing utilities
    └── visualizations.py # Visualization functions
```

## Machine Learning Models

### Linear Regression
- Simple linear model for baseline predictions
- Good for understanding feature relationships
- Fast training and prediction

### Random Forest
- Ensemble method with multiple decision trees
- Handles non-linear relationships
- Provides feature importance scores

### XGBoost
- Gradient boosting algorithm
- High performance and accuracy
- Advanced regularization techniques

## Features Analyzed

- **Video Metrics**: Views, likes, comments, duration
- **Text Features**: Title length, description length, tags count
- **Time Features**: Publish hour, day of week, time since publication
- **Engagement**: Like rate, comment rate, engagement rate
- **Category**: Video category performance

## Visualizations

- Views distribution histogram
- Category performance bar charts
- Engagement vs views scatter plots
- Time series analysis
- Correlation heatmaps
- Model performance comparisons
- Feature importance charts

## Data Storage

The application uses Firebase Firestore to store:
- User analysis results
- Trending videos data
- User preferences
- Model performance metrics

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the example configurations

## Disclaimer

This application is for educational and research purposes. Make sure to comply with YouTube's Terms of Service and API usage policies when using real data.