import { YouTubeVideo } from '../types';

const YOUTUBE_API_KEY = import.meta.env.VITE_YOUTUBE_API_KEY || 'demo-key';
const YOUTUBE_API_BASE_URL = 'https://www.googleapis.com/youtube/v3';

export class YouTubeAPI {
  private apiKey: string;

  constructor(apiKey?: string) {
    this.apiKey = apiKey || YOUTUBE_API_KEY;
  }

  async getTrendingVideos(regionCode: string = 'US', maxResults: number = 50): Promise<YouTubeVideo[]> {
    try {
      // For demo purposes, return mock data since we need a real API key
      return this.getMockTrendingVideos();
    } catch (error) {
      console.error('Error fetching trending videos:', error);
      return this.getMockTrendingVideos();
    }
  }

  async getVideoDetails(videoIds: string[]): Promise<YouTubeVideo[]> {
    try {
      // For demo purposes, return mock data
      return this.getMockTrendingVideos();
    } catch (error) {
      console.error('Error fetching video details:', error);
      return [];
    }
  }

  private getMockTrendingVideos(): YouTubeVideo[] {
    return [
      {
        id: 'dQw4w9WgXcQ',
        title: 'Amazing Tech Review - Latest Smartphone Features',
        channelTitle: 'TechReviewer Pro',
        publishedAt: '2024-01-15T10:30:00Z',
        viewCount: 2500000,
        likeCount: 125000,
        commentCount: 8500,
        duration: 'PT12M34S',
        categoryId: '28',
        tags: ['tech', 'smartphone', 'review', 'gadgets'],
        description: 'In-depth review of the latest smartphone technology and features.',
        thumbnailUrl: 'https://images.pexels.com/photos/404280/pexels-photo-404280.jpeg?auto=compress&cs=tinysrgb&w=480&h=360'
      },
      {
        id: 'abc123xyz',
        title: 'Cooking Masterclass: Perfect Pasta in 15 Minutes',
        channelTitle: 'Chef\'s Kitchen',
        publishedAt: '2024-01-14T15:45:00Z',
        viewCount: 1800000,
        likeCount: 95000,
        commentCount: 12000,
        duration: 'PT15M22S',
        categoryId: '26',
        tags: ['cooking', 'pasta', 'recipe', 'food'],
        description: 'Learn how to make restaurant-quality pasta at home in just 15 minutes.',
        thumbnailUrl: 'https://images.pexels.com/photos/1279330/pexels-photo-1279330.jpeg?auto=compress&cs=tinysrgb&w=480&h=360'
      },
      {
        id: 'def456ghi',
        title: 'Epic Gaming Moments - Best Plays Compilation',
        channelTitle: 'GameMaster',
        publishedAt: '2024-01-13T20:15:00Z',
        viewCount: 3200000,
        likeCount: 180000,
        commentCount: 15000,
        duration: 'PT8M45S',
        categoryId: '20',
        tags: ['gaming', 'compilation', 'highlights', 'esports'],
        description: 'The most incredible gaming moments and plays from this week.',
        thumbnailUrl: 'https://images.pexels.com/photos/442576/pexels-photo-442576.jpeg?auto=compress&cs=tinysrgb&w=480&h=360'
      },
      {
        id: 'jkl789mno',
        title: 'Travel Vlog: Hidden Gems in Tokyo',
        channelTitle: 'Wanderlust Adventures',
        publishedAt: '2024-01-12T08:20:00Z',
        viewCount: 1500000,
        likeCount: 85000,
        commentCount: 6500,
        duration: 'PT18M12S',
        categoryId: '19',
        tags: ['travel', 'tokyo', 'japan', 'vlog'],
        description: 'Discovering the most beautiful hidden spots in Tokyo that tourists never see.',
        thumbnailUrl: 'https://images.pexels.com/photos/2506923/pexels-photo-2506923.jpeg?auto=compress&cs=tinysrgb&w=480&h=360'
      },
      {
        id: 'pqr012stu',
        title: 'Fitness Challenge: 30-Day Transformation',
        channelTitle: 'FitLife Coach',
        publishedAt: '2024-01-11T06:00:00Z',
        viewCount: 2100000,
        likeCount: 110000,
        commentCount: 9800,
        duration: 'PT22M30S',
        categoryId: '17',
        tags: ['fitness', 'workout', 'transformation', 'health'],
        description: 'Complete 30-day fitness transformation program with daily workouts.',
        thumbnailUrl: 'https://images.pexels.com/photos/416778/pexels-photo-416778.jpeg?auto=compress&cs=tinysrgb&w=480&h=360'
      }
    ];
  }

  parseDuration(duration: string): number {
    const match = duration.match(/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/);
    if (!match) return 0;
    
    const hours = parseInt(match[1] || '0');
    const minutes = parseInt(match[2] || '0');
    const seconds = parseInt(match[3] || '0');
    
    return hours * 3600 + minutes * 60 + seconds;
  }
}

export const youtubeAPI = new YouTubeAPI();