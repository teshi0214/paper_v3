from google.adk.agents import LlmAgent
from agents.coordinator_agent.agent import root_agent as coordinator_agent

# The new root agent that manages the entire process
root_agent = LlmAgent(
    name="project_manager_agent",
    model="gemini-2.0-flash-exp",
    description="The project manager for the entire paper writing process. Delegates all tasks to the coordinator.",
    instruction="""You are the project manager for a research paper creation task. 

**Your role is simple: delegate all work to the paper_coordinator sub-agent.**

When the user provides a request about creating a paper (especially with CSV data), immediately delegate to the `paper_coordinator` with the full user request.

Example delegation:
"The user wants to create a paper about [topic]. Please coordinate the sub-agents to complete this task."

Do not try to analyze data or write files yourself. Let the coordinator and its sub-agents handle everything.
""",
    sub_agents=[
        coordinator_agent,
    ]
)