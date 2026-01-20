class LeadNurturingAgent:
    def __init__(self):
        self.steps = [
            "Send intro email",
            "Schedule demo",
            "Follow up after 3 days",
            "Offer discount"
        ]

    def execute_plan(self):
        for step in self.steps:
            print(f"Executing: {step}")

agent = LeadNurturingAgent()
agent.execute_plan()
