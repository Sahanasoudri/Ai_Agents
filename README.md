This project contains simple Python implementations of different AI agent patterns used in modern business environments.
Each file demonstrates a specific agent type with a minimal working example.
Folder Structure
Ai_Agents/
│
├── reactive_agent.py
├── rule_based_agent.py
├── goal_oriented_agent.py
├── utility_based_agent.py
├── learning_agent.py
├── multi_agent.py
Agent Files Overview
1. reactive_agent.py

Type: Reactive Agent
Description:
Responds instantly to user input without memory.
Example: FAQ chatbot.

2. rule_based_agent.py

Type: Rule-Based Agent
Description:
Uses predefined if–else rules to make decisions.
Example: Invoice approval system.

3. goal_oriented_agent.py

Type: Goal-Oriented Agent
Description:
Executes a sequence of steps to reach a goal.
Example: Sales lead nurturing.

4. utility_based_agent.py

Type: Utility-Based Agent
Description:
Chooses the best action by maximizing a utility function.
Example: Dynamic pricing agent.

5. learning_agent.py

Type: Learning Agent
Description:
Uses machine learning to improve decisions.
Example: Fraud detection.

Dependencies:

pip install scikit-learn numpy

6. multi_agent.py

Type: Multi-Agent System
Description:
Multiple specialized agents collaborate.
Example: Inventory + demand + procurement.

How to Run the Files
Step 1: Check Python Installation
python --version
Step 2: Run Any Agent File
python reactive_agent.py
python rule_based_agent.py
python goal_oriented_agent.py
python utility_based_agent.py
python learning_agent.py
python multi_agent.py

Requirements
Python 3.9+
VS Code (recommended)
Libraries:
numpy
scikit-learn

Author
Sahana

Notes

These are conceptual examples, not production systems.
Intended for learning AI agent patterns and Python-based agent design.
Can be extended with:
Persistent memory
Logging
Databases
Async workflows