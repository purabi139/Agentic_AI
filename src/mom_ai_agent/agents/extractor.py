from crewai import Agent
from langchain_openai import ChatOpenAI

def build():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

    return Agent(
        role="Action Item Extractor",
        goal="Identify all action items with owners and deadlines from the meeting transcript",
        backstory="You are skilled in task management and finding responsibilities in conversations.",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )


