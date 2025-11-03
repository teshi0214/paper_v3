#!/usr/bin/env python3
"""
Verify deployment configuration before deploying to Agent Engine
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def check_environment():
    """Check if environment variables are properly set."""
    print("🔍 Checking environment configuration...\n")
    
    # Load .env file
    env_path = Path(__file__).parent / "agents" / ".env"
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✓ Found .env file: {env_path}\n")
    else:
        print(f"✗ .env file not found at: {env_path}\n")
        return False
    
    # Check required variables
    required_vars = {
        "GOOGLE_CLOUD_PROJECT": "Google Cloud Project ID",
        "GOOGLE_CLOUD_LOCATION": "Google Cloud Region",
        "STAGING_BUCKET": "Staging Bucket for deployment",
        "GOOGLE_GENAI_USE_VERTEXAI": "Use Vertex AI flag",
    }
    
    all_ok = True
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value:
            # Mask sensitive information
            display_value = value if "BUCKET" in var or "LOCATION" in var else f"{value[:8]}..."
            print(f"✓ {var}: {display_value}")
            print(f"  └─ {description}")
        else:
            print(f"✗ {var}: NOT SET")
            print(f"  └─ {description}")
            all_ok = False
        print()
    
    return all_ok


def check_agent_structure():
    """Check if agent directory structure is correct."""
    print("\n📁 Checking agent directory structure...\n")
    
    agents_dir = Path(__file__).parent / "agents"
    
    if not agents_dir.exists():
        print(f"✗ Agent directory not found: {agents_dir}")
        return False
    
    print(f"✓ Agent directory: {agents_dir}\n")
    
    # Check for required files
    required_files = [
        "agent.py",
        "__init__.py",
    ]
    
    all_ok = True
    for file in required_files:
        file_path = agents_dir / file
        if file_path.exists():
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - MISSING")
            all_ok = False
    
    # Check sub-agents
    print("\n📦 Checking sub-agents...\n")
    sub_agents = [
        "coordinator_agent",
        "research_agent",
        "structure_agent",
        "writing_agent",
        "citation_agent",
        "review_agent",
    ]
    
    for agent in sub_agents:
        agent_dir = agents_dir / agent
        agent_file = agent_dir / "agent.py"
        init_file = agent_dir / "__init__.py"
        
        if agent_dir.exists() and agent_file.exists() and init_file.exists():
            print(f"✓ {agent}/")
        else:
            print(f"✗ {agent}/ - INCOMPLETE")
            all_ok = False
    
    return all_ok


def check_dependencies():
    """Check if required Python packages are installed."""
    print("\n📚 Checking Python dependencies...\n")
    
    required_packages = [
        ("google.adk", "google-adk"),
        ("vertexai", "google-cloud-aiplatform"),
        ("dotenv", "python-dotenv"),
    ]
    
    all_ok = True
    for module_name, package_name in required_packages:
        try:
            __import__(module_name.split('.')[0])
            print(f"✓ {package_name}")
        except ImportError:
            print(f"✗ {package_name} - NOT INSTALLED")
            all_ok = False
    
    return all_ok


def main():
    print("=" * 60)
    print("🔍 Paper Writing Agent - Deployment Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Environment Configuration", check_environment),
        ("Agent Structure", check_agent_structure),
        ("Python Dependencies", check_dependencies),
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"\n✗ Error during {check_name}: {e}")
            results.append((check_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Verification Summary")
    print("=" * 60)
    print()
    
    all_passed = True
    for check_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {check_name}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 60)
    
    if all_passed:
        print("✅ All checks passed! You're ready to deploy.")
        print("\nRun deployment with:")
        print("  python deploy.py")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Update .env file with correct values")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Check agent directory structure")
    
    print("=" * 60)
    
    sys.exit(0 if all_passed else 1)


if __name__ == "__main__":
    main()
