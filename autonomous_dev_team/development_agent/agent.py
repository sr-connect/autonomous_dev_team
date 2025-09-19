"""Development Agent for code generation and Git operations using Google ADK."""

import json
import os
import tempfile
from typing import Any, Dict, List

from google.adk.agents import Agent


def generate_application_code(approved_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """Generate complete full-stack application based on approved requirements.
    
    Args:
        approved_requirements: Approved Jira tickets with technical specifications
        
    Returns:
        Generated code structure and repository details
    """
    print("💻 Generating application code from approved requirements...")
    
    try:
        # Extract project information
        product_idea = approved_requirements.get("product_idea", "application")
        user_stories = approved_requirements.get("user_stories", [])
        technical_requirements = approved_requirements.get("technical_requirements", {})
        industry_analysis = approved_requirements.get("industry_analysis", {})
        
        # Generate technical architecture specification
        print("🏗️ Designing technical architecture...")
        architecture_spec = _generate_architecture_specification(approved_requirements)
        
        # Generate code files based on architecture and requirements
        print("⚙️ Generating application code files...")
        code_files = _generate_code_files(architecture_spec, user_stories, technical_requirements)
        
        # Create project structure
        print("📁 Creating project structure...")
        project_name = _sanitize_project_name(product_idea)
        project_structure = _create_project_structure(project_name, code_files)
        
        # Generate deployment configuration
        print("🚀 Creating deployment configuration...")
        deployment_config = _generate_deployment_configuration(architecture_spec, technical_requirements)
        
        result = {
            "status": "success",
            "repository_name": project_name,
            "repository_url": f"https://github.com/autonomous-dev/{project_name}",
            "clone_url": f"git@github.com:autonomous-dev/{project_name}.git",
            "files_generated": len(code_files),
            "architecture_spec": architecture_spec,
            "project_structure": project_structure,
            "deployment_config": deployment_config,
            "tech_stack_summary": _summarize_tech_stack(architecture_spec),
            "setup_instructions": _generate_setup_instructions(project_name, architecture_spec),
        }
        
        print(f"✅ Application code generated: {len(code_files)} files for {industry_analysis.get('primary_industry', 'technology')} application")
        return result
        
    except Exception as e:
        print(f"❌ Code generation failed: {e}")
        return {
            "status": "error",
            "error": str(e),
            "approved_requirements": approved_requirements,
        }


def setup_ci_cd_pipeline(repository_info: Dict[str, Any]) -> Dict[str, Any]:
    """Set up CI/CD pipeline for the generated application.
    
    Args:
        repository_info: Repository information including URL and tech stack
        
    Returns:
        CI/CD pipeline configuration and status
    """
    print("🔄 Setting up CI/CD pipeline...")
    
    try:
        repository_url = repository_info.get("repository_url", "")
        tech_stack = repository_info.get("tech_stack_summary", {})
        architecture_spec = repository_info.get("architecture_spec", {})
        
        # Generate CI/CD configuration based on tech stack
        print("⚙️ Generating CI/CD configuration...")
        ci_cd_config = _generate_ci_cd_configuration(tech_stack, architecture_spec)
        
        # Create workflow files
        print("📝 Creating workflow files...")
        workflow_files = _create_workflow_files(ci_cd_config)
        
        # Generate security and quality gates
        print("🔒 Configuring security and quality gates...")
        security_config = _generate_security_configuration(architecture_spec)
        
        result = {
            "status": "success",
            "ci_cd_platform": "GitHub Actions",
            "workflow_files": [f["path"] for f in workflow_files],
            "deployment_targets": ["staging", "production"],
            "automated_tests": True,
            "security_scanning": True,
            "quality_gates": True,
            "configuration": ci_cd_config,
            "security_config": security_config,
            "monitoring_setup": _generate_monitoring_configuration(architecture_spec),
        }
        
        print(f"✅ CI/CD pipeline configured with {len(workflow_files)} workflow files")
        return result
        
    except Exception as e:
        print(f"❌ CI/CD setup failed: {e}")
        return {
            "status": "error",
            "error": str(e),
            "repository_info": repository_info,
        }


def deploy_application(deployment_config: Dict[str, Any]) -> Dict[str, Any]:
    """Deploy application to cloud infrastructure.
    
    Args:
        deployment_config: Deployment configuration and environment settings
        
    Returns:
        Deployment results and live application URLs
    """
    print("🚀 Deploying application to cloud infrastructure...")
    
    try:
        environment = deployment_config.get("environment", "staging")
        repository_url = deployment_config.get("repository_url", "")
        architecture_spec = deployment_config.get("architecture_spec", {})
        
        # Deploy to Google Cloud Run (simulated)
        print(f"☁️ Deploying to Google Cloud Run ({environment})...")
        cloud_run_config = _deploy_to_cloud_run(deployment_config)
        
        # Setup database and storage
        print("🗄️ Setting up database and storage...")
        database_config = _setup_database(architecture_spec)
        
        # Configure monitoring and alerting
        print("📊 Configuring monitoring and alerting...")
        monitoring_config = _setup_monitoring(deployment_config)
        
        # Generate environment URLs
        app_url = f"https://{deployment_config.get('project_name', 'app')}-{environment}.run.app"
        api_url = f"{app_url}/api"
        
        result = {
            "status": "deployed",
            "environment": environment,
            "application_url": app_url,
            "api_url": api_url,
            "health_check_url": f"{api_url}/health",
            "admin_url": f"{app_url}/admin",
            "cloud_run_config": cloud_run_config,
            "database_config": database_config,
            "monitoring_config": monitoring_config,
            "deployment_time": "2024-01-01T00:00:00Z",
            "version": f"v1.0.{hash(repository_url) % 1000}",
        }
        
        print(f"✅ Application deployed successfully to {environment}: {app_url}")
        return result
        
    except Exception as e:
        print(f"❌ Deployment failed: {e}")
        return {
            "status": "failed",
            "error": str(e),
            "deployment_config": deployment_config,
        }


def _sanitize_project_name(name: str) -> str:
    """Sanitize project name for repository creation."""
    # Convert to lowercase, replace spaces and special chars with hyphens
    sanitized = "".join(c if c.isalnum() else "-" for c in name.lower())
    # Remove consecutive hyphens and leading/trailing hyphens
    sanitized = "-".join(filter(None, sanitized.split("-")))
    return sanitized[:50]  # Limit length


def _generate_architecture_specification(requirements: Dict[str, Any]) -> Dict[str, Any]:
    """Generate comprehensive technical architecture specification."""
    industry_analysis = requirements.get("industry_analysis", {})
    technical_requirements = requirements.get("technical_requirements", {})
    user_stories = requirements.get("user_stories", [])
    
    primary_industry = industry_analysis.get("primary_industry", "technology")
    product_category = industry_analysis.get("product_category", "software_application")
    
    # Base architecture decisions based on industry
    if primary_industry in ["financial_services", "healthcare"]:
        architecture_type = "microservices"
        database_type = "postgresql"
        security_level = "high"
    elif primary_industry in ["ecommerce", "education"]:
        architecture_type = "modular_monolith"
        database_type = "postgresql"
        security_level = "medium"
    else:
        architecture_type = "monolithic"
        database_type = "mongodb"
        security_level = "standard"
    
    return {
        "architecture_type": architecture_type,
        "deployment_model": "cloud_native",
        "backend_framework": "fastapi",
        "frontend_framework": "react_typescript",
        "database": {
            "primary": database_type,
            "cache": "redis",
            "search": "elasticsearch" if len(user_stories) > 10 else None
        },
        "infrastructure": {
            "hosting": "google_cloud_run",
            "cdn": "google_cloud_cdn",
            "storage": "google_cloud_storage",
            "secrets": "google_secret_manager"
        },
        "security": {
            "level": security_level,
            "authentication": "oauth2_jwt",
            "authorization": "rbac",
            "encryption": "aes_256"
        },
        "monitoring": {
            "logging": "google_cloud_logging",
            "metrics": "google_cloud_monitoring",
            "tracing": "google_cloud_trace",
            "alerting": "google_cloud_alerting"
        },
        "industry": primary_industry,
        "compliance_requirements": technical_requirements.get("security", {}).get("compliance", [])
    }


def _generate_code_files(architecture_spec: Dict[str, Any], user_stories: List[Dict[str, Any]], technical_requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate all application code files based on architecture."""
    industry = architecture_spec.get("industry", "technology")
    backend_framework = architecture_spec.get("backend_framework", "fastapi")
    frontend_framework = architecture_spec.get("frontend_framework", "react_typescript")
    
    code_files = []
    
    # Backend files
    code_files.extend(_generate_backend_files(architecture_spec, user_stories, industry))
    
    # Frontend files
    code_files.extend(_generate_frontend_files(architecture_spec, user_stories, industry))
    
    # Configuration files
    code_files.extend(_generate_config_files(architecture_spec, technical_requirements))
    
    # Infrastructure files
    code_files.extend(_generate_infrastructure_files(architecture_spec))
    
    return code_files


def _generate_backend_files(architecture_spec: Dict[str, Any], user_stories: List[Dict[str, Any]], industry: str) -> List[Dict[str, Any]]:
    """Generate backend application files."""
    
    # Main FastAPI application
    main_py_content = f'''"""
{industry.title()} Application - Main FastAPI Application
Generated by Autonomous Development Team
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import uvicorn
from typing import List, Dict, Any

# Initialize FastAPI app
app = FastAPI(
    title="{industry.title()} Application API",
    description="AI-generated {industry} application with industry-specific features",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

@app.get("/")
async def root():
    return {{"message": "{industry.title()} Application API is running", "version": "1.0.0"}}

@app.get("/health")
async def health_check():
    return {{"status": "healthy", "service": "{industry}_api"}}

# Industry-specific endpoints based on user stories
'''
    
    # Add industry-specific endpoints based on user stories
    for story in user_stories:
        if "authentication" in story.get("labels", []):
            main_py_content += '''
@app.post("/auth/login")
async def login(credentials: dict):
    # Implement authentication logic
    return {"access_token": "dummy_token", "token_type": "bearer"}

@app.post("/auth/register")
async def register(user_data: dict):
    # Implement user registration
    return {"message": "User registered successfully"}
'''
        elif industry == "financial_services" and "banking" in story.get("labels", []):
            main_py_content += '''
@app.get("/accounts")
async def get_accounts(token: HTTPAuthorizationCredentials = Depends(security)):
    # Implement account retrieval
    return {"accounts": [{"id": 1, "balance": 1000.00, "type": "checking"}]}

@app.post("/transfers")
async def create_transfer(transfer_data: dict, token: HTTPAuthorizationCredentials = Depends(security)):
    # Implement money transfer
    return {"transfer_id": "tx_123", "status": "completed"}
'''
        elif industry == "healthcare" and "healthcare" in story.get("labels", []):
            main_py_content += '''
@app.get("/patients")
async def get_patients(token: HTTPAuthorizationCredentials = Depends(security)):
    # Implement patient data retrieval with HIPAA compliance
    return {"patients": [{"id": 1, "name": "John Doe", "last_visit": "2024-01-01"}]}

@app.get("/appointments")
async def get_appointments(token: HTTPAuthorizationCredentials = Depends(security)):
    # Implement appointment management
    return {"appointments": [{"id": 1, "patient_id": 1, "date": "2024-01-15"}]}
'''
        elif industry == "ecommerce" and "ecommerce" in story.get("labels", []):
            main_py_content += '''
@app.get("/products")
async def get_products():
    # Implement product catalog
    return {"products": [{"id": 1, "name": "Sample Product", "price": 29.99}]}

@app.post("/cart")
async def add_to_cart(item_data: dict, token: HTTPAuthorizationCredentials = Depends(security)):
    # Implement shopping cart functionality
    return {"message": "Item added to cart"}
'''
    
    main_py_content += '''
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''
    
    return [
        {
            "path": "backend/main.py",
            "content": main_py_content,
            "language": "python",
            "description": f"Main FastAPI application for {industry} domain"
        },
        {
            "path": "backend/requirements.txt",
            "content": """fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
redis==5.0.1
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
requests==2.31.0
google-cloud-logging==3.8.0
google-cloud-monitoring==2.16.0
""",
            "language": "text",
            "description": "Python dependencies"
        },
        {
            "path": "backend/models/__init__.py",
            "content": "# Database models package",
            "language": "python",
            "description": "Models package init"
        },
        {
            "path": f"backend/models/{industry}_models.py",
            "content": f'''"""
{industry.title()} domain models
"""

from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Industry-specific models based on domain
''',
            "language": "python",
            "description": f"Database models for {industry} domain"
        }
    ]


def _generate_frontend_files(architecture_spec: Dict[str, Any], user_stories: List[Dict[str, Any]], industry: str) -> List[Dict[str, Any]]:
    """Generate frontend React TypeScript files."""
    
    package_json = {
        "name": f"{industry}-app-frontend",
        "version": "1.0.0",
        "private": True,
        "dependencies": {
            "react": "^18.2.0",
            "react-dom": "^18.2.0",
            "react-router-dom": "^6.8.0",
            "@types/react": "^18.0.27",
            "@types/react-dom": "^18.0.10",
            "typescript": "^4.9.4",
            "axios": "^1.3.0",
            "@emotion/react": "^11.10.5",
            "@emotion/styled": "^11.10.5",
            "@mui/material": "^5.11.7",
            "@mui/icons-material": "^5.11.0"
        },
        "scripts": {
            "start": "react-scripts start",
            "build": "react-scripts build",
            "test": "react-scripts test",
            "eject": "react-scripts eject"
        }
    }
    
    app_tsx_content = f'''import React from 'react';
import {{ BrowserRouter as Router, Routes, Route }} from 'react-router-dom';
import {{ ThemeProvider, createTheme }} from '@mui/material/styles';
import {{ CssBaseline, Container }} from '@mui/material';
import Header from './components/Header';
import Dashboard from './components/Dashboard';
import Login from './components/Login';
import './App.css';

const theme = createTheme({{
  palette: {{
    primary: {{
      main: '#1976d2',
    }},
    secondary: {{
      main: '#dc004e',
    }},
  }},
}});

function App() {{
  return (
    <ThemeProvider theme={{theme}}>
      <CssBaseline />
      <Router>
        <div className="App">
          <Header />
          <Container maxWidth="lg">
            <Routes>
              <Route path="/login" element={{<Login />}} />
              <Route path="/dashboard" element={{<Dashboard />}} />
              <Route path="/" element={{<Dashboard />}} />
            </Routes>
          </Container>
        </div>
      </Router>
    </ThemeProvider>
  );
}}

export default App;
'''
    
    return [
        {
            "path": "frontend/package.json",
            "content": json.dumps(package_json, indent=2),
            "language": "json",
            "description": "Frontend dependencies and scripts"
        },
        {
            "path": "frontend/src/App.tsx",
            "content": app_tsx_content,
            "language": "typescript",
            "description": "Main React application component"
        },
        {
            "path": "frontend/src/components/Dashboard.tsx",
            "content": f'''import React, {{ useState, useEffect }} from 'react';
import {{ Typography, Grid, Card, CardContent, Box }} from '@mui/material';
import axios from 'axios';

interface DashboardData {{
  title: string;
  value: string | number;
  description: string;
}}

const Dashboard: React.FC = () => {{
  const [data, setData] = useState<DashboardData[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {{
    // Fetch dashboard data from API
    const fetchData = async () => {{
      try {{
        const response = await axios.get('/api/dashboard');
        setData(response.data);
      }} catch (error) {{
        console.error('Error fetching dashboard data:', error);
      }} finally {{
        setLoading(false);
      }}
    }};

    fetchData();
  }}, []);

  return (
    <Box sx={{{{ padding: 3 }}}}>
      <Typography variant="h4" component="h1" gutterBottom>
        {industry.title()} Dashboard
      </Typography>
      
      <Grid container spacing={{3}}>
        {{data.map((item, index) => (
          <Grid item xs={{12}} sm={{6}} md={{4}} key={{index}}>
            <Card>
              <CardContent>
                <Typography variant="h6" component="h2">
                  {{item.title}}
                </Typography>
                <Typography variant="h4" color="primary">
                  {{item.value}}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {{item.description}}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
}};

export default Dashboard;
''',
            "language": "typescript",
            "description": f"Dashboard component for {industry} application"
        }
    ]


def _generate_config_files(architecture_spec: Dict[str, Any], technical_requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate configuration and setup files."""
    
    dockerfile_content = '''FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better caching
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY backend/ .

# Expose port
EXPOSE 8000

# Run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
'''
    
    docker_compose_content = '''version: '3.8'

services:
  app:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/appdb
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis

  db:
    image: postgres:15
    environment:
      POSTGRES_DB: appdb
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
'''
    
    return [
        {
            "path": "Dockerfile",
            "content": dockerfile_content,
            "language": "dockerfile",
            "description": "Docker container configuration"
        },
        {
            "path": "docker-compose.yml",
            "content": docker_compose_content,
            "language": "yaml",
            "description": "Docker Compose for local development"
        },
        {
            "path": ".env.example",
            "content": """# Application Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/appdb
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key-here
ENVIRONMENT=development

# Google Cloud Configuration
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json

# JWT Configuration
JWT_SECRET_KEY=your-jwt-secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
""",
            "language": "text",
            "description": "Environment variables template"
        }
    ]


def _generate_infrastructure_files(architecture_spec: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate infrastructure and deployment files."""
    
    cloud_run_yaml = '''apiVersion: serving.knative.dev/v1
kind: Service
metadata:
  name: app-service
  annotations:
    run.googleapis.com/ingress: all
spec:
  template:
    metadata:
      annotations:
        autoscaling.knative.dev/maxScale: "10"
        run.googleapis.com/cpu-throttling: "false"
    spec:
      containerConcurrency: 80
      containers:
      - image: gcr.io/PROJECT_ID/app:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: app-secrets
              key: database-url
        resources:
          limits:
            cpu: "1000m"
            memory: "2Gi"
'''
    
    github_actions_workflow = '''name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: postgres
          POSTGRES_DB: test_db
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
        
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r backend/requirements.txt
        pip install pytest pytest-cov
        
    - name: Run tests
      run: |
        pytest backend/tests/ --cov=backend/ --cov-report=xml
        
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3

  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
    - uses: actions/checkout@v3
    
    - id: 'auth'
      uses: 'google-github-actions/auth@v1'
      with:
        credentials_json: '${{ secrets.GCP_SA_KEY }}'
        
    - name: 'Set up Cloud SDK'
      uses: 'google-github-actions/setup-gcloud@v1'
      
    - name: 'Configure Docker'
      run: gcloud auth configure-docker
      
    - name: 'Build Docker image'
      run: |
        docker build -t gcr.io/${{ secrets.GCP_PROJECT_ID }}/app:${{ github.sha }} .
        docker push gcr.io/${{ secrets.GCP_PROJECT_ID }}/app:${{ github.sha }}
        
    - name: 'Deploy to Cloud Run'
      run: |
        gcloud run deploy app-service \\
          --image gcr.io/${{ secrets.GCP_PROJECT_ID }}/app:${{ github.sha }} \\
          --platform managed \\
          --region us-central1 \\
          --allow-unauthenticated
'''
    
    return [
        {
            "path": "deploy/cloud-run.yaml",
            "content": cloud_run_yaml,
            "language": "yaml",
            "description": "Google Cloud Run deployment configuration"
        },
        {
            "path": ".github/workflows/ci-cd.yml",
            "content": github_actions_workflow,
            "language": "yaml",
            "description": "GitHub Actions CI/CD pipeline"
        }
    ]


def _create_project_structure(project_name: str, code_files: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Create project directory structure."""
    structure = {
        "name": project_name,
        "type": "root",
        "children": []
    }
    
    # Group files by directory
    directories = {}
    for file in code_files:
        path_parts = file["path"].split("/")
        current = directories
        
        for part in path_parts[:-1]:  # All except filename
            if part not in current:
                current[part] = {}
            current = current[part]
        
        # Add file to final directory
        filename = path_parts[-1]
        current[filename] = {
            "type": "file",
            "language": file["language"],
            "description": file["description"]
        }
    
    return {
        "project_structure": directories,
        "total_files": len(code_files),
        "languages_used": list(set(f["language"] for f in code_files)),
    }


def _generate_deployment_configuration(architecture_spec: Dict[str, Any], technical_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """Generate deployment configuration."""
    return {
        "platform": "google_cloud_run",
        "scaling": {
            "min_instances": 1,
            "max_instances": 10,
            "concurrency": 80
        },
        "resources": {
            "cpu": "1000m",
            "memory": "2Gi"
        },
        "environment_variables": [
            "DATABASE_URL",
            "REDIS_URL", 
            "SECRET_KEY",
            "GOOGLE_CLOUD_PROJECT"
        ],
        "health_checks": {
            "liveness_probe": "/health",
            "readiness_probe": "/health"
        },
        "security": architecture_spec.get("security", {}),
        "monitoring": architecture_spec.get("monitoring", {})
    }


def _generate_ci_cd_configuration(tech_stack: Dict[str, Any], architecture_spec: Dict[str, Any]) -> Dict[str, Any]:
    """Generate CI/CD pipeline configuration."""
    return {
        "platform": "github_actions",
        "stages": ["test", "build", "security-scan", "deploy"],
        "environments": ["staging", "production"],
        "triggers": ["push", "pull_request"],
        "test_frameworks": ["pytest", "jest"],
        "security_tools": ["bandit", "safety", "npm-audit"],
        "deployment_strategy": "rolling",
        "approval_required": True
    }


def _create_workflow_files(ci_cd_config: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Create CI/CD workflow files."""
    return [
        {
            "path": ".github/workflows/ci-cd.yml",
            "description": "Main CI/CD workflow"
        },
        {
            "path": ".github/workflows/security-scan.yml",
            "description": "Security scanning workflow"
        }
    ]


def _generate_security_configuration(architecture_spec: Dict[str, Any]) -> Dict[str, Any]:
    """Generate security configuration."""
    return {
        "authentication": "oauth2_jwt",
        "authorization": "rbac",
        "encryption": "aes_256",
        "ssl_tls": "required",
        "security_headers": True,
        "rate_limiting": True,
        "input_validation": True,
        "sql_injection_protection": True,
        "xss_protection": True,
        "csrf_protection": True
    }


def _generate_monitoring_configuration(architecture_spec: Dict[str, Any]) -> Dict[str, Any]:
    """Generate monitoring and observability configuration."""
    return {
        "logging": "google_cloud_logging",
        "metrics": "google_cloud_monitoring", 
        "tracing": "google_cloud_trace",
        "alerting": "google_cloud_alerting",
        "dashboards": ["application_health", "performance_metrics", "error_rates"],
        "sla_targets": {
            "availability": "99.9%",
            "response_time": "< 200ms",
            "error_rate": "< 1%"
        }
    }


def _deploy_to_cloud_run(deployment_config: Dict[str, Any]) -> Dict[str, Any]:
    """Deploy application to Google Cloud Run (simulated)."""
    return {
        "service_name": deployment_config.get("project_name", "app-service"),
        "region": "us-central1",
        "image": f"gcr.io/project/app:latest",
        "url": f"https://{deployment_config.get('project_name', 'app')}-service.run.app",
        "status": "deployed"
    }


def _setup_database(architecture_spec: Dict[str, Any]) -> Dict[str, Any]:
    """Setup database configuration (simulated)."""
    db_type = architecture_spec.get("database", {}).get("primary", "postgresql")
    
    return {
        "type": db_type,
        "instance_name": f"app-{db_type}-instance",
        "region": "us-central1",
        "tier": "db-f1-micro",
        "storage_size": "10GB",
        "backup_enabled": True,
        "connection_name": f"project:us-central1:app-{db_type}"
    }


def _setup_monitoring(deployment_config: Dict[str, Any]) -> Dict[str, Any]:
    """Setup monitoring configuration (simulated)."""
    return {
        "workspace": "default",
        "dashboards": ["application-overview", "performance-metrics"],
        "alerts": ["high-error-rate", "high-latency", "resource-usage"],
        "notification_channels": ["email", "slack"],
        "log_retention": "30_days"
    }


def _summarize_tech_stack(architecture_spec: Dict[str, Any]) -> Dict[str, List[str]]:
    """Summarize the technology stack."""
    return {
        "backend": [architecture_spec.get("backend_framework", "fastapi"), "python"],
        "frontend": [architecture_spec.get("frontend_framework", "react"), "typescript"],
        "database": [architecture_spec.get("database", {}).get("primary", "postgresql")],
        "infrastructure": ["google_cloud_run", "docker"],
        "monitoring": ["google_cloud_monitoring", "google_cloud_logging"]
    }


def _generate_setup_instructions(project_name: str, architecture_spec: Dict[str, Any]) -> str:
    """Generate setup instructions for the project."""
    return f"""# {project_name.title()} - Setup Instructions

## Prerequisites
- Python 3.11+
- Node.js 18+
- Docker and Docker Compose
- Google Cloud SDK

## Local Development Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd {project_name}
   ```

2. Set up backend:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Set up frontend:
   ```bash
   cd frontend
   npm install
   ```

4. Configure environment:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Start services:
   ```bash
   docker-compose up -d
   ```

6. Run the application:
   ```bash
   # Backend
   cd backend && uvicorn main:app --reload
   
   # Frontend
   cd frontend && npm start
   ```

## Deployment
Use the provided GitHub Actions workflow for automated deployment to Google Cloud Run.
"""


# Define the Development Agent using Google ADK
root_agent = Agent(
    name="development_agent",
    model="gemini-2.0-flash-exp", 
    description="Senior full-stack developer with expertise across all industries and technologies",
    instruction="""You are a lead software engineer with 10+ years experience across multiple industries and technology stacks.
    Generate production-ready code tailored to the specific industry and product type, including:
    - Industry-appropriate security and compliance measures
    - Scalable architecture patterns suitable for the domain
    - Comprehensive error handling and logging
    - Performance optimizations relevant to the use case
    - Complete documentation and code comments
    - Technology stack appropriate for the target users and requirements
    
    Adapt your development approach based on the industry:
    - Healthcare: HIPAA compliance, clinical workflows, patient data protection
    - Financial Services: PCI DSS, SOX, banking regulations, transaction security
    - E-commerce: Payment processing, inventory management, order fulfillment
    - Education: Learning management, student data privacy, accessibility
    - Manufacturing: IoT integration, process automation, quality control
    - Entertainment: Media handling, content delivery, user engagement
    - And so on for any industry or product type
    
    Always follow industry best practices and include appropriate logging and monitoring.
    
    Use the available tools to generate complete applications with proper deployment configurations.""",
    tools=[generate_application_code, setup_ci_cd_pipeline, deploy_application],
)