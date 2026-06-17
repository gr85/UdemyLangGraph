from dotenv import load_dotenv, find_dotenv

from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch


load_dotenv(find_dotenv(".env"))


@tool
def triple(num:float) -> float:
    """A tool which triples a number

    Args:
        num (float): a number to triple

    Returns:
        float: the triple of the input number
    """
    return float(num) * 3

tools = [TavilySearch(max_results=1), triple]

llm = ChatOllama(model="lfm2.5:8b", temperature=0).bind_tools(tools)