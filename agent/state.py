# # # state.py

# # class AgentState:

# #     def __init__(self):

# #         self.role = ""

# #         self.current_skills = []

# #         self.required_skills = []

# #         self.missing_skills = []

# #         self.roadmap = ""

# #         self.resources = ""

# #         self.projects = ""

# #         self.validation = ""

# #         self.report_file = ""



# class AgentState:
    
#     def __init__(self):

#         # User Input
#         self.role = ""
#         self.current_skills = []

#         # Skill Analysis
#         self.required_skills = []
#         self.missing_skills = []

#         # Decision Agent
#         self.learning_path = ""

#         # Roadmap
#         self.roadmap = ""

#         # Resources
#         self.resources = ""

#         # Projects
#         self.projects = ""

#         # Validation
#         self.validation = ""
#         self.validator_feedback = ""

#         # Retry Information
#         self.retry_count = 0
#         self.max_retry = 3

#         # Output File
#         self.report_file = ""



from typing import TypedDict

class AgentState(TypedDict):
    role: str
    current_skills: list[str]
    required_skills: list[str]
    missing_skills: list[str]
    learning_path: str
    roadmap: str
    resources: str
    projects: str
    validation: str
    validator_feedback: str
    retry_count: int
    max_retry: int
    report_file: str