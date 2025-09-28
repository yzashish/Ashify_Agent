# __version__ = "1.0.0"
# __description__ = "Unit tests for the agent creation process."

import unittest
import os
import sys
from unittest.mock import patch
from crewai import Agent

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from ashify_ai.agents.crew_agents import create_crew_agents
from setup_data import create_data_files

class TestAgentCreation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Set up the test environment for the entire class."""
        # Create the data files once for all tests in this class
        cls.personas_file, cls.knowledge_file = create_data_files()

    @classmethod
    def tearDownClass(cls):
        """Clean up the generated files after all tests in this class."""
        if os.path.exists(cls.personas_file):
            os.remove(cls.personas_file)
        if os.path.exists(cls.knowledge_file):
            os.remove(cls.knowledge_file)

    def test_agent_creation_from_file(self):
        """Test if agents are created successfully from the Excel file."""
        agents = create_crew_agents(self.personas_file)
        self.assertIsNotNone(agents, "Agent creation returned None.")
        self.assertIsInstance(agents, dict, "Agents should be returned as a dictionary.")
        self.assertEqual(len(agents), 7, "Expected 7 agents to be created.")

    def test_specific_agent_properties(self):
        """Test if a specific agent has the correct properties."""
        agents = create_crew_agents(self.personas_file)
        self.assertIn('Coding_Agent', agents, "Coding_Agent not found in created agents.")

        coding_agent = agents['Coding_Agent']
        self.assertIsInstance(coding_agent, Agent, "Object is not a CrewAI Agent.")
        self.assertEqual(coding_agent.role, 'Expert Python Developer')
        self.assertIn('well-documented Python code', coding_agent.goal)

    def test_tool_assignment(self):
        """Test if tools are assigned correctly to the agents."""
        agents = create_crew_agents(self.personas_file)

        mcp_controller = agents.get('MCP_Controller')
        self.assertIsNotNone(mcp_controller, "MCP_Controller agent not found.")
        self.assertEqual(len(mcp_controller.tools), 3, "MCP_Controller should have 3 tools.")

        review_agent = agents.get('Review_Agent')
        self.assertIsNotNone(review_agent, "Review_Agent agent not found.")
        self.assertEqual(len(review_agent.tools), 1, "Review_Agent should have 1 tool.")
        self.assertEqual(review_agent.tools[0].name, "Local File Access")

    def test_file_not_found_error(self):
        """Test the behavior when the personas file is not found."""
        with patch('builtins.print') as mocked_print:
            agents = create_crew_agents('non_existent_file.xlsx')
            self.assertEqual(len(agents), 0, "Should return an empty dict if file is not found.")
            mocked_print.assert_called_with("Error: Personas file not found at non_existent_file.xlsx")

if __name__ == '__main__':
    unittest.main()