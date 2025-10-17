"""
Configuration settings for n8n Workflow Popularity System
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Application settings"""
    
    # API Keys
    YOUTUBE_API_KEY = os.getenv('YOUTUBE_API_KEY', '')
    DISCOURSE_API_KEY = os.getenv('DISCOURSE_API_KEY', '')
    DISCOURSE_API_USERNAME = os.getenv('DISCOURSE_API_USERNAME', '')
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///n8n_workflows.db')
    
    # API Settings
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 8080))
    
    # Data Settings
    TARGET_WORKFLOW_COUNT = int(os.getenv('TARGET_WORKFLOW_COUNT', 20000))
    USE_SAMPLE_DATA = os.getenv('USE_SAMPLE_DATA', 'false').lower() == 'true'
    
    # Cache Settings
    CACHE_DURATION_HOURS = int(os.getenv('CACHE_DURATION_HOURS', 1))
    
    # n8n Forum Settings
    N8N_FORUM_URL = 'https://community.n8n.io'
    
    # Countries for segmentation
    SUPPORTED_COUNTRIES = ['US', 'IN', 'Global']
    
    # Platform names
    PLATFORMS = {
        'youtube': 'YouTube',
        'forum': 'n8n Forum',
        'google': 'Google Trends'
    }
    
    # Data directory
    DATA_DIR = Path('data')
    DATA_DIR.mkdir(exist_ok=True, parents=True)

settings = Settings()
