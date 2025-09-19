#!/usr/bin/env python3
"""
Test script to verify agent integration in the autonomous development system.
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_agent_imports():
    """Test that all agents can be imported correctly."""
    print("🧪 Testing agent imports...")
    
    try:
        # Test research agent import
        from research_agent.agent import root_agent as research_agent
        print("✅ Research agent imported successfully")
        print(f"   - Name: {research_agent.name}")
        print(f"   - Model: {research_agent.model}")
        print(f"   - Tools: {len(research_agent.tools)}")
        
        # Test development agent import
        from development_agent.agent import root_agent as development_agent  
        print("✅ Development agent imported successfully")
        print(f"   - Name: {development_agent.name}")
        print(f"   - Model: {development_agent.model}")
        print(f"   - Tools: {len(development_agent.tools)}")
        
        # Test QA agent import
        from qa_agent.agent import root_agent as qa_agent
        print("✅ QA agent imported successfully")
        print(f"   - Name: {qa_agent.name}")
        print(f"   - Model: {qa_agent.model}")
        print(f"   - Tools: {len(qa_agent.tools)}")
        
        # Test orchestrator agent import
        from orchestrator_agent.agent import root_agent as orchestrator_agent
        print("✅ Orchestrator agent imported successfully")
        print(f"   - Name: {orchestrator_agent.name}")
        print(f"   - Model: {orchestrator_agent.model}")
        print(f"   - Tools: {len(orchestrator_agent.tools)}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Agent import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error during import: {e}")
        return False


def test_agent_tools():
    """Test that agent tools are properly defined."""
    print("\n🔧 Testing agent tools...")
    
    try:
        # Test research agent tools
        from research_agent.agent import research_market_trends, generate_requirements_for_approval, create_jira_tickets
        print("✅ Research agent tools available:")
        print("   - research_market_trends")
        print("   - generate_requirements_for_approval") 
        print("   - create_jira_tickets")
        
        # Test development agent tools
        from development_agent.agent import generate_application_code, setup_ci_cd_pipeline, deploy_application
        print("✅ Development agent tools available:")
        print("   - generate_application_code")
        print("   - setup_ci_cd_pipeline")
        print("   - deploy_application")
        
        # Test QA agent tools
        from qa_agent.agent import generate_test_suite, execute_quality_assurance, generate_compliance_report
        print("✅ QA agent tools available:")
        print("   - generate_test_suite")
        print("   - execute_quality_assurance")
        print("   - generate_compliance_report")
        
        # Test orchestrator agent tools
        from orchestrator_agent.agent import coordinate_development_sprint, get_workflow_status, manage_sprint_lifecycle
        print("✅ Orchestrator agent tools available:")
        print("   - coordinate_development_sprint")
        print("   - get_workflow_status")
        print("   - manage_sprint_lifecycle")
        
        return True
        
    except ImportError as e:
        print(f"❌ Tool import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error during tool test: {e}")
        return False


def test_orchestrator_integration():
    """Test that orchestrator can integrate with other agents."""
    print("\n🔗 Testing orchestrator integration...")
    
    try:
        from orchestrator_agent.agent import root_agent as orchestrator
        
        # Test basic workflow status
        print("📊 Testing workflow status...")
        status_result = orchestrator.run("get_workflow_status()")
        print("✅ Workflow status retrieved successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Orchestrator integration test failed: {e}")
        return False


def test_individual_agent_functionality():
    """Test individual agent functionality."""
    print("\n🎯 Testing individual agent functionality...")
    
    try:
        # Test research agent
        print("🔍 Testing research agent...")
        from research_agent.agent import research_market_trends
        result = research_market_trends("Build a simple task management app")
        print(f"✅ Research agent executed successfully: {result['status']}")
        
        # Test development agent
        print("💻 Testing development agent...")
        from development_agent.agent import generate_application_code
        mock_requirements = {
            "product_idea": "Task management app",
            "user_stories": [{"title": "Create tasks", "priority": "High"}],
            "industry_analysis": {"primary_industry": "technology"}
        }
        result = generate_application_code(mock_requirements)
        print(f"✅ Development agent executed successfully: {result['status']}")
        
        # Test QA agent
        print("🧪 Testing QA agent...")
        from qa_agent.agent import generate_test_suite
        mock_dev_output = {
            "architecture_spec": {"backend": "fastapi"},
            "tech_stack_summary": {"backend": ["fastapi"]}
        }
        result = generate_test_suite(mock_dev_output)
        print(f"✅ QA agent executed successfully: {result['status']}")
        
        return True
        
    except Exception as e:
        print(f"❌ Individual agent functionality test failed: {e}")
        return False


def main():
    """Run all integration tests."""
    print("🚀 Starting Autonomous Development System Integration Tests\n")
    
    tests = [
        ("Agent Imports", test_agent_imports),
        ("Agent Tools", test_agent_tools),
        ("Orchestrator Integration", test_orchestrator_integration),
        ("Individual Agent Functionality", test_individual_agent_functionality),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*60}")
        print(f"Running: {test_name}")
        print('='*60)
        
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Test {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print(f"\n{'='*60}")
    print("INTEGRATION TEST SUMMARY")
    print('='*60)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        print("\n🎉 All integration tests passed! The autonomous development system is ready to use.")
        print("\nNext steps:")
        print("1. Configure your Google Cloud project in each agent's .env file")
        print("2. Run individual agents with: cd <agent_name> && adk web")
        print("3. Deploy agents with: cd <agent_name> && adk deploy")
        print("4. Test the full workflow with the orchestrator agent")
    else:
        print(f"\n⚠️  {len(results) - passed} test(s) failed. Please check the errors above.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())