from dotenv import load_dotenv, find_dotenv
from typing import TypedDict, Annotated

from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages

from chains import generate_chain, reflect_chain

load_dotenv(find_dotenv(".env"))


class MessageGraph(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

REFLECT = "reflect"
GENERATE = "generate"

def generation_node(state: MessageGraph):
    return {"messages": [generate_chain.invoke({"messages": state["messages"]})]}


def reflection_node(state: MessageGraph):
    res = reflect_chain.invoke({"messages": state["messages"]})
    return {"messages": [HumanMessage(content=res.content)]} # Emulate a human message to allow for further generation

def should_continue(state: MessageGraph):
    # We could use an LLM to determine if we should continue, but for now, we'll just limit the number of messages to 6
    if len(state["messages"]) > 6:
        return END
    return REFLECT


builder = StateGraph(state_schema=MessageGraph)
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)

builder.set_entry_point(GENERATE)
builder.add_conditional_edges(GENERATE, should_continue, {END: END, REFLECT: REFLECT})
builder.add_edge(REFLECT, GENERATE)

graph = builder.compile()
print(graph.get_graph().draw_mermaid())

def main():
    print("Hello from udemylanggraph!")
    inputs = HumanMessage(content="""
    Make this tweet better:
                          
    @LangChainAI - newly Tool Calling feature is seriously underrated.
                          
    After a long wait, it's here - making the implementation of agents across different models with function calling - super easy.
                          
    Made a video covering their newest blog post.
    """)
    response = graph.invoke({"messages": [inputs]})
    print(response["messages"][-1].content)


if __name__ == "__main__":
    main()
