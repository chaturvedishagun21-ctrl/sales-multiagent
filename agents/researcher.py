from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from tools.sales_data import load_sales_data

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


def research_agent(state: dict):
    plan = state["plan"]

    sales_data = load_sales_data()

    prompt = f"""
    You are a research agent.

    Internal plan:
    {plan}

    Sales data (from internal tool):
    {sales_data}

    Extract factual insights and patterns from the data.
    Do NOT explain steps or methodology.
    """

    research = llm.invoke(prompt).content
    return {"research": research}
