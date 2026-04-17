from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def execution_agent(state: dict):
    research = state["research"]

    prompt = f"""
    Based on the following research insights,
    produce a concise, business-ready recommendation.

    Insights:
    {research}
    """

    result = llm.invoke(prompt).content
    return {"result": result}
