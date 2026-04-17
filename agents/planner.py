from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from logger import logger

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def planner_agent(state: dict):
    logger.info("Planner agent started")

    user_request = state["input"]

    prompt = f"""
You are a planning agent.

Convert the following request into a concise analysis plan
with 3–5 bullet points.

Focus only on WHAT to analyze, not explanations.

Request:
{user_request}
"""

    plan = llm.invoke(prompt).content
    logger.info(f"Planner output: {plan}")

    # IMPORTANT: return partial state (LangGraph merges it)
    return {"plan": plan}
