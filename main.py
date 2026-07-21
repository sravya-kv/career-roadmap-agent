

# # from agent.skill_agent import discover_skills
# # from agent.gap_agent import find_skill_gap
# # from agent.roadmap_agent import generate_roadmap
# # from agent.resource_agents import get_resources
# # from agent.project_agent import generate_projects
# # from agent.validation_agent import validate_roadmap
# # from agent.save_agent import save_roadmap
# # from agent.state import AgentState


# # print("=" * 50)
# # print("CAREER ROADMAP AGENT")
# # print("=" * 50)


# # state = AgentState()

# # role = input("\nEnter Target Role: ")

# # state.role = role

# # current_skills_input = input("\nEnter Current Skills (comma separated or None): ").strip()

# # if (
# #     current_skills_input == ""
# #     or current_skills_input.lower() == "none"
# # ):
# #     current_skills = [] 
 
# # else:
# #     current_skills = [
# #         skill.strip()
# #         for skill in current_skills_input.split(",")
# #     ]

# # state.current_skills = current_skills

# # print("\n[Skill Agent Running...]")

# # state.required_skills = discover_skills(state.role)

# # print("\nRequired Skills:\n")

# # for skill in state.required_skills:
# #     print("-", skill)


# # if len(state.current_skills) == 0:
    
# #     print("\n[Decision Agent]")
# #     print("No skills provided")
# #     print("Skipping Gap Agent")

# #     state.missing_skills = state.required_skills
    
# # else:

# #     print("\n[Gap Agent Running...]")

# #     state.missing_skills = find_skill_gap(
# #     state.current_skills,
# #     state.required_skills
# # )
    
# #     print("\nDEBUG")
# #     print("\nMissing Skills:\n")

# #     for skill in state.missing_skills:
# #         print("-", skill)

# # print("\n[Roadmap Agent Running...]")

# # state.roadmap = generate_roadmap(
# #     state.role,
# #     state.missing_skills
# # )


# # print("\n")
# # print("=" * 50)
# # print("ROADMAP")
# # print("=" * 50)

# # print(state.roadmap)

# # print("\n[Resource Agent Running...]\n")

# # state.resources = get_resources(
# #     state.missing_skills
# # )

# # print("=" * 50)
# # print("LEARNING RESOURCES")
# # print("=" * 50)

# # print(state.resources)
    
# # print("\n[Project Agent Running...]\n")

# # state.projects = generate_projects(
# #     state.role
# # )

# # print("=" * 50)
# # print("PROJECT RECOMMENDATIONS")
# # print("=" * 50)

# # print(state.projects)


# # print("\n[Validation Agent Running...]\n")

# # state.validation = validate_roadmap(
# #     state.roadmap
# # )

# # print("=" * 50)
# # print("VALIDATED ROADMAP")
# # print("=" * 50)

# # print(state.validation)

# # state.report_file = save_roadmap( 
# #     state.role,
# #     state.roadmap
# # )

# # print(
# #     f"\nRoadmap saved as: {state.report_file}"
# # )




# # from agent.supervisor_agent import run

# # run()


# from agent.graph import graph
# from agent.state import AgentState

# state = AgentState()

# print("=" * 50)
# print("CAREER ROADMAP AGENT")
# print("=" * 50)

# state.role = input("\nEnter Target Role: ")

# current_skills = input(
#     "\nEnter Current Skills (comma separated or None): "
# ).strip()

# if current_skills == "" or current_skills.lower() == "none":
#     state.current_skills = []
# else:
#     state.current_skills = [
#         skill.strip()
#         for skill in current_skills.split(",")
#     ]

# result = graph.invoke(state)

# print("\n")
# print("=" * 50)
# print("WORKFLOW COMPLETED")
# print("=" * 50)

# # print(result)




from agent.graph import graph
from agent.state import AgentState

print("=" * 50)
print("CAREER ROADMAP AGENT")
print("=" * 50)

state: AgentState = {
    "role": "",
    "current_skills": [],
    "required_skills": [],
    "missing_skills": [],
    "learning_path": "",
    "roadmap": "",
    "resources": "",
    "projects": "",
    "validation": "",
    "validator_feedback": "",
    "retry_count": 0,
    "max_retry": 3,
    "report_file": ""
}

state["role"] = input("\nEnter Target Role: ")

current_skills = input(
    "\nEnter Current Skills (comma separated or None): "
).strip()

if current_skills == "" or current_skills.lower() == "none":
    state["current_skills"] = []
else:
    state["current_skills"] = [
        skill.strip()
        for skill in current_skills.split(",")
    ]

result = graph.invoke(state)

print("\n")
print("=" * 50)
print("REQUIRED SKILLS")
print("=" * 50)

for skill in result["required_skills"]:
    print("-", skill)

if len(result["current_skills"]) == 0:
    
    print("\n")
    print("=" * 50)
    print("BEGINNER LEARNING SKILLS")
    print("=" * 50)

    print("No current skills provided.")
    print("The following are the skills you should learn:\n")

    for skill in result["required_skills"]:
        print("-", skill)

else:

    print("\n")
    print("=" * 50)
    print("MISSING SKILLS")
    print("=" * 50)

    for skill in result["missing_skills"]:
        print("-", skill)


print("\n")
print("=" * 50)
print("LEARNING PATH")
print("=" * 50)

print(result["learning_path"])


print("\n")
print("=" * 50)
print("ROADMAP")
print("=" * 50)

print(result["roadmap"])


print("\n")
print("=" * 50)
print("LEARNING RESOURCES")
print("=" * 50)

print(result["resources"])


print("\n")
print("=" * 50)
print("PROJECT RECOMMENDATIONS")
print("=" * 50)

print(result["projects"])


print("\n")
print("=" * 50)
print("ROADMAP VALIDATION")
print("=" * 50)

print(result["validation"])


# print("\n")
# print("=" * 50)
# print("WORKFLOW COMPLETED")
# print("=" * 50)

print(f"\nRoadmap saved as: {result['report_file']}")