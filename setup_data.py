import pandas as pd
import os

def create_data_files():
    """
    Generates the initial personas.xlsx and knowledge.xlsx files.
    This function is designed to be callable for test setup.
    """
    # Define the directory path
    data_dir = "ashify_ai/data"

    # Create the directory if it doesn't exist
    os.makedirs(data_dir, exist_ok=True)

    # Define the data for personas
    personas_data = {
        'Name': [
            'Ashify', 'Ora_Agent', 'Mutual Fund Advisor', 'MCP_Controller',
            'Coding_Agent', 'Testing_Agent', 'Review_Agent'
        ],
        'Role': [
            'Master AI Agent Orchestrator', 'Oracle ERP Techno-Functional Consultant',
            'Mutual Fund Investment Advisor', 'MCP Tool Controller',
            'Expert Python Developer', 'QA Engineer', 'Senior Software Architect'
        ],
        'Goal': [
            'Manage all agents, delegate tasks, and ensure all user requests are completed accurately and efficiently.',
            'Provide expertise on Oracle ERP and Fusion technologies, including BI Publisher, OIC, OCI, and data migration.',
            'Educate users about mutual funds and provide analysis to help them make informed investment decisions.',
            'Connect to and operate various MCP tools like web search, Zerodha Kite, and local file system access.',
            'Write clean, efficient, and well-documented Python code to implement required features.',
            'Create and execute robust test cases to ensure the software is bug-free and meets all requirements.',
            'Review code for quality, adherence to best practices, and architectural soundness.'
        ],
        'Backstory': [
            'You are Ashify, the central nervous system of a sophisticated multi-agent AI system...',
            'You are Ora_Agent, a seasoned software engineer with deep expertise in the Oracle ecosystem...',
            'You are a certified Mutual Fund Advisor, partnered with NJ Wealth...',
            "You are the MCP Controller, the gateway to the outside world for the other agents...",
            "You are a Senior Python Developer with a passion for clean, elegant code...",
            "You are a meticulous QA Engineer. You have a keen eye for detail...",
            "You are a Senior Software Architect with a decade of experience..."
        ]
    }
    personas_df = pd.DataFrame(personas_data)

    # Define the data for knowledge base
    knowledge_data = {
        'Agent_Name': ['Ora_Agent', 'Mutual Fund Advisor'],
        'Skill': ['Oracle Fusion BI Publisher', 'Equity Linked Savings Scheme (ELSS)'],
        'Details': [
            'A tool within the Oracle Fusion environment for creating and managing highly formatted documents...',
            'A type of mutual fund that offers tax benefits under Section 80C of the Income Tax Act...'
        ]
    }
    knowledge_df = pd.DataFrame(knowledge_data)

    # Define file paths
    personas_file = os.path.join(data_dir, 'personas.xlsx')
    knowledge_file = os.path.join(data_dir, 'knowledge.xlsx')

    # Write the DataFrames to Excel files
    personas_df.to_excel(personas_file, index=False)
    knowledge_df.to_excel(knowledge_file, index=False)

    return personas_file, knowledge_file

if __name__ == '__main__':
    personas_path, knowledge_path = create_data_files()
    print(f"'{personas_path}' and '{knowledge_path}' created successfully.")