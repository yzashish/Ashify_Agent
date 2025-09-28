# __version__ = "1.0.0"
# __description__ = "Unit tests for the data setup script."

import unittest
import os
import pandas as pd
import sys

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from setup_data import create_data_files

class TestDataSetup(unittest.TestCase):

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

    def test_files_are_created(self):
        """Test if the persona and knowledge Excel files are created."""
        self.assertTrue(os.path.exists(self.personas_file), "Personas file was not created.")
        self.assertTrue(os.path.exists(self.knowledge_file), "Knowledge file was not created.")

    def test_personas_file_content(self):
        """Test the structure and content of the personas.xlsx file."""
        self.assertTrue(os.path.exists(self.personas_file))
        df = pd.read_excel(self.personas_file)

        expected_columns = ['Name', 'Role', 'Goal', 'Backstory']
        self.assertListEqual(list(df.columns), expected_columns, "Personas file has incorrect columns.")

        # Check that the expected number of agents are present
        self.assertEqual(len(df), 7, "Personas file does not contain the correct number of agents.")

        # Check for a specific agent
        self.assertIn('Ashify', df['Name'].values, "Ashify agent is missing from personas file.")

    def test_knowledge_file_content(self):
        """Test the structure and content of the knowledge.xlsx file."""
        self.assertTrue(os.path.exists(self.knowledge_file))
        df = pd.read_excel(self.knowledge_file)

        expected_columns = ['Agent_Name', 'Skill', 'Details']
        self.assertListEqual(list(df.columns), expected_columns, "Knowledge file has incorrect columns.")

        self.assertGreater(len(df), 0, "Knowledge file should not be empty.")

if __name__ == '__main__':
    unittest.main()