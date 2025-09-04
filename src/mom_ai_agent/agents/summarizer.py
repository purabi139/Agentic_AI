from crewai import Agent
from langchain_openai import ChatOpenAI

def build():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

    return Agent(
        role="Meeting Summarizer",
        goal="Summarize the meeting transcript into concise key points",
        backstory="You are an expert meeting analyst who extracts important insights from discussions.",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
