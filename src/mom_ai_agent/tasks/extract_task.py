from crewai import Task

def build(agent):
    return Task(
        description=(
            "From the meeting transcript in {{transcript}}, extract all action items as JSON. "
            "Schema: [{\"owner\": str, \"task\": str, \"due_date\": str|null, \"notes\": str|null}]. "
            "If a due date is not stated, set it to null."
        ),
        expected_output="A JSON array of action items following the schema.",
        agent=agent,
    )