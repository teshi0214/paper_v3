#!/usr/bin/env python3
"""
Deploy ADK agents to Vertex AI Agent Engine

This script deploys the paper writing agent system to Google Cloud's
Vertex AI Agent Engine for production use.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import subprocess
import argparse


def load_environment():
    """Load environment variables from .env file."""
    env_path = Path(__file__).parent / "agents" / ".env"
    if not env_path.exists():
        env_path = Path(__file__).parent / ".env"
    
    if env_path.exists():
        load_dotenv(env_path)
        print(f"✓ Loaded environment from {env_path}")
    else:
        print("⚠ Warning: No .env file found")
    
    # Verify required environment variables
    required_vars = [
        "GOOGLE_CLOUD_PROJECT",
        "GOOGLE_CLOUD_LOCATION",
        "STAGING_BUCKET"
    ]
    
    missing_vars = [var for var in required_vars if not os.getenv(var)]
    if missing_vars:
        print(f"✗ Error: Missing required environment variables: {', '.join(missing_vars)}")
        sys.exit(1)
    
    return {
        "project": os.getenv("GOOGLE_CLOUD_PROJECT"),
        "location": os.getenv("GOOGLE_CLOUD_LOCATION"),
        "staging_bucket": os.getenv("STAGING_BUCKET"),
    }


def check_gcloud_auth():
    """Check if gcloud is authenticated."""
    try:
        result = subprocess.run(
            ["gcloud", "auth", "list", "--filter=status:ACTIVE", "--format=value(account)"],
            capture_output=True,
            text=True,
            check=True
        )
        if result.stdout.strip():
            print(f"✓ Authenticated as: {result.stdout.strip()}")
            return True
        else:
            print("✗ No active gcloud authentication found")
            return False
    except subprocess.CalledProcessError:
        print("✗ Failed to check gcloud authentication")
        return False
    except FileNotFoundError:
        print("✗ gcloud CLI not found. Please install Google Cloud SDK")
        return False


def set_gcloud_project(project_id):
    """Set the active gcloud project."""
    try:
        subprocess.run(
            ["gcloud", "config", "set", "project", project_id],
            check=True,
            capture_output=True
        )
        print(f"✓ Set gcloud project to: {project_id}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to set gcloud project: {e}")
        return False


def enable_required_apis(project_id):
    """Enable required Google Cloud APIs."""
    required_apis = [
        "aiplatform.googleapis.com",
        "cloudbuild.googleapis.com",
        "storage.googleapis.com",
    ]
    
    print("\n📦 Enabling required APIs...")
    for api in required_apis:
        try:
            subprocess.run(
                ["gcloud", "services", "enable", api, "--project", project_id],
                check=True,
                capture_output=True
            )
            print(f"  ✓ Enabled: {api}")
        except subprocess.CalledProcessError as e:
            print(f"  ✗ Failed to enable {api}: {e}")
            return False
    
    return True


def deploy_to_agent_engine(agent_dir, env_config, agent_name="paper-writing-agent"):
    """Deploy agent to Vertex AI Agent Engine using ADK CLI."""
    
    print(f"\n🚀 Deploying agent to Vertex AI Agent Engine...")
    print(f"   Agent directory: {agent_dir}")
    print(f"   Project: {env_config['project']}")
    print(f"   Location: {env_config['location']}")
    print(f"   Staging bucket: {env_config['staging_bucket']}")
    
    # Change to agent directory
    original_dir = os.getcwd()
    os.chdir(agent_dir)
    
    try:
        # Deploy using ADK CLI
        cmd = [
            "adk", "deploy", "agent_engine",
            ".",  # Current directory (agent directory)
            "--project", env_config['project'],
            "--region", env_config['location'],
            "--staging_bucket", env_config['staging_bucket'],
            "--trace_to_cloud",
        ]
        
        print(f"\n🔧 Running deployment command...")
        print(f"   Command: {' '.join(cmd)}")
        
        result = subprocess.run(
            cmd,
            check=True,
            text=True,
            capture_output=False  # Show output in real-time
        )
        
        print(f"\n✓ Successfully deployed agent to Agent Engine!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Deployment failed: {e}")
        return False
    except FileNotFoundError:
        print("\n✗ ADK CLI not found. Please install it with: pip install google-adk")
        return False
    finally:
        os.chdir(original_dir)


def deploy_with_python_sdk(agent_dir, env_config, agent_name="paper-writing-agent"):
    """Alternative deployment method using Python SDK."""
    
    print(f"\n🚀 Deploying agent using Python SDK...")
    
    try:
        # Import required modules
        from vertexai import agent_engines
        import vertexai
        
        # Initialize Vertex AI
        vertexai.init(
            project=env_config['project'],
            location=env_config['location'],
            staging_bucket=env_config['staging_bucket']
        )
        
        # Import the agent
        sys.path.insert(0, str(Path(agent_dir).parent))
        from agents.agent import root_agent
        
        print(f"   Agent loaded: {root_agent.name}")
        
        # Create AdkApp
        from vertexai.agent_engines import AdkApp
        app = AdkApp(agent=root_agent)
        
        # Deploy
        print(f"   Deploying to Agent Engine...")
        deployed_app = app.deploy(
            display_name=agent_name,
        )
        
        print(f"\n✓ Successfully deployed agent!")
        print(f"   Resource name: {deployed_app.resource_name}")
        
        return True
        
    except ImportError as e:
        print(f"\n✗ Import error: {e}")
        print("   Please install required packages: pip install google-cloud-aiplatform[agent_engines,adk]")
        return False
    except Exception as e:
        print(f"\n✗ Deployment failed: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="Deploy paper writing agent to Vertex AI Agent Engine"
    )
    parser.add_argument(
        "--agent-dir",
        default="agents",
        help="Path to agent directory (default: agents)"
    )
    parser.add_argument(
        "--method",
        choices=["cli", "sdk"],
        default="cli",
        help="Deployment method: 'cli' (ADK CLI) or 'sdk' (Python SDK) (default: cli)"
    )
    parser.add_argument(
        "--skip-checks",
        action="store_true",
        help="Skip authentication and API checks"
    )
    parser.add_argument(
        "--agent-name",
        default="paper-writing-agent",
        help="Name for the deployed agent (default: paper-writing-agent)"
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("📝 Paper Writing Agent - Deployment to Agent Engine")
    print("=" * 60)
    
    # Load environment configuration
    print("\n1️⃣ Loading environment configuration...")
    env_config = load_environment()
    
    if not args.skip_checks:
        # Check gcloud authentication
        print("\n2️⃣ Checking gcloud authentication...")
        if not check_gcloud_auth():
            print("\n   Please authenticate with: gcloud auth login")
            sys.exit(1)
        
        # Set gcloud project
        print("\n3️⃣ Setting gcloud project...")
        if not set_gcloud_project(env_config['project']):
            sys.exit(1)
        
        # Enable required APIs
        print("\n4️⃣ Enabling required APIs...")
        if not enable_required_apis(env_config['project']):
            sys.exit(1)
    else:
        print("\n⚠ Skipping authentication and API checks")
    
    # Get agent directory
    agent_dir = Path(args.agent_dir).resolve()
    if not agent_dir.exists():
        print(f"\n✗ Agent directory not found: {agent_dir}")
        sys.exit(1)
    
    # Deploy
    print("\n5️⃣ Deploying agent...")
    if args.method == "cli":
        success = deploy_to_agent_engine(agent_dir, env_config, args.agent_name)
    else:
        success = deploy_with_python_sdk(agent_dir, env_config, args.agent_name)
    
    if success:
        print("\n" + "=" * 60)
        print("✅ Deployment completed successfully!")
        print("=" * 60)
        print(f"\nYour agent is now deployed to Agent Engine.")
        print(f"Project: {env_config['project']}")
        print(f"Location: {env_config['location']}")
        print(f"\nYou can manage your agents at:")
        print(f"https://console.cloud.google.com/vertex-ai/agent-engine")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("❌ Deployment failed")
        print("=" * 60)
        sys.exit(1)


if __name__ == "__main__":
    main()
