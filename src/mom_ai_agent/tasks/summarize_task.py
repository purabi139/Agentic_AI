from crewai import Task

def build(agent):
    return Task(
        description=(
            "Summarize the meeting transcript in {{transcript}} into 5–8 bullet points. "
            "Focus on objectives, decisions, risks, and next steps. "
            "Be specific and avoid fluff."
        ),
        expected_output="A bullet list of 5–8 key points.",
        agent=agent,
    )