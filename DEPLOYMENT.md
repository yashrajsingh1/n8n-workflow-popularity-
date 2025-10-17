# Deployment Guide - n8n Workflow Popularity System

## 🚀 Quick Deployment (1 Command)

### For Evaluators/Reviewers
```bash
# Clone and run immediately
git clone <repository-url>
cd n8n-workflow-popularity
python start.py
```

**Dashboard will open automatically at**: `http://localhost:8080`

## 📋 System Requirements

### Minimum Requirements
- **Python**: 3.8 or higher
- **RAM**: 512MB available
- **Storage**: 100MB free space
- **Network**: Internet connection for API data

### Recommended Requirements
- **Python**: 3.9+
- **RAM**: 1GB available
- **Storage**: 500MB free space
- **OS**: Windows 10+, macOS 10.15+, Ubuntu 18.04+

## 🔧 Installation Methods

### Method 1: Automatic Setup (Recommended)
```bash
# Windows
python start.py

# This will:
# 1. Check dependencies
# 2. Install missing packages
# 3. Start the server
# 4. Open dashboard in browser
```

### Method 2: Manual Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Start server
python main.py

# Open browser manually
# Navigate to: http://localhost:8080
```

### Method 3: Virtual Environment (Production)
```bash
# Create virtual environment
python -m venv venv

# Activate environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start application
python main.py
```

## 🌐 Production Deployment

### Local Production Server
```bash
# Set environment variables
export HOST=0.0.0.0
export PORT=8080

# Start with production server
python main.py
```

### Docker Deployment
```bash
# Build image
docker build -t n8n-workflow-popularity .

# Run container
docker run -p 8080:8080 n8n-workflow-popularity
```

### Cloud Deployment (AWS/GCP/Azure)
```bash
# Install dependencies
pip install -r requirements.txt

# Set production environment
export HOST=0.0.0.0
export PORT=8080

# Start with gunicorn (production WSGI server)
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8080
```

## 🔑 Environment Configuration

### Required Environment Variables
```bash
# Server Configuration
HOST=0.0.0.0
PORT=8080

# Database (Optional - defaults to SQLite)
DATABASE_URL=sqlite:///n8n_workflows.db

# Cache Settings
CACHE_DURATION_HOURS=1
```

### Optional API Keys (For Live Data)
```bash
# YouTube Data API v3
YOUTUBE_API_KEY=your_youtube_api_key

# n8n Forum (Discourse API)
DISCOURSE_API_KEY=your_discourse_api_key
DISCOURSE_API_USERNAME=your_username

# Google Trends (No API key needed)
```

**Note**: System works with sample data if API keys are not provided.

## 🧪 Verification & Testing

### Health Check
```bash
# Check if server is running
curl http://localhost:8080/health

# Expected response:
# {"status": "healthy", "timestamp": "2025-10-11T..."}
```

### API Testing
```bash
# Test workflow endpoint
curl http://localhost:8080/api/workflows?limit=5

# Test statistics endpoint
curl http://localhost:8080/api/workflows/statistics
```

### Dashboard Access
1. Open browser
2. Navigate to: `http://localhost:8080`
3. Verify:
   - Statistics cards show numbers
   - Charts are displayed
   - Workflows section loads data
   - All navigation works

## 🤖 Automation Setup

### Daily Data Updates (Cron)
```bash
# Add to crontab (Linux/Mac)
crontab -e

# Add this line for daily updates at 2 AM:
0 2 * * * cd /path/to/n8n-workflow-popularity && python data_processor.py

# Weekly full refresh (Sundays at 3 AM):
0 3 * * 0 cd /path/to/n8n-workflow-popularity && python data_processor.py --full-refresh
```

### Windows Task Scheduler
```cmd
# Create scheduled task for daily updates
schtasks /create /tn "n8n-workflow-update" /tr "python C:\path\to\data_processor.py" /sc daily /st 02:00

# Create startup task
schtasks /create /tn "n8n-workflow-startup" /tr "python C:\path\to\start.py" /sc onstart
```

### System Service (Linux)
```bash
# Create service file
sudo nano /etc/systemd/system/n8n-workflow-popularity.service

# Add service configuration:
[Unit]
Description=n8n Workflow Popularity System
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/n8n-workflow-popularity
ExecStart=/usr/bin/python3 main.py
Restart=always

[Install]
WantedBy=multi-user.target

# Enable and start service
sudo systemctl enable n8n-workflow-popularity
sudo systemctl start n8n-workflow-popularity
```

## 🔍 Troubleshooting

### Common Issues

#### Port Already in Use
```bash
# Check what's using port 8080
netstat -tulpn | grep 8080

# Kill process using port
sudo kill -9 <process_id>

# Or use different port
export PORT=8081
python main.py
```

#### Dependencies Missing
```bash
# Reinstall all dependencies
pip install --upgrade -r requirements.txt

# Or install individually
pip install fastapi uvicorn sqlalchemy pydantic requests
```

#### Database Issues
```bash
# Reset database
rm n8n_workflows.db
python data_processor.py

# Check database
python -c "from database import DatabaseManager; db = DatabaseManager(); print(f'Workflows: {len(db.get_workflows())}')"
```

#### API Not Responding
```bash
# Check server logs
python main.py  # Logs appear in console

# Verify server is running
curl http://localhost:8080/health

# Check firewall settings
sudo ufw allow 8080  # Linux
```

### Performance Optimization

#### For Large Datasets
```bash
# Increase cache duration
export CACHE_DURATION_HOURS=24

# Use production database
export DATABASE_URL=postgresql://user:pass@localhost/n8n_workflows
```

#### For High Traffic
```bash
# Use multiple workers
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8080

# Enable gzip compression
export ENABLE_GZIP=true
```

## 📊 Monitoring & Logs

### Application Logs
```bash
# View real-time logs
tail -f logs/app.log

# View error logs
grep ERROR logs/app.log

# View API access logs
grep "GET /api" logs/app.log
```

### System Monitoring
```bash
# Check memory usage
ps aux | grep python

# Check disk usage
df -h

# Check network connections
netstat -an | grep 8080
```

## 🔒 Security Considerations

### Production Security
```bash
# Set secure environment variables
export SECRET_KEY=your-secret-key
export DEBUG=false

# Use HTTPS in production
export USE_HTTPS=true

# Restrict access by IP (optional)
export ALLOWED_IPS=192.168.1.0/24,10.0.0.0/8
```

### Firewall Configuration
```bash
# Allow only necessary ports
sudo ufw allow 8080/tcp
sudo ufw enable

# For production, use reverse proxy
# nginx/apache -> localhost:8080
```

## 📞 Support & Maintenance

### Regular Maintenance
```bash
# Update dependencies (monthly)
pip install --upgrade -r requirements.txt

# Clean old logs (weekly)
find logs/ -name "*.log" -mtime +7 -delete

# Backup database (daily)
cp n8n_workflows.db backups/n8n_workflows_$(date +%Y%m%d).db
```

### Getting Help
1. **Check logs**: `python main.py` (console output)
2. **Test API**: `curl http://localhost:8080/health`
3. **Reset data**: `rm n8n_workflows.db && python data_processor.py`
4. **Restart server**: Kill process and run `python start.py`

---

## ✅ Deployment Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Port 8080 available
- [ ] Internet connection active
- [ ] Server started (`python start.py`)
- [ ] Dashboard accessible (`http://localhost:8080`)
- [ ] API responding (`curl http://localhost:8080/health`)
- [ ] Data loading (check workflows section)
- [ ] All features working (navigation, filters, export)

**Deployment Complete!** 🎉

Your n8n Workflow Popularity System is ready for production use.
