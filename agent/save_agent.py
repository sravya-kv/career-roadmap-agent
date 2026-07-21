# # def save_roadmap(role, roadmap):
    
# #     filename = role.replace(" ", "_") + "_roadmap.txt"

# #     with open(filename, "w", encoding="utf-8") as file:
# #         file.write(roadmap)

# #     return filename


# from fpdf import FPDF

# def save_roadmap(
#     role,
#     required_skills,
#     missing_skills,
#     roadmap,
#     resources,
#     projects,
#     validation
# ):

#     filename = f"{role.replace(' ', '_')}_Roadmap.pdf"

#     pdf = FPDF()

#     pdf.add_page()

#     pdf.set_font("Arial", "B", 18)

#     pdf.cell(0, 10, "Career Roadmap Report", ln=True, align="C")

#     pdf.ln(10)

#     pdf.set_font("Arial", "", 12)

#     pdf.cell(0, 10, f"Target Role: {role}", ln=True)
    
#     pdf.ln(8)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Required Skills", ln=True)

#     pdf.set_font("Arial", "", 12)

#     for skill in required_skills:
#         pdf.cell(0, 8, f"- {skill}", ln=True)
        
#     pdf.ln(5)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Missing Skills", ln=True)

#     pdf.set_font("Arial", "", 12)

#     for skill in missing_skills:
#         pdf.cell(0, 8, f"- {skill}", ln=True)
        
#     pdf.ln(5)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Learning Roadmap", ln=True)

#     pdf.set_font("Arial", "", 12)
#     print(roadmap)

#     pdf.multi_cell(0, 8, roadmap)
    
    
#     pdf.ln(5)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Learning Resources", ln=True)

#     pdf.set_font("Arial", "", 12)

#     pdf.multi_cell(0, 8, resources)
    
#     pdf.ln(5)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Project Recommendations", ln=True)

#     pdf.set_font("Arial", "", 12)

#     pdf.multi_cell(0, 8, projects)
    
#     pdf.ln(5)

#     pdf.set_font("Arial", "B", 14)
#     pdf.cell(0, 10, "Roadmap Validation", ln=True)

#     pdf.set_font("Arial", "", 12)

#     pdf.multi_cell(0, 8, validation)
    
    
    
    
    
    
    
    

#     pdf.output(filename)

#     return filename




from fpdf import FPDF


def list_to_text(data):
    if isinstance(data, list):
        return "\n".join(f"- {item}" for item in data)
    return str(data)


def save_roadmap(
    role,
    required_skills,
    missing_skills,
    roadmap,
    resources,
    projects,
    validation
):

    filename = f"{role.replace(' ', '_')}_Roadmap.pdf"

    # Convert everything to text
    required_skills = list_to_text(required_skills)
    missing_skills = list_to_text(missing_skills)
    roadmap = list_to_text(roadmap)
    resources = list_to_text(resources)
    projects = list_to_text(projects)
    validation = list_to_text(validation)

    pdf = FPDF()
    pdf.add_page()

    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Arial", "B", 18)
    pdf.cell(0, 10, "Career Roadmap Report", ln=True, align="C")

    pdf.ln(10)

    # Role
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, f"Target Role: {role}", ln=True)

    # Required Skills
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Required Skills", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, required_skills)

    # Missing Skills
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Missing Skills", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, missing_skills)

    # Roadmap
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Learning Roadmap", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, roadmap)

    # Resources
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Learning Resources", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, resources)

    # Projects
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Project Recommendations", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, projects)

    # Validation
    pdf.ln(5)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Roadmap Validation", ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 8, validation)

    pdf.output(filename)

    return filename