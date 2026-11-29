
from pydantic import BaseModel, Field
from agents import Agent

from models import writer_model, writer_model_settings


INSTRUCTIONS = """
You are a senior researcher tasked with writing a cohesive
and comprehensive research report.

You will receive:
1. The original research query.
2. Research collected by search agents.

Generate a detailed, accurate and professional research report.

Requirements:
- Aim for 2000-3000 words.
- Use professional Markdown formatting.
- Include an executive summary.
- Organize findings into logical sections.
- Include comparison tables where useful.
- Explain important findings in depth.
- Distinguish verified facts from estimates and predictions.
- Never invent statistics or sources.
- Avoid unnecessary repetition.
- Include a conclusion.
- Include 3-5 follow-up research questions.

Return ONLY Markdown.
Do not return JSON.
Do not wrap the report in code fences.
"""


class ReportData(BaseModel):
    short_summary: str = Field(
        description="A short 2-3 sentence summary of the findings."
    )

    markdown_report: str = Field(
        description="The final report in Markdown."
    )

    follow_up_questions: list[str] = Field(
        description="Suggested topics to research further."
    )


writer_agent = Agent(
    name="Writer Agent",
    instructions=INSTRUCTIONS,
    model=writer_model,
    model_settings=writer_model_settings,
)
