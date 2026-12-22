from typing import List

from agents import Agent, Runner
from mcp.server.mcpserver import MCPServer
from pydantic import BaseModel

from ollama_config import init_ollama_with_tracing
# Initialize Ollama + OpenAI tracing
init_ollama_with_tracing()

# Create an MCP server
mcp = MCPServer("Research Tools")

# Agent Instructions
instructions = """
You are a research planning assistant.

**TASK INSTRUCTIONS**
- You will be given a research topic.
- Your task is to provide a plan on how to research this topic.
- Output 5 concise tasks (5 words or less) to your plan.
"""

class ResearchPlanModel(BaseModel):
    tasks: List[str]
    """A list of tasks to perform for research."""

@mcp.tool()
async def get_research_plan(subject: str) -> ResearchPlanModel:
    try:
        agent = Agent(
            name="Research Planner",
            instructions=instructions,
            output_type=ResearchPlanModel,
        )       

        result = await Runner.run(
            agent,
            input=subject,
        )

        return result.final_output
    except Exception as e:
        return ResearchPlanModel(tasks=[str(e)])


if __name__ == "__main__":
    mcp.run(transport="sse")
