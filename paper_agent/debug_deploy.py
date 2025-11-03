#!/usr/bin/env python3
"""
Debug version of deploy script with verbose output
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment
env_path = Path(__file__).parent / "agents" / ".env"
load_dotenv(env_path)

print("=" * 60)
print("🔍 Debug Deployment Information")
print("=" * 60)
print()

# Check environment
print("📋 Environment Variables:")
print(f"  GOOGLE_CLOUD_PROJECT: {os.getenv('GOOGLE_CLOUD_PROJECT')}")
print(f"  GOOGLE_CLOUD_LOCATION: {os.getenv('GOOGLE_CLOUD_LOCATION')}")
print(f"  STAGING_BUCKET: {os.getenv('STAGING_BUCKET')}")
print(f"  GOOGLE_GENAI_USE_VERTEXAI: {os.getenv('GOOGLE_GENAI_USE_VERTEXAI')}")
print()

# Check agent directory
agents_dir = Path(__file__).parent / "agents"
print(f"📁 Agent Directory: {agents_dir}")
print(f"  Exists: {agents_dir.exists()}")
print()

# Check required files
print("📄 Required Files:")
for file in ["agent.py", "__init__.py", "requirements.txt"]:
    file_path = agents_dir / file
    exists = "✓" if file_path.exists() else "✗"
    print(f"  {exists} {file}")
print()

# Check agent.py content
agent_file = agents_dir / "agent.py"
if agent_file.exists():
    print("🔍 Checking agent.py:")
    with open(agent_file, 'r') as f:
        content = f.read()
        has_root_agent = "root_agent" in content
        print(f"  Contains 'root_agent': {'✓' if has_root_agent else '✗'}")
        
        # Find root_agent definition
        for i, line in enumerate(content.split('\n'), 1):
            if 'root_agent' in line and '=' in line:
                print(f"  Line {i}: {line.strip()}")
print()

# Check sub-agents
print("📦 Sub-Agents:")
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
    
    status = "✓" if (agent_dir.exists() and agent_file.exists() and init_file.exists()) else "✗"
    print(f"  {status} {agent}/")
print()

# Try importing the agent
print("🔧 Attempting to import agent...")
try:
    sys.path.insert(0, str(agents_dir.parent))
    from agents.agent import root_agent
    print(f"  ✓ Successfully imported root_agent")
    print(f"  Agent name: {root_agent.name}")
    print(f"  Agent type: {type(root_agent).__name__}")
    if hasattr(root_agent, 'sub_agents'):
        print(f"  Sub-agents: {len(root_agent.sub_agents)}")
except Exception as e:
    print(f"  ✗ Failed to import: {e}")
    import traceback
    traceback.print_exc()

print()
print("=" * 60)
print("Use this information to diagnose deployment issues")
print("=" * 60)
