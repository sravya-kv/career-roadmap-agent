

from langgraph.graph import StateGraph, END

from agent.state import AgentState
from agent.skill_agent import discover_skills
from agent.gap_agent import find_skill_gap
from agent.decision_agent import decide_learning_path
from agent.roadmap_agent import generate_roadmap
from agent.validation_agent import validate_roadmap
from agent.resource_agents import get_resources
from agent.project_agent import generate_projects
from agent.save_agent import save_roadmap
workflow = StateGraph(AgentState)

def skill_node(state: AgentState):
    
    print("\n[Skill Agent Running...]")

    skills = discover_skills(state["role"])

    return {
        "required_skills": skills
    }




def gap_node(state: AgentState):
    
    print("\n[Gap Agent Running...]")

    if len(state["current_skills"]) == 0:

        missing_skills = state["required_skills"]

    else:

        missing_skills = find_skill_gap(
            state["current_skills"],
            state["required_skills"]
        )

    return {
        "missing_skills": missing_skills
    }



def decision_node(state: AgentState):
    
    print("\n[Decision Agent Running...]")

    learning_path = decide_learning_path(state)

    return {
        "learning_path": learning_path
    }

def roadmap_node(state: AgentState):
    
    print("\n[Roadmap Agent Running...]")

    roadmap = generate_roadmap(
        state["role"],
        state["missing_skills"],
        state["learning_path"],
        state["validator_feedback"]
    )

    return {
        "roadmap": roadmap
    }
    
    
    
    

def validation_node(state: AgentState):
    
    print("\n[Validation Agent Running...]")

    validation = validate_roadmap(
        state["roadmap"]
    )

    return {
        "validation": validation,
        "validator_feedback": validation
    }
    
    
    
    

def resource_node(state: AgentState):
    
    print("\n[Resource Agent Running...]")

    resources = get_resources(
        state["missing_skills"]
    )
    print(resources)

    return {
        "resources": resources
    }
    
    

def project_node(state: AgentState):
    
    print("\n[Project Agent Running...]")

    projects = generate_projects(
        state["role"]
    )
    print(projects)

    return {
        "projects": projects
    }

def save_node(state: AgentState):
    
    print("\n[Save Agent Running...]")
    

    print("\n========== DEBUG ==========")

    print("Required Skills:")
    print(state["required_skills"])

    print("\nRoadmap:")
    print(state["roadmap"])

    print("\nMissing Skills:")
    print(state["missing_skills"])

    print("\n===========================\n")

    report_file = save_roadmap(
        state["role"],
        state["required_skills"],
        state["missing_skills"],
        state["roadmap"],
        state["resources"],
        state["projects"],
        state["validation"]
    )

    return {
        "report_file": report_file
    }
    
    
def retry_node(state: AgentState):
    
    print("\n[Retry Node Running...]")

    return {
        "retry_count": state["retry_count"] + 1
    }
    
    
workflow.add_node("skill", skill_node)
workflow.add_node("gap", gap_node)
workflow.add_node("decision", decision_node)
workflow.add_node("roadmap", roadmap_node)
workflow.add_node("validation", validation_node)
workflow.add_node("resource", resource_node)
workflow.add_node("project", project_node)
workflow.add_node("save", save_node)
workflow.add_node("retry", retry_node)





# Starting node
workflow.set_entry_point("skill")

# Normal workflow
workflow.add_edge("skill", "gap")
workflow.add_edge("gap", "decision")
workflow.add_edge("decision", "roadmap")
workflow.add_edge("roadmap", "validation")


def validation_router(state: AgentState):
    
    if "ROADMAP_OK" in state["validation"]:
        return "approved"

    if state["retry_count"] < state["max_retry"]:
        return "retry"

    return "approved"


workflow.add_conditional_edges(
    "validation",
    validation_router,
    {
        "approved": "resource",
        "retry": "retry"
    }
)

workflow.add_edge("resource", "project")
workflow.add_edge("project", "save")
workflow.add_edge("save", END)
workflow.add_edge("retry", "roadmap")

graph = workflow.compile()