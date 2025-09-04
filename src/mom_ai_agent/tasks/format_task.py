from crewai import Task

def build(agent):
    return Task(
        description="Using the meeting transcript in {{transcript}}, "
        "summarized key points from the previous task, "
        "and action items from the previous task, "
        "generate a final structured JSON with the following fields:\n\n"
        "- title (string)\n"
        "- date (string or null)\n"
        "- participants (list of strings)\n"
        "- agenda (list of strings)\n"
        "- key_points (list of strings)\n"
        "- decisions (list of strings)\n"
        "- action_items (list of {owner, task, due_date, notes})\n"
        "- next_steps (list of strings)\n",
        expected_output="A valid JSON object following the schema above.",
        agent=agent
    )
