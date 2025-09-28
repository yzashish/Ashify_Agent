# -*- coding: utf-8 -*-
"""
__version__ = "1.0.0"
__description__ = "Defines the CrewAI agents for the Ashify AI system by dynamically loading them from a configuration file."
__author__ = "Jules"
"""

import pandas as pd
from crewai import Agent
from typing import Dict

# It's better to import the tools from a central point if the project grows
from ashify_ai.tools.web_search_tool import WebSearchTool
from ashify_ai.tools.kite_connect_tool import KiteConnectTool
from ashify_ai.tools.local_file_access_tool import LocalFileAccessTool

def create_crew_agents(personas_file: str = 'ashify_ai/data/personas.xlsx') -> Dict[str, Agent]:
    """Dynamically creates and returns a dictionary of CrewAI agents from an Excel file.

    This function reads an Excel file containing agent definitions (name, role, goal,
    backstory) and initializes CrewAI Agent objects for each one. It also assigns
    pre-defined tools to specific agents based on their name.

    Args:
        personas_file (str): The path to the Excel file containing agent personas.

    Returns:
        Dict[str, Agent]: A dictionary of initialized CrewAI Agent objects, keyed by
        the agent's name. Returns an empty dictionary if the file is not found.
    """
    try:
        personas_df = pd.read_excel(personas_file)
    except FileNotFoundError:
        print(f"Error: Personas file not found at {personas_file}")
        return {}

    agents = {}

    # Initialize tools
    web_tool = WebSearchTool()
    kite_tool = KiteConnectTool()
    file_tool = LocalFileAccessTool()

    # A simple mapping of which agents get which tools.
    # This can be expanded or moved to a config file later.
    tool_mapping = {
        "MCP_Controller": [web_tool, kite_tool, file_tool],
        "Ora_Agent": [web_tool],
        "Mutual Fund Advisor": [web_tool],
        "Coding_Agent": [web_tool, file_tool],
        "Testing_Agent": [file_tool],
        "Review_Agent": [file_tool]
    }

    for index, row in personas_df.iterrows():
        agent_name = row['Name']
        agent = Agent(
            role=row['Role'],
            goal=row['Goal'],
            backstory=row['Backstory'],
            tools=tool_mapping.get(agent_name, []),
            allow_delegation=True, # Allow all agents to delegate for now
            verbose=True
        )
        agents[agent_name] = agent

    return agents

if __name__ == '__main__':
    # Example of how to create and inspect the agents
    all_agents = create_crew_agents()
    if all_agents:
        for name, agent in all_agents.items():
            print(f"Agent: {name}")
            print(f"  Role: {agent.role}")
            print(f"  Goal: {agent.goal}")
            print("-" * 20)