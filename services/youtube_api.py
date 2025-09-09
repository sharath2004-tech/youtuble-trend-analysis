import os
import requests
from googleapiclient.discovery import build
from datetime import datetime
import pandas as pd
from typing import List, Dict, Any

class YouTubeAPI:
    def __init__(self):
        self.api_key = os.getenv('YOUTUBE_API_KEY')
        self.youtube = None
        if self.api_key:
            self.youtube = build('youtube', 'v3', developerKey=self.api_key)
    
    def get_trending_videos(self, region_code: str = 'US', max_results: int = 50) -> List[Dict[str, Any]]:
        """Fetch trending videos from YouTube API"""
        try:
            if not self.youtube:
                return self._get_mock_data()
            
            # Get trending videos
            request = self.youtube.videos().list(
                part='snippet,statistics,contentDetails',
                chart='mostPopular',
                regionCode=region_code,
                maxResults=max_results
            )
            response = request.execute()
            
            videos = []
            for item in response['items']:
                video_data = self._parse_video_data(item)
                videos.append(video_data)
            
            return videos
        
        except Exception as e:
            print(f"Error fetching trending videos: {e}")
            return self._get_mock_data()
    
    def _parse_video_data(self, item: Dict) -> Dict[str, Any]:
        """Parse video data from YouTube API response"""
        snippet = item['snippet']
        statistics = item['statistics']
        content_details = item['contentDetails']
        
        return {
            'video_id': item['id'],
            'title': snippet['title'],
            'channel_title': snippet['channelTitle'],
            'published_at': snippet['publishedAt'],
            'description': snippet.get('description', ''),
            'category': snippet.get('categoryId', 'Unknown'),
            'view_count': int(statistics.get('viewCount', 0)),
            'like_count': int(statistics.get('likeCount', 0)),
            'comment_count': int(statistics.get('commentCount', 0)),
            'duration': content_details['duration'],
            'duration_seconds': self._parse_duration(content_details['duration']),
            'tags': snippet.get('tags', []),
            'thumbnail_url': snippet['thumbnails']['high']['url']
        }
    
    def _parse_duration(self, duration: str) -> int:
        """Parse ISO 8601 duration to seconds"""
        import re
        pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
        match = re.match(pattern, duration)
        if not match:
            return 0
        
        hours = int(match.group(1) or 0)
        minutes = int(match.group(2) or 0)
        seconds = int(match.group(3) or 0)
        
        return hours * 3600 + minutes * 60 + seconds
    
    def _get_mock_data(self) -> List[Dict[str, Any]]:
        """Return mock data for demonstration"""
        return [
            {
                'video_id': 'dQw4w9WgXcQ',
                'title': 'Amazing Tech Review - Latest Smartphone Features',
                'channel_title': 'TechReviewer Pro',
                'published_at': '2024-01-15T10:30:00Z',
                'description': 'In-depth review of the latest smartphone technology and features.',
                'category': 'Science & Technology',
                'view_count': 2500000,
                'like_count': 125000,
                'comment_count': 8500,
                'duration': 'PT12M34S',
                'duration_seconds': 754,
                'tags': ['tech', 'smartphone', 'review', 'gadgets'],
                'thumbnail_url': 'https://images.pexels.com/photos/404280/pexels-photo-404280.jpeg'
            },
            {
                'video_id': 'abc123xyz',
                'title': 'Cooking Masterclass: Perfect Pasta in 15 Minutes',
                'channel_title': 'Chef\'s Kitchen',
                'published_at': '2024-01-14T15:45:00Z',
                'description': 'Learn how to make restaurant-quality pasta at home in just 15 minutes.',
                'category': 'Howto & Style',
                'view_count': 1800000,
                'like_count': 95000,
                'comment_count': 12000,
                'duration': 'PT15M22S',
                'duration_seconds': 922,
                'tags': ['cooking', 'pasta', 'recipe', 'food'],
                'thumbnail_url': 'https://images.pexels.com/photos/1279330/pexels-photo-1279330.jpeg'
            },
            {
                'video_id': 'def456ghi',
                'title': 'Epic Gaming Moments - Best Plays Compilation',
                'channel_title': 'GameMaster',
                'published_at': '2024-01-13T20:15:00Z',
                'description': 'The most incredible gaming moments and plays from this week.',
                'category': 'Gaming',
                'view_count': 3200000,
                'like_count': 180000,
                'comment_count': 15000,
                'duration': 'PT8M45S',
                'duration_seconds': 525,
                'tags': ['gaming', 'compilation', 'highlights', 'esports'],
                'thumbnail_url': 'https://images.pexels.com/photos/442576/pexels-photo-442576.jpeg'
            },
            {
                'video_id': 'jkl789mno',
                'title': 'Travel Vlog: Hidden Gems in Tokyo',
                'channel_title': 'Wanderlust Adventures',
                'published_at': '2024-01-12T08:20:00Z',
                'description': 'Discovering the most beautiful hidden spots in Tokyo that tourists never see.',
                'category': 'Travel & Events',
                'view_count': 1500000,
                'like_count': 85000,
                'comment_count': 6500,
                'duration': 'PT18M12S',
                'duration_seconds': 1092,
                'tags': ['travel', 'tokyo', 'japan', 'vlog'],
                'thumbnail_url': 'https://images.pexels.com/photos/2506923/pexels-photo-2506923.jpeg'
            },
            {
                'video_id': 'pqr012stu',
                'title': 'Fitness Challenge: 30-Day Transformation',
                'channel_title': 'FitLife Coach',
                'published_at': '2024-01-11T06:00:00Z',
                'description': 'Complete 30-day fitness transformation program with daily workouts.',
                'category': 'Sports',
                'view_count': 2100000,
                'like_count': 110000,
                'comment_count': 9800,
                'duration': 'PT22M30S',
                'duration_seconds': 1350,
                'tags': ['fitness', 'workout', 'transformation', 'health'],
                'thumbnail_url': 'https://images.pexels.com/photos/416778/pexels-photo-416778.jpeg'
            }
        ]