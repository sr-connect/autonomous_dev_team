# Deployment Guide - Autonomous Development Team

This guide covers deploying the autonomous development system using Google ADK.

## Prerequisites Checklist

- [ ] Python 3.10+ installed
- [ ] Google Cloud Project created
- [ ] Vertex AI API enabled
- [ ] Google ADK installed (`pip install google-adk`)
- [ ] Google Cloud CLI authenticated

## Quick Start Deployment

### 1. Environment Setup

```bash
# Clone repository
git clone <repository-url>
cd autonomous_dev_team

# Create virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Google Cloud Authentication

```bash
# Authenticate with Google Cloud
gcloud auth application-default login

# Set your project (replace with your project ID)
gcloud config set project YOUR_PROJECT_ID

# Enable required APIs
gcloud services enable aiplatform.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable run.googleapis.com
```

### 3. Configure Agent Environments

Update each agent's `.env` file:

```bash
# Research Agent
cat > research_agent/.env << EOF
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="us-central1"
GOOGLE_GENAI_USE_VERTEXAI="True"
EOF

# Development Agent
cat > development_agent/.env << EOF
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="us-central1"
GOOGLE_GENAI_USE_VERTEXAI="True"
EOF

# QA Agent
cat > qa_agent/.env << EOF
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="us-central1"
GOOGLE_GENAI_USE_VERTEXAI="True"
EOF

# Orchestrator Agent
cat > orchestrator_agent/.env << EOF
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="us-central1"
GOOGLE_GENAI_USE_VERTEXAI="True"
EOF
```

### 4. Test Local Development

Test each agent locally:

```bash
# Test Research Agent
cd research_agent
adk web
# Visit http://localhost:8000 to test

# Test Development Agent (new terminal)
cd development_agent
adk web

# Test QA Agent (new terminal)
cd qa_agent
adk web

# Test Orchestrator Agent (new terminal)
cd orchestrator_agent
adk web
```

## Production Deployment

### Option 1: Deploy to Google Agent Engine

Deploy each agent to Google's managed Agent Engine:

```bash
# Deploy Research Agent
cd research_agent
adk deploy --platform agent-engine

# Deploy Development Agent
cd development_agent
adk deploy --platform agent-engine

# Deploy QA Agent
cd qa_agent
adk deploy --platform agent-engine

# Deploy Orchestrator Agent
cd orchestrator_agent
adk deploy --platform agent-engine
```

### Option 2: Deploy to Cloud Run

Deploy agents as Cloud Run services:

```bash
# Deploy Research Agent to Cloud Run
cd research_agent
adk deploy --platform cloud-run --region us-central1

# Deploy other agents similarly
cd development_agent
adk deploy --platform cloud-run --region us-central1

cd qa_agent
adk deploy --platform cloud-run --region us-central1

cd orchestrator_agent
adk deploy --platform cloud-run --region us-central1
```

### Option 3: Deploy to GKE

For high-scale deployments:

```bash
# Create GKE cluster
gcloud container clusters create autonomous-dev-cluster \
    --zone us-central1-a \
    --num-nodes 3

# Deploy agents to GKE
cd research_agent
adk deploy --platform gke --cluster autonomous-dev-cluster

# Repeat for other agents...
```

## Agent Configuration

### Model Configuration

Each agent uses Gemini 2.0 Flash by default. To change models:

```python
# In agent.py
root_agent = Agent(
    name="agent_name",
    model="gemini-2.0-flash-exp",  # Change to desired model
    # model="gemini-pro",
    # model="claude-3-sonnet",
    # ...
)
```

### Tool Configuration

Add custom tools to any agent:

```python
def custom_industry_tool(input_data: str) -> Dict[str, Any]:
    """Custom tool for specific industry needs."""
    # Implementation here
    return {"result": "success"}

root_agent = Agent(
    # ...
    tools=[existing_tools, custom_industry_tool],
)
```

## Environment Variables Reference

### Required Variables
```env
GOOGLE_CLOUD_PROJECT="your-project-id"
GOOGLE_CLOUD_LOCATION="us-central1"
GOOGLE_GENAI_USE_VERTEXAI="True"
```

### Optional Variables
```env
# Jira Integration (optional)
JIRA_URL="https://your-company.atlassian.net"
JIRA_USERNAME="your-username"
JIRA_API_TOKEN="your-api-token"

# GitHub Integration (optional)
GITHUB_TOKEN="your-github-token"
GITHUB_ORG="your-github-org"

# Custom Model Configuration
VERTEX_AI_MODEL="gemini-2.0-flash-exp"
VERTEX_AI_TEMPERATURE="0.1"
VERTEX_AI_MAX_TOKENS="8192"
```

## Monitoring and Observability

### Application Monitoring

```bash
# View agent logs
gcloud logging read "resource.type=cloud_run_revision AND resource.labels.service_name=research-agent"

# Monitor agent performance
gcloud monitoring dashboards list
```

### Custom Metrics

Add custom metrics to track agent performance:

```python
from google.cloud import monitoring_v3

# In your agent code
def track_agent_performance(agent_name: str, duration: float, success: bool):
    client = monitoring_v3.MetricServiceClient()
    # Implementation for custom metrics
```

## Security Configuration

### IAM Roles

Required IAM roles for the service account:

```bash
# Create service account
gcloud iam service-accounts create autonomous-dev-sa \
    --display-name="Autonomous Development Service Account"

# Assign required roles
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:autonomous-dev-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/aiplatform.user"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:autonomous-dev-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/run.developer"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
    --member="serviceAccount:autonomous-dev-sa@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
    --role="roles/logging.logWriter"
```

### Network Security

```bash
# Configure VPC for secure agent communication
gcloud compute networks create autonomous-dev-vpc --subnet-mode regional

gcloud compute networks subnets create autonomous-dev-subnet \
    --network autonomous-dev-vpc \
    --range 10.0.0.0/24 \
    --region us-central1
```

## Scaling Configuration

### Auto-scaling Settings

```yaml
# cloud-run-config.yaml
apiVersion: serving.knative.dev/v1
kind: Service
metadata:
  annotations:
    autoscaling.knative.dev/minScale: "1"
    autoscaling.knative.dev/maxScale: "10"
    run.googleapis.com/cpu-throttling: "false"
spec:
  template:
    metadata:
      annotations:
        autoscaling.knative.dev/maxScale: "10"
    spec:
      containerConcurrency: 100
      containers:
      - resources:
          limits:
            cpu: "2000m"
            memory: "4Gi"
```

### Load Balancing

```bash
# Create load balancer for agent endpoints
gcloud compute url-maps create autonomous-dev-lb \
    --default-backend-bucket=autonomous-dev-backend

gcloud compute target-http-proxies create autonomous-dev-proxy \
    --url-map=autonomous-dev-lb
```

## Troubleshooting

### Common Deployment Issues

1. **Authentication Errors**
   ```bash
   # Re-authenticate
   gcloud auth application-default login
   
   # Check project configuration
   gcloud config list
   ```

2. **Vertex AI Permissions**
   ```bash
   # Enable Vertex AI API
   gcloud services enable aiplatform.googleapis.com
   
   # Check IAM permissions
   gcloud projects get-iam-policy YOUR_PROJECT_ID
   ```

3. **Agent Startup Issues**
   ```bash
   # Check agent logs
   adk logs research_agent
   
   # Test agent locally
   cd research_agent && adk run
   ```

### Performance Optimization

1. **Model Selection**
   - Use `gemini-2.0-flash-exp` for fast responses
   - Use `gemini-pro` for complex reasoning
   - Adjust temperature for consistency vs creativity

2. **Resource Allocation**
   - Increase memory for large code generation
   - Use multiple instances for high load
   - Configure appropriate timeouts

3. **Caching Strategy**
   - Cache research results for similar products
   - Cache generated code templates
   - Use Redis for distributed caching

## Maintenance

### Regular Updates

```bash
# Update ADK
pip install --upgrade google-adk

# Update agent dependencies
pip install --upgrade -r requirements.txt

# Redeploy agents
adk deploy --force
```

### Backup and Recovery

```bash
# Backup agent configurations
gcloud config configurations list
gcloud config configurations describe autonomous-dev

# Export agent configurations
adk export research_agent > research_agent_backup.yaml
```

### Health Checks

```bash
# Check agent health
curl https://research-agent-url/health
curl https://development-agent-url/health
curl https://qa-agent-url/health
curl https://orchestrator-agent-url/health
```

## Support

For deployment issues:

1. Check ADK documentation: https://google.github.io/adk-docs/
2. Review Google Cloud logs
3. Test agents locally before deploying
4. Verify all environment variables are set correctly

## Next Steps

After successful deployment:

1. Test with various product ideas
2. Monitor agent performance
3. Customize agents for your specific industries
4. Set up continuous deployment
5. Configure monitoring and alerting