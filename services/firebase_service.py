import firebase_admin
from firebase_admin import credentials, firestore, auth
import json
import os
from datetime import datetime
from typing import Dict, List, Any, Optional

class FirebaseService:
    def __init__(self):
        self.db = None
        self.initialize_firebase()
    
    def initialize_firebase(self):
        """Initialize Firebase Admin SDK"""
        try:
            # Check if Firebase is already initialized
            if not firebase_admin._apps:
                # Load service account key from environment or file
                service_account_path = os.getenv('FIREBASE_SERVICE_ACCOUNT_PATH')
                
                if service_account_path and os.path.exists(service_account_path):
                    cred = credentials.Certificate(service_account_path)
                    firebase_admin.initialize_app(cred)
                else:
                    # For demo purposes, create a mock initialization
                    print("Firebase service account not found. Using mock data.")
                    return
            
            self.db = firestore.client()
            print("Firebase initialized successfully!")
            
        except Exception as e:
            print(f"Error initializing Firebase: {e}")
            self.db = None
    
    def save_analysis_result(self, user_id: str, analysis_data: Dict[str, Any]) -> bool:
        """Save analysis results to Firestore"""
        try:
            if not self.db:
                return self._mock_save_operation()
            
            doc_ref = self.db.collection('analysis_results').document()
            analysis_data.update({
                'user_id': user_id,
                'created_at': datetime.now(),
                'analysis_id': doc_ref.id
            })
            
            doc_ref.set(analysis_data)
            return True
            
        except Exception as e:
            print(f"Error saving analysis result: {e}")
            return False
    
    def get_user_analyses(self, user_id: str) -> List[Dict[str, Any]]:
        """Get all analyses for a specific user"""
        try:
            if not self.db:
                return self._mock_get_analyses()
            
            analyses = []
            docs = self.db.collection('analysis_results')\
                         .where('user_id', '==', user_id)\
                         .order_by('created_at', direction=firestore.Query.DESCENDING)\
                         .stream()
            
            for doc in docs:
                analysis = doc.to_dict()
                analysis['id'] = doc.id
                analyses.append(analysis)
            
            return analyses
            
        except Exception as e:
            print(f"Error getting user analyses: {e}")
            return []
    
    def save_trending_data(self, region: str, videos_data: List[Dict[str, Any]]) -> bool:
        """Save trending videos data to Firestore"""
        try:
            if not self.db:
                return self._mock_save_operation()
            
            doc_ref = self.db.collection('trending_data').document()
            trending_data = {
                'region': region,
                'videos': videos_data,
                'fetched_at': datetime.now(),
                'video_count': len(videos_data)
            }
            
            doc_ref.set(trending_data)
            return True
            
        except Exception as e:
            print(f"Error saving trending data: {e}")
            return False
    
    def get_trending_data(self, region: str = None, limit: int = 10) -> List[Dict[str, Any]]:
        """Get trending data from Firestore"""
        try:
            if not self.db:
                return self._mock_get_trending_data()
            
            query = self.db.collection('trending_data')
            
            if region:
                query = query.where('region', '==', region)
            
            query = query.order_by('fetched_at', direction=firestore.Query.DESCENDING)\
                         .limit(limit)
            
            trending_data = []
            for doc in query.stream():
                data = doc.to_dict()
                data['id'] = doc.id
                trending_data.append(data)
            
            return trending_data
            
        except Exception as e:
            print(f"Error getting trending data: {e}")
            return []
    
    def save_user_preferences(self, user_id: str, preferences: Dict[str, Any]) -> bool:
        """Save user preferences"""
        try:
            if not self.db:
                return self._mock_save_operation()
            
            doc_ref = self.db.collection('user_preferences').document(user_id)
            preferences.update({
                'updated_at': datetime.now()
            })
            
            doc_ref.set(preferences, merge=True)
            return True
            
        except Exception as e:
            print(f"Error saving user preferences: {e}")
            return False
    
    def get_user_preferences(self, user_id: str) -> Dict[str, Any]:
        """Get user preferences"""
        try:
            if not self.db:
                return self._mock_get_preferences()
            
            doc_ref = self.db.collection('user_preferences').document(user_id)
            doc = doc_ref.get()
            
            if doc.exists:
                return doc.to_dict()
            else:
                return {}
                
        except Exception as e:
            print(f"Error getting user preferences: {e}")
            return {}
    
    def delete_analysis(self, analysis_id: str, user_id: str) -> bool:
        """Delete a specific analysis"""
        try:
            if not self.db:
                return self._mock_save_operation()
            
            # Verify ownership before deletion
            doc_ref = self.db.collection('analysis_results').document(analysis_id)
            doc = doc_ref.get()
            
            if doc.exists and doc.to_dict().get('user_id') == user_id:
                doc_ref.delete()
                return True
            else:
                return False
                
        except Exception as e:
            print(f"Error deleting analysis: {e}")
            return False
    
    # Mock methods for demo purposes
    def _mock_save_operation(self) -> bool:
        """Mock save operation for demo"""
        return True
    
    def _mock_get_analyses(self) -> List[Dict[str, Any]]:
        """Mock get analyses for demo"""
        return [
            {
                'id': 'mock_analysis_1',
                'created_at': datetime.now(),
                'model_results': {'Linear Regression': {'r2_score': 0.75}},
                'video_count': 25
            }
        ]
    
    def _mock_get_trending_data(self) -> List[Dict[str, Any]]:
        """Mock get trending data for demo"""
        return [
            {
                'id': 'mock_trending_1',
                'region': 'US',
                'fetched_at': datetime.now(),
                'video_count': 50
            }
        ]
    
    def _mock_get_preferences(self) -> Dict[str, Any]:
        """Mock get preferences for demo"""
        return {
            'default_region': 'US',
            'preferred_models': ['Random Forest', 'XGBoost'],
            'max_videos': 25
        }