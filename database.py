"""
Database manager for n8n Workflow Popularity System
"""

import sqlite3
import json
import logging
from datetime import datetime
from typing import List, Dict, Optional, Any
from pathlib import Path

logger = logging.getLogger(__name__)

class DatabaseManager:
    """Manages SQLite database operations for workflow data"""
    
    def __init__(self, db_path: str = 'n8n_workflows.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create workflows table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS workflows (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workflow TEXT NOT NULL,
                platform TEXT NOT NULL,
                country TEXT NOT NULL,
                popularity_metrics TEXT NOT NULL,
                evidence_url TEXT,
                integration_type TEXT,
                tags TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(workflow, platform, country)
            )
        ''')
        
        # Create index for better query performance
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_platform ON workflows(platform)
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_country ON workflows(country)
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_workflow ON workflows(workflow)
        ''')
        
        conn.commit()
        conn.close()
        logger.info(f"Database initialized at {self.db_path}")
    
    def save_workflow(self, workflow_data: Dict[str, Any]) -> bool:
        """Save or update a workflow in the database"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Convert complex fields to JSON
            popularity_metrics = json.dumps(workflow_data.get('popularity_metrics', {}))
            tags = json.dumps(workflow_data.get('tags', []))
            
            # Try to insert or update
            cursor.execute('''
                INSERT OR REPLACE INTO workflows 
                (workflow, platform, country, popularity_metrics, evidence_url, integration_type, tags, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                workflow_data['workflow'],
                workflow_data['platform'],
                workflow_data['country'],
                popularity_metrics,
                workflow_data.get('evidence_url'),
                workflow_data.get('integration_type'),
                tags,
                datetime.utcnow()
            ))
            
            conn.commit()
            conn.close()
            return True
            
        except Exception as e:
            logger.error(f"Error saving workflow: {e}")
            return False
    
    def save_workflows_batch(self, workflows: List[Dict[str, Any]]) -> int:
        """Save multiple workflows in a batch operation"""
        saved_count = 0
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for workflow_data in workflows:
            try:
                popularity_metrics = json.dumps(workflow_data.get('popularity_metrics', {}))
                tags = json.dumps(workflow_data.get('tags', []))
                
                cursor.execute('''
                    INSERT OR REPLACE INTO workflows 
                    (workflow, platform, country, popularity_metrics, evidence_url, integration_type, tags, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    workflow_data['workflow'],
                    workflow_data['platform'],
                    workflow_data['country'],
                    popularity_metrics,
                    workflow_data.get('evidence_url'),
                    workflow_data.get('integration_type'),
                    tags,
                    datetime.utcnow()
                ))
                saved_count += 1
                
            except Exception as e:
                logger.error(f"Error saving workflow {workflow_data.get('workflow', 'unknown')}: {e}")
        
        conn.commit()
        conn.close()
        logger.info(f"Saved {saved_count}/{len(workflows)} workflows in batch")
        return saved_count
    
    def get_workflows(self, 
                     platform: Optional[str] = None,
                     country: Optional[str] = None,
                     search: Optional[str] = None,
                     limit: int = 100,
                     offset: int = 0) -> List[Dict[str, Any]]:
        """Get workflows from database with optional filters"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        query = "SELECT * FROM workflows WHERE 1=1"
        params = []
        
        if platform:
            query += " AND platform = ?"
            params.append(platform)
        
        if country:
            query += " AND country = ?"
            params.append(country)
        
        if search:
            query += " AND (workflow LIKE ? OR tags LIKE ?)"
            search_term = f"%{search}%"
            params.extend([search_term, search_term])
        
        query += " ORDER BY updated_at DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        
        workflows = []
        for row in rows:
            workflow = dict(row)
            # Parse JSON fields
            workflow['popularity_metrics'] = json.loads(workflow['popularity_metrics'])
            workflow['tags'] = json.loads(workflow['tags']) if workflow['tags'] else []
            workflows.append(workflow)
        
        conn.close()
        return workflows
    
    def get_workflow_count(self, 
                          platform: Optional[str] = None,
                          country: Optional[str] = None) -> int:
        """Get total count of workflows with optional filters"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        query = "SELECT COUNT(*) FROM workflows WHERE 1=1"
        params = []
        
        if platform:
            query += " AND platform = ?"
            params.append(platform)
        
        if country:
            query += " AND country = ?"
            params.append(country)
        
        cursor.execute(query, params)
        count = cursor.fetchone()[0]
        
        conn.close()
        return count
    
    def get_platform_statistics(self) -> Dict[str, int]:
        """Get workflow count by platform"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT platform, COUNT(*) as count 
            FROM workflows 
            GROUP BY platform
        ''')
        
        stats = {row[0]: row[1] for row in cursor.fetchall()}
        conn.close()
        return stats
    
    def get_country_statistics(self) -> Dict[str, int]:
        """Get workflow count by country"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT country, COUNT(*) as count 
            FROM workflows 
            GROUP BY country
        ''')
        
        stats = {row[0]: row[1] for row in cursor.fetchall()}
        conn.close()
        return stats
    
    def clear_database(self):
        """Clear all workflows from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM workflows")
        conn.commit()
        conn.close()
        logger.info("Database cleared")
