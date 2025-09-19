"""Research Agent for autonomous software development using Google ADK."""

import json
import os
from typing import Any, Dict, List

from google.adk.agents import Agent


def research_market_trends(product_idea: str) -> Dict[str, Any]:
    """Research market trends and competitive landscape for any product idea.
    
    Args:
        product_idea: The product concept to research (can be any domain/industry)
        
    Returns:
        Market research findings with industry analysis, trends, and recommendations
    """
    print(f"🔍 Researching market trends for: {product_idea}")
    
    try:
        # Identify industry and domain from product idea
        industry_analysis = _identify_industry_and_domain(product_idea)
        
        # Generate market analysis based on identified industry
        market_analysis = _analyze_market_opportunity(product_idea, industry_analysis)
        
        # Generate strategic insights
        strategic_insights = _generate_strategic_insights(product_idea, market_analysis, industry_analysis)
        
        # Assess regulatory requirements
        regulatory_assessment = _assess_regulatory_requirements(product_idea, industry_analysis)
        
        result = {
            "status": "success",
            "product_idea": product_idea,
            "industry_analysis": industry_analysis,
            "market_analysis": market_analysis,
            "strategic_insights": strategic_insights,
            "regulatory_assessment": regulatory_assessment,
            "research_timestamp": "2024-01-01T00:00:00Z",
        }
        
        print(f"✅ Market research completed for {industry_analysis.get('primary_industry', 'technology')} industry")
        return result
        
    except Exception as e:
        print(f"❌ Market research failed: {e}")
        return {
            "status": "error",
            "error": str(e),
            "product_idea": product_idea,
        }


def generate_requirements_for_approval(research_results: Dict[str, Any]) -> Dict[str, Any]:
    """Generate detailed requirements and user stories for Product Owner approval.
    
    This function generates requirements but does NOT create Jira tickets.
    Jira tickets are only created after PO approval.
    
    Args:
        research_results: Market research results including industry and competitive analysis
        
    Returns:
        Generated requirements ready for PO approval with user stories and technical specs
    """
    print("📝 Generating requirements for Product Owner approval...")
    
    try:
        product_idea = research_results.get("product_idea", "")
        industry_analysis = research_results.get("industry_analysis", {})
        market_analysis = research_results.get("market_analysis", {})
        strategic_insights = research_results.get("strategic_insights", {})
        
        # Generate user stories based on industry and product type
        user_stories = _generate_user_stories(product_idea, industry_analysis, market_analysis, strategic_insights)
        
        # Generate technical requirements
        technical_requirements = _generate_technical_requirements(product_idea, industry_analysis, user_stories)
        
        # Generate project scope and timeline
        project_scope = _generate_project_scope(product_idea, user_stories, technical_requirements)
        
        result = {
            "status": "success",
            "product_idea": product_idea,
            "user_stories": user_stories,
            "technical_requirements": technical_requirements,
            "project_scope": project_scope,
            "regulatory_requirements": research_results.get("regulatory_assessment", {}),
            "strategic_recommendations": strategic_insights,
            "estimated_timeline": project_scope.get("estimated_timeline", "4-6 weeks"),
            "estimated_effort": project_scope.get("estimated_effort", "Medium"),
            "ready_for_approval": True,
        }
        
        print(f"✅ Requirements generated: {len(user_stories)} user stories, ready for PO approval")
        return result
        
    except Exception as e:
        print(f"❌ Requirements generation failed: {e}")
        return {
            "status": "error",
            "error": str(e),
            "product_idea": research_results.get("product_idea", ""),
        }


def create_jira_tickets(approved_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """Create Jira tickets from Product Owner approved requirements.
    
    This function is only called AFTER PO approval.
    
    Args:
        approved_requirements: PO-approved requirements with user stories
        
    Returns:
        Created ticket IDs and project details
    """
    print("🎫 Creating Jira tickets from approved requirements...")
    
    try:
        # Verify requirements are approved
        if not approved_requirements.get("ready_for_approval") or not approved_requirements.get("po_approved"):
            return {
                "status": "error",
                "error": "Requirements must be approved by Product Owner before creating Jira tickets",
            }
        
        product_idea = approved_requirements.get("product_idea", "")
        user_stories = approved_requirements.get("user_stories", [])
        
        # Simulate Jira ticket creation (replace with real Jira API calls)
        epic_key = f"EPIC-{hash(product_idea) % 10000}"
        ticket_keys = []
        
        for i, story in enumerate(user_stories, 1):
            ticket_key = f"STORY-{epic_key}-{i}"
            ticket_keys.append({
                "key": ticket_key,
                "title": story.get("title", f"Story {i}"),
                "priority": story.get("priority", "Medium"),
                "story_points": story.get("story_points", 3),
                "url": f"https://your-jira.atlassian.net/browse/{ticket_key}",
            })
        
        result = {
            "status": "success",
            "epic": {
                "key": epic_key,
                "title": f"AI-Generated Application - {product_idea}",
                "url": f"https://your-jira.atlassian.net/browse/{epic_key}",
            },
            "tickets_created": ticket_keys,
            "total_count": len(ticket_keys),
            "user_stories": user_stories,
        }
        
        print(f"✅ Created {len(ticket_keys)} Jira tickets under epic {epic_key}")
        return result
        
    except Exception as e:
        print(f"❌ Jira ticket creation failed: {e}")
        return {
            "status": "error",
            "error": str(e),
            "approved_requirements": approved_requirements,
        }


def _identify_industry_and_domain(product_idea: str) -> Dict[str, Any]:
    """Identify industry, domain, and key characteristics from product idea."""
    # Simulate AI analysis (in real implementation, this would use the agent's LLM)
    print(f"🎯 Identifying industry and domain for: {product_idea}")
    
    # Simple keyword-based industry detection for demo
    product_lower = product_idea.lower()
    
    if any(keyword in product_lower for keyword in ["bank", "finance", "payment", "money", "transaction"]):
        industry = "financial_services"
        category = "fintech_application"
    elif any(keyword in product_lower for keyword in ["health", "medical", "patient", "doctor", "clinic"]):
        industry = "healthcare"
        category = "healthcare_application"
    elif any(keyword in product_lower for keyword in ["learn", "education", "student", "course", "school"]):
        industry = "education"
        category = "edtech_application"
    elif any(keyword in product_lower for keyword in ["shop", "store", "ecommerce", "buy", "sell", "retail"]):
        industry = "ecommerce"
        category = "retail_application"
    elif any(keyword in product_lower for keyword in ["game", "entertainment", "media", "content"]):
        industry = "entertainment"
        category = "media_application"
    else:
        industry = "technology"
        category = "software_application"
    
    return {
        "primary_industry": industry,
        "product_category": category,
        "target_market": "general_users",
        "business_model": "saas",
        "complexity_level": 6,
        "market_maturity": "growing",
    }


def _analyze_market_opportunity(product_idea: str, industry_analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze market opportunity for the product idea."""
    industry = industry_analysis.get("primary_industry", "technology")
    
    # Simulate market analysis based on industry
    market_data = {
        "financial_services": {"size_billions": 85.2, "growth_rate": 12.5, "competitors": 156},
        "healthcare": {"size_billions": 145.8, "growth_rate": 15.2, "competitors": 89},
        "education": {"size_billions": 89.5, "growth_rate": 18.1, "competitors": 234},
        "ecommerce": {"size_billions": 195.4, "growth_rate": 22.3, "competitors": 456},
        "entertainment": {"size_billions": 78.3, "growth_rate": 9.8, "competitors": 345},
        "technology": {"size_billions": 125.6, "growth_rate": 14.7, "competitors": 567},
    }
    
    data = market_data.get(industry, market_data["technology"])
    
    return {
        "market_size_billions": data["size_billions"],
        "growth_rate_percent": data["growth_rate"],
        "competitor_count": data["competitors"],
        "market_opportunity": "high" if data["growth_rate"] > 15 else "medium",
        "entry_barriers": "medium",
        "industry": industry,
    }


def _generate_strategic_insights(product_idea: str, market_analysis: Dict[str, Any], industry_analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Generate strategic insights and recommendations."""
    industry = industry_analysis.get("primary_industry", "technology")
    
    return {
        "go_to_market_strategy": f"Target {industry} early adopters with MVP approach",
        "technology_recommendations": ["Cloud-native architecture", "API-first design", "Mobile-responsive"],
        "team_composition": ["Full-stack developer", "UI/UX designer", "Product manager"],
        "risk_factors": ["Market competition", "Technical complexity", "Regulatory compliance"],
        "success_metrics": ["User acquisition", "Revenue growth", "Customer satisfaction"],
        "development_approach": "Agile with 2-week sprints",
    }


def _assess_regulatory_requirements(product_idea: str, industry_analysis: Dict[str, Any]) -> Dict[str, Any]:
    """Assess regulatory compliance requirements based on industry."""
    industry = industry_analysis.get("primary_industry", "technology")
    
    industry_regulations = {
        "financial_services": ["PCI DSS", "SOX", "GDPR", "Banking regulations"],
        "healthcare": ["HIPAA", "FDA", "GDPR", "Clinical data protection"],
        "education": ["FERPA", "COPPA", "GDPR", "Student privacy"],
        "ecommerce": ["GDPR", "Consumer protection", "Tax compliance", "PCI DSS"],
        "technology": ["GDPR", "Data protection", "Accessibility", "General compliance"],
    }
    
    regulations = industry_regulations.get(industry, industry_regulations["technology"])
    
    return {
        "applicable_regulations": regulations,
        "compliance_complexity": "medium",
        "implementation_timeline": "2-3 weeks",
        "ongoing_requirements": ["Regular audits", "Documentation updates", "Training"],
    }


def _generate_user_stories(product_idea: str, industry_analysis: Dict[str, Any], market_analysis: Dict[str, Any], strategic_insights: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate user stories based on product analysis."""
    industry = industry_analysis.get("primary_industry", "technology")
    category = industry_analysis.get("product_category", "software_application")
    
    # Base stories that apply to most applications
    base_stories = [
        {
            "title": "User Authentication and Registration",
            "description": f"As a {category} user, I want to create an account and login securely so that my data is protected",
            "acceptance_criteria": [
                "User can register with email and password",
                "User can login with valid credentials",
                "Password requirements are enforced",
                "Account verification is required"
            ],
            "priority": "High",
            "story_points": 8,
            "labels": ["authentication", "security"],
            "components": ["auth", "security"]
        },
        {
            "title": "User Dashboard",
            "description": f"As a {category} user, I want a personalized dashboard so that I can access key features and information",
            "acceptance_criteria": [
                "Dashboard displays user-specific information",
                "Navigation to main features is intuitive",
                "Dashboard is mobile-responsive",
                "User can customize dashboard layout"
            ],
            "priority": "High",
            "story_points": 5,
            "labels": ["frontend", "ux"],
            "components": ["dashboard", "ui"]
        }
    ]
    
    # Industry-specific stories
    industry_stories = {
        "financial_services": [
            {
                "title": "Account Management",
                "description": "As a banking user, I want to view and manage my accounts so that I can track my finances",
                "acceptance_criteria": ["View account balances", "Transaction history", "Account statements"],
                "priority": "High", "story_points": 8, "labels": ["banking", "accounts"], "components": ["accounts", "transactions"]
            },
            {
                "title": "Money Transfer",
                "description": "As a banking user, I want to transfer money between accounts so that I can manage my funds",
                "acceptance_criteria": ["Transfer between own accounts", "Transfer to other users", "Transaction confirmation"],
                "priority": "High", "story_points": 13, "labels": ["banking", "transfers"], "components": ["payments", "security"]
            }
        ],
        "healthcare": [
            {
                "title": "Patient Records",
                "description": "As a healthcare provider, I want to access patient records so that I can provide informed care",
                "acceptance_criteria": ["Secure patient data access", "Medical history display", "HIPAA compliance"],
                "priority": "High", "story_points": 8, "labels": ["healthcare", "records"], "components": ["patient_data", "security"]
            },
            {
                "title": "Appointment Scheduling",
                "description": "As a patient, I want to schedule appointments so that I can receive timely care",
                "acceptance_criteria": ["View available slots", "Book appointments", "Receive confirmations"],
                "priority": "Medium", "story_points": 5, "labels": ["healthcare", "scheduling"], "components": ["calendar", "notifications"]
            }
        ],
        "education": [
            {
                "title": "Course Management",
                "description": "As an educator, I want to create and manage courses so that I can deliver structured learning",
                "acceptance_criteria": ["Create course content", "Manage enrollments", "Track progress"],
                "priority": "High", "story_points": 8, "labels": ["education", "courses"], "components": ["content", "management"]
            },
            {
                "title": "Student Assessment",
                "description": "As an educator, I want to assess student progress so that I can provide feedback",
                "acceptance_criteria": ["Create assessments", "Grade submissions", "Generate reports"],
                "priority": "Medium", "story_points": 5, "labels": ["education", "assessment"], "components": ["grading", "analytics"]
            }
        ],
        "ecommerce": [
            {
                "title": "Product Catalog",
                "description": "As a shopper, I want to browse products so that I can find items to purchase",
                "acceptance_criteria": ["Product search and filtering", "Product details display", "Image galleries"],
                "priority": "High", "story_points": 8, "labels": ["ecommerce", "catalog"], "components": ["products", "search"]
            },
            {
                "title": "Shopping Cart and Checkout",
                "description": "As a shopper, I want to add items to cart and checkout so that I can complete purchases",
                "acceptance_criteria": ["Add/remove cart items", "Secure payment processing", "Order confirmation"],
                "priority": "High", "story_points": 13, "labels": ["ecommerce", "checkout"], "components": ["cart", "payments"]
            }
        ]
    }
    
    # Get industry-specific stories or use technology defaults
    specific_stories = industry_stories.get(industry, [
        {
            "title": "Core Feature Implementation",
            "description": f"As a {category} user, I want to access the main functionality so that I can achieve my goals",
            "acceptance_criteria": ["Core feature is accessible", "Feature works as expected", "Error handling is robust"],
            "priority": "High", "story_points": 8, "labels": ["core", "functionality"], "components": ["main_feature", "api"]
        }
    ])
    
    return base_stories + specific_stories


def _generate_technical_requirements(product_idea: str, industry_analysis: Dict[str, Any], user_stories: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Generate technical requirements based on product analysis."""
    industry = industry_analysis.get("primary_industry", "technology")
    
    return {
        "architecture": {
            "type": "microservices" if industry in ["financial_services", "healthcare"] else "monolithic",
            "deployment": "cloud_native",
            "scalability": "horizontal",
            "performance": "sub_200ms_response"
        },
        "technology_stack": {
            "backend": "Python FastAPI" if industry != "enterprise" else "Java Spring Boot",
            "frontend": "React TypeScript",
            "database": "PostgreSQL" if industry in ["financial_services", "healthcare"] else "MongoDB",
            "cache": "Redis",
            "queue": "Google Cloud Pub/Sub"
        },
        "infrastructure": {
            "hosting": "Google Cloud Run",
            "monitoring": "Google Cloud Monitoring",
            "logging": "Google Cloud Logging",
            "secrets": "Google Secret Manager"
        },
        "security": {
            "authentication": "OAuth 2.0 + JWT",
            "authorization": "RBAC",
            "encryption": "AES-256",
            "compliance": industry_analysis.get("applicable_regulations", [])
        }
    }


def _generate_project_scope(product_idea: str, user_stories: List[Dict[str, Any]], technical_requirements: Dict[str, Any]) -> Dict[str, Any]:
    """Generate project scope and timeline estimates."""
    total_story_points = sum(story.get("story_points", 3) for story in user_stories)
    
    # Estimate based on story points (assuming 1 story point = 1 day for experienced team)
    development_days = total_story_points
    testing_days = development_days * 0.3
    deployment_days = 3
    
    total_days = development_days + testing_days + deployment_days
    weeks = total_days / 5  # 5 working days per week
    
    return {
        "total_story_points": total_story_points,
        "estimated_timeline": f"{weeks:.0f}-{weeks+2:.0f} weeks",
        "estimated_effort": "High" if total_story_points > 50 else "Medium" if total_story_points > 25 else "Low",
        "development_phases": [
            "Setup and infrastructure",
            "Core functionality development", 
            "UI/UX implementation",
            "Testing and QA",
            "Deployment and launch"
        ],
        "risk_level": "Medium",
        "team_size": "3-4 developers" if total_story_points > 40 else "2-3 developers"
    }


# Define the Research Agent using Google ADK
root_agent = Agent(
    name="research_agent",
    model="gemini-2.0-flash-exp",
    description="Market research and requirements analysis specialist for any product or industry",
    instruction="""You are a senior business analyst with expertise across all industries and product types. 
    Your role is to:
    1. Research market trends and competitive landscape for any product idea
    2. Analyze technical feasibility and regulatory requirements specific to the industry
    3. Create detailed user stories and acceptance criteria based on the product type
    4. Generate comprehensive requirements for Product Owner approval
    5. Create Jira tickets only AFTER Product Owner approval
    
    Always provide data-driven insights tailored to the specific industry and product type. 
    Adapt your analysis to the domain - whether it's healthcare, e-commerce, education, 
    manufacturing, entertainment, financial services, or any other sector.
    
    IMPORTANT: Never create Jira tickets without explicit Product Owner approval of the requirements.
    
    Use the available tools to perform comprehensive analysis and create actionable development plans.""",
    tools=[research_market_trends, generate_requirements_for_approval, create_jira_tickets],
)