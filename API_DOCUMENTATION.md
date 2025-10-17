# API Documentation - n8n Workflow Popularity System

## 🔌 Base URL
```
http://localhost:8080/api
```

## 📋 Overview

The n8n Workflow Popularity System provides RESTful API endpoints to access workflow popularity data from multiple platforms (YouTube, n8n Forum, Google Trends) with rich metadata and filtering capabilities.

## 🔑 Authentication

**No authentication required** - All endpoints are publicly accessible for this technical assignment.

## 📊 Core Endpoints

### 1. Get Workflows
Retrieve workflow data with filtering, pagination, and sorting options.

```http
GET /api/workflows
```

#### Query Parameters
| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `limit` | integer | 100 | Number of workflows to return (max: 200) |
| `page` | integer | 1 | Page number for pagination |
| `platform` | string | - | Filter by platform: `YouTube`, `Forum`, `Google` |
| `country` | string | - | Filter by country: `US`, `IN`, `Global` |
| `search` | string | - | Search in workflow names and tags |
| `sort` | string | `updated` | Sort by: `updated`, `views`, `likes`, `name`, `platform` |
| `order` | string | `desc` | Sort order: `asc`, `desc` |

#### Example Requests
```bash
# Get all workflows (default limit: 100)
curl "http://localhost:8080/api/workflows"

# Get YouTube workflows from US
curl "http://localhost:8080/api/workflows?platform=YouTube&country=US"

# Search for Slack workflows
curl "http://localhost:8080/api/workflows?search=slack&limit=20"

# Get most viewed workflows
curl "http://localhost:8080/api/workflows?sort=views&order=desc&limit=10"

# Paginated results
curl "http://localhost:8080/api/workflows?page=2&limit=50"
```

#### Response Format
```json
{
  "success": true,
  "count": 50,
  "total": 8808,
  "page": 1,
  "limit": 50,
  "data": [
    {
      "workflow": "Gmail To Slack Notifications",
      "platform": "YouTube",
      "popularity_metrics": {
        "views": 18400,
        "likes": 920,
        "comments": 112,
        "like_to_view_ratio": 0.05,
        "comment_to_view_ratio": 0.006
      },
      "country": "US",
      "last_updated": "2025-10-11T13:34:10.940620",
      "tags": ["gmail", "slack", "notifications", "automation"],
      "url": "https://www.youtube.com/results?search_query=Gmail+To+Slack+Notifications+n8n"
    }
  ]
}
```

### 2. Get Statistics
Retrieve aggregated statistics across platforms and countries.

```http
GET /api/workflows/statistics
```

#### Response Format
```json
{
  "success": true,
  "data": {
    "total_workflows": 8808,
    "by_platform": {
      "YouTube": 3520,
      "Forum": 3088,
      "Google": 2200
    },
    "by_country": {
      "US": 3960,
      "IN": 2640,
      "Global": 2208
    },
    "engagement_stats": {
      "avg_views": 5420,
      "avg_likes": 287,
      "avg_comments": 45,
      "total_engagement": 47850000
    },
    "last_updated": "2025-10-11T13:34:10.940620"
  }
}
```

### 3. Health Check
Check API server status and connectivity.

```http
GET /health
```

#### Response Format
```json
{
  "status": "healthy",
  "timestamp": "2025-10-11T18:30:45.123456",
  "version": "1.0.0",
  "database_status": "connected",
  "total_workflows": 8808
}
```

## 📝 Data Models

### Workflow Object
```json
{
  "workflow": "string",           // Workflow name/title
  "platform": "string",          // YouTube | Forum | Google
  "popularity_metrics": {         // Platform-specific metrics
    // YouTube metrics
    "views": "integer",
    "likes": "integer", 
    "comments": "integer",
    "like_to_view_ratio": "float",
    "comment_to_view_ratio": "float",
    
    // Forum metrics
    "replies": "integer",
    "unique_contributors": "integer",
    
    // Google Trends metrics
    "search_volume": "integer",
    "trend_change": "integer",
    "interest_score": "integer"
  },
  "country": "string",            // US | IN | Global
  "last_updated": "datetime",     // ISO 8601 format
  "tags": ["string"],            // Workflow categories/tags
  "url": "string"                // Evidence URL
}
```

### Platform-Specific Metrics

#### YouTube Metrics
```json
{
  "views": 18400,                    // Total video views
  "likes": 920,                      // Video likes
  "comments": 112,                   // Comment count
  "like_to_view_ratio": 0.05,        // likes ÷ views
  "comment_to_view_ratio": 0.006     // comments ÷ views
}
```

#### Forum Metrics
```json
{
  "views": 2500,                     // Thread views
  "replies": 48,                     // Number of replies
  "likes": 37,                       // Thread likes/upvotes
  "unique_contributors": 22          // Unique users who participated
}
```

#### Google Trends Metrics
```json
{
  "search_volume": 3600,             // Monthly search volume
  "trend_change": 42,                // % change in last 60 days
  "interest_score": 85,              // Relative interest (0-100)
  "trending_status": "rising"        // rising | stable | declining
}
```

## 🔍 Filtering & Search

### Platform Filtering
```bash
# YouTube workflows only
curl "http://localhost:8080/api/workflows?platform=YouTube"

# Forum discussions only  
curl "http://localhost:8080/api/workflows?platform=Forum"

# Google Trends data only
curl "http://localhost:8080/api/workflows?platform=Google"
```

### Country Segmentation
```bash
# US workflows
curl "http://localhost:8080/api/workflows?country=US"

# India workflows
curl "http://localhost:8080/api/workflows?country=IN"

# Global workflows
curl "http://localhost:8080/api/workflows?country=Global"
```

### Search Functionality
```bash
# Search by workflow name
curl "http://localhost:8080/api/workflows?search=slack"

# Search by tags
curl "http://localhost:8080/api/workflows?search=ecommerce"

# Combined search
curl "http://localhost:8080/api/workflows?search=gmail&platform=YouTube"
```

### Sorting Options
```bash
# Most recent updates
curl "http://localhost:8080/api/workflows?sort=updated&order=desc"

# Most viewed workflows
curl "http://localhost:8080/api/workflows?sort=views&order=desc"

# Most liked workflows
curl "http://localhost:8080/api/workflows?sort=likes&order=desc"

# Alphabetical order
curl "http://localhost:8080/api/workflows?sort=name&order=asc"

# By platform
curl "http://localhost:8080/api/workflows?sort=platform&order=asc"
```

## 📄 Pagination

### Basic Pagination
```bash
# First page (default)
curl "http://localhost:8080/api/workflows?limit=50"

# Second page
curl "http://localhost:8080/api/workflows?page=2&limit=50"

# Large page size
curl "http://localhost:8080/api/workflows?limit=200"  # Max: 200
```

### Pagination Response
```json
{
  "success": true,
  "count": 50,        // Items in current response
  "total": 8808,      // Total items available
  "page": 2,          // Current page number
  "limit": 50,        // Items per page
  "has_next": true,   // More pages available
  "has_prev": true,   // Previous pages available
  "data": [...]
}
```

## ⚡ Performance & Caching

### Response Times
- **Cached responses**: < 50ms
- **Database queries**: < 200ms
- **Full dataset**: < 500ms

### Caching Strategy
- **Cache duration**: 1 hour (configurable)
- **Cache invalidation**: Automatic on data updates
- **Cache key**: Based on query parameters

### Rate Limiting
- **No rate limiting** implemented for technical assignment
- **Production recommendation**: 1000 requests/hour per IP

## 🚨 Error Handling

### HTTP Status Codes
| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid parameters |
| 404 | Not Found | Endpoint not found |
| 422 | Unprocessable Entity | Invalid parameter values |
| 500 | Internal Server Error | Server error |

### Error Response Format
```json
{
  "success": false,
  "error": "Invalid platform parameter",
  "code": "INVALID_PARAMETER",
  "details": {
    "parameter": "platform",
    "value": "InvalidPlatform",
    "allowed_values": ["YouTube", "Forum", "Google"]
  }
}
```

### Common Errors
```bash
# Invalid platform
curl "http://localhost:8080/api/workflows?platform=InvalidPlatform"
# Response: 422 - Invalid platform parameter

# Limit too high
curl "http://localhost:8080/api/workflows?limit=500"
# Response: 422 - Limit exceeds maximum (200)

# Invalid page number
curl "http://localhost:8080/api/workflows?page=0"
# Response: 422 - Page must be >= 1
```

## 🔧 Advanced Usage

### Complex Filtering
```bash
# Multiple filters
curl "http://localhost:8080/api/workflows?platform=YouTube&country=US&search=slack&sort=views&limit=10"

# High engagement workflows
curl "http://localhost:8080/api/workflows?platform=YouTube&sort=likes&order=desc&limit=20"

# Recent forum discussions
curl "http://localhost:8080/api/workflows?platform=Forum&sort=updated&order=desc&limit=30"
```

### Data Export
```bash
# Export all workflows
curl "http://localhost:8080/api/workflows?limit=200" > workflows_page1.json
curl "http://localhost:8080/api/workflows?page=2&limit=200" > workflows_page2.json

# Export specific platform
curl "http://localhost:8080/api/workflows?platform=YouTube&limit=200" > youtube_workflows.json
```

### Analytics Queries
```bash
# Top performing workflows by platform
curl "http://localhost:8080/api/workflows?platform=YouTube&sort=views&order=desc&limit=10"

# Trending workflows (recent updates)
curl "http://localhost:8080/api/workflows?sort=updated&order=desc&limit=20"

# Country-specific popular workflows
curl "http://localhost:8080/api/workflows?country=US&sort=likes&order=desc&limit=15"
```

## 📊 Usage Examples

### JavaScript/Node.js
```javascript
// Fetch workflows
const response = await fetch('http://localhost:8080/api/workflows?platform=YouTube&limit=10');
const data = await response.json();

if (data.success) {
  console.log(`Found ${data.count} workflows`);
  data.data.forEach(workflow => {
    console.log(`${workflow.workflow}: ${workflow.popularity_metrics.views} views`);
  });
}
```

### Python
```python
import requests

# Get statistics
response = requests.get('http://localhost:8080/api/workflows/statistics')
stats = response.json()

if stats['success']:
    print(f"Total workflows: {stats['data']['total_workflows']}")
    print(f"By platform: {stats['data']['by_platform']}")

# Search workflows
response = requests.get('http://localhost:8080/api/workflows', params={
    'search': 'slack',
    'platform': 'YouTube',
    'limit': 5
})

workflows = response.json()
for workflow in workflows['data']:
    metrics = workflow['popularity_metrics']
    print(f"{workflow['workflow']}: {metrics['views']} views, {metrics['likes']} likes")
```

### cURL Scripts
```bash
#!/bin/bash
# Get top 10 most viewed workflows
curl -s "http://localhost:8080/api/workflows?sort=views&order=desc&limit=10" | \
  jq '.data[] | "\(.workflow): \(.popularity_metrics.views) views"'

# Get platform statistics
curl -s "http://localhost:8080/api/workflows/statistics" | \
  jq '.data.by_platform'
```

## 🔄 Real-time Updates

### Data Freshness
- **Cache refresh**: Every 1 hour
- **Database updates**: Daily via cron jobs
- **Manual refresh**: Restart server to force cache clear

### Monitoring Data Updates
```bash
# Check last update timestamp
curl "http://localhost:8080/api/workflows/statistics" | jq '.data.last_updated'

# Monitor workflow count
curl "http://localhost:8080/health" | jq '.total_workflows'
```

---

## 📞 API Support

### Testing the API
```bash
# Quick health check
curl http://localhost:8080/health

# Test basic functionality
curl "http://localhost:8080/api/workflows?limit=1"

# Test filtering
curl "http://localhost:8080/api/workflows?platform=YouTube&limit=1"
```

### Common Integration Patterns
1. **Dashboard Integration**: Fetch statistics + top workflows
2. **Search Interface**: Use search parameter with pagination
3. **Analytics**: Sort by metrics, filter by platform/country
4. **Export/Backup**: Paginate through all data with high limits

**API is production-ready and immediately usable for integration!** 🚀
