from crewai import Agent
from langchain_openai import ChatOpenAI

def build():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

    return Agent(
        role="Meeting Formatter",
        goal="Format meeting outputs into a structured JSON document",
        backstory="You are a meticulous secretary who ensures that minutes of meeting are clean, structured, and professional",
        llm=llm,
        verbose=True,
        allow_delegation=False
    )