from app.llm import generate_design
from app.schemas import SystemDesign
from app.diagram import generate_mermaid


def run_pipeline(project_title: str):

    raw = generate_design(project_title)

    validated = SystemDesign.model_validate(raw)

    diagram = generate_mermaid(validated.model_dump())

    return {
        "design": validated.model_dump(),
        "mermaid_diagram": diagram
    }