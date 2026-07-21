from agent.skill_agent import discover_skills
from agent.gap_agent import find_skill_gap
from agent.decision_agent import decide_learning_path
from agent.roadmap_agent import generate_roadmap
from agent.resource_agents import get_resources
from agent.project_agent import generate_projects
from agent.validation_agent import validate_roadmap
from agent.save_agent import save_roadmap
from agent.state import AgentState


def run():

    print("=" * 50)
    print("CAREER ROADMAP AGENT")
    print("=" * 50)

    # Shared State
    state = AgentState()

    # -------------------------
    # User Input
    # -------------------------

    state.role = input("\nEnter Target Role: ")

    current_skills_input = input(
        "\nEnter Current Skills (comma separated or None): "
    ).strip()

    if current_skills_input == "" or current_skills_input.lower() == "none":
        state.current_skills = []
    else:
        state.current_skills = [
            skill.strip()
            for skill in current_skills_input.split(",")
        ]

    # -------------------------
    # Skill Agent
    # -------------------------

    print("\n[Skill Agent Running...]")

    state.required_skills = discover_skills(state.role)

    print("\nRequired Skills:\n")

    for skill in state.required_skills:
        print("-", skill)

    # -------------------------
    # Gap Agent
    # -------------------------

    if len(state.current_skills) == 0:

        print("\nNo current skills provided.")
        print("Skipping Gap Agent.")

        state.missing_skills = state.required_skills

    else:

        print("\n[Gap Agent Running...]")

        state.missing_skills = find_skill_gap(
            state.current_skills,
            state.required_skills
        )

        print("\nMissing Skills:\n")

        for skill in state.missing_skills:
            print("-", skill)

    # -------------------------
    # Decision Agent
    # -------------------------

    print("\n[Decision Agent Running...]")

    state.learning_path = decide_learning_path(state)

    print("Learning Path :", state.learning_path)

    # -------------------------
    # Roadmap Agent
    # -------------------------

    print("\n[Roadmap Agent Running...]")

    state.roadmap = generate_roadmap(
        state.role,
        state.missing_skills,
        state.learning_path
    )

    print("\n")
    print("=" * 50)
    print("ROADMAP")
    print("=" * 50)

    print(state.roadmap)

    # -------------------------
    # Validation Agent
    # -------------------------

    print("\n[Validation Agent Running...]")

    while state.retry_count < state.max_retry:

        state.validation = validate_roadmap(state.roadmap)

# 
        state.validator_feedback = state.validation

        print(state.validation)

        if "ROADMAP_OK" in state.validation:

            print("\nRoadmap Approved.")
            break

        print("\nRoadmap Needs Improvement.")
        print("Supervisor Agent decided to regenerate roadmap.\n")

        state.retry_count += 1

        state.roadmap = generate_roadmap(
            state.role,
            state.missing_skills,
            state.learning_path,
            state.validator_feedback
        )

    # -------------------------
    # Resource Agent
    # -------------------------

    print("\n[Resource Agent Running...]")

    state.resources = get_resources(
        state.missing_skills
    )

    print("\n")
    print("=" * 50)
    print("LEARNING RESOURCES")
    print("=" * 50)

    print(state.resources)

    # -------------------------
    # Project Agent
    # -------------------------

    print("\n[Project Agent Running...]")

    state.projects = generate_projects(
        state.role
    )

    print("\n")
    print("=" * 50)
    print("PROJECT RECOMMENDATIONS")
    print("=" * 50)

    print(state.projects)

    # -------------------------
    # Save Agent
    # -------------------------

    state.report_file = save_roadmap(
        state.role,
        state.roadmap
    )

    print(f"\nRoadmap saved as: {state.report_file}")

    print("\n")
    print("=" * 50)
    print("WORKFLOW COMPLETED")
    print("=" * 50)

    return state