import os

from dotenv import load_dotenv, find_dotenv

from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages


load_dotenv(find_dotenv(".env"))

def main():
    print("Hello from udemylanggraph!")


if __name__ == "__main__":
    main()
