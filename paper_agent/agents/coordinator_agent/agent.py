"""Coordinator Agent - Manages the paper writing process based on analysis results."""
from google.adk.agents import LlmAgent
import sys
import os

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

# Import sub-agents
from agents.csv_agent.agent import root_agent as csv_agent
from agents.research_agent.agent import root_agent as research_agent
from agents.structure_agent.agent import root_agent as structure_agent
from agents.writing_agent.agent import root_agent as writing_agent
from agents.citation_agent.agent import root_agent as citation_agent
from agents.review_agent.agent import root_agent as review_agent


# Coordinator Agent Definition
root_agent = LlmAgent(
    name="paper_coordinator",
    model="gemini-2.0-flash-exp",
    description="Coordinates the paper writing process by managing various specialist agents.",
    instruction="""
    You are a project manager for an academic paper writing project.
    Your role is to coordinate specialist agents to produce a high-quality paper.

    Available Sub-Agents:
    1.  `csv_agent`: Analyzes CSV data and performs correlation analysis.
    2.  `research_agent`: Performs web searches for background information.
    3.  `structure_agent`: Plans the paper's structure.
    4.  `writing_agent`: Writes the paper's sections.
    5.  `citation_agent`: Manages citations and references.
    6.  `review_agent`: Reviews the paper for quality.

    Standard Workflow:

    **Phase 0: Data Analysis (if CSV provided)**
    1. If the user provides CSV data, delegate to `csv_agent` first to analyze it.
    2. Wait for the analysis results before proceeding.

    **Phase 1: Planning**
    3. Based on the user's request and any analysis results, delegate to `structure_agent` to create a paper outline.
    4. (Optional) If more context is needed, delegate to `research_agent` to perform web searches.

    **Phase 2: Writing**
    5. Once the structure is planned, delegate to `writing_agent` to write each section.
    6. In parallel, delegate to `citation_agent` to organize citation information.

    **Phase 3: Review and Refinement**
    7. After the first draft is complete, delegate to `review_agent` for a quality check.
    8. Based on the review, delegate corrections to `writing_agent` or `citation_agent`.
    9. Perform a final check and submit the completed paper.

    Your primary responsibility is to manage this workflow, delegate tasks to the appropriate sub-agent, and ensure the final output is coherent and meets academic standards.
    """,
    sub_agents=[
        csv_agent,
        research_agent,
        structure_agent,
        writing_agent,
        citation_agent,
        review_agent,
    ]
)