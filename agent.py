from langgraph.graph import StateGraph,START,END
from langchain_ollama import ChatOllama
from typing import TypedDict, Annotated
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool

llm = ChatOllama(model='llama3')


class InspectorStatus(TypedDict):
    server_command:str
    connection_type: str
    server_config: dict
    tools : list
    categories:dict
    report: str
    error: str | None
    

def node_connect():
    pass
def node_error():
    pass
def node_discover_tools():
    pass
def node_analyze_metadata():
    pass
def node_categorize_tools():
    pass
def resolve_connect(state:InspectorStatus):
    if state['error'] is None:
        return 'node_discover_tools'
    return "node_error"


# define graph
graph = StateGraph(InspectorStatus)

# add nodes
graph.add_node('node_connect',node_connect)
graph.add_node('node_error',node_error)
graph.add_node('node_discover_tools',node_discover_tools)
graph.add_node('node_analyze_metadata',node_analyze_metadata)
graph.add_node('node_categorize_tools',node_categorize_tools)


# add edges
graph.add_edge(START,'node_connect')
graph.add_conditional_edges(
    "node_connect",
    resolve_connect,
    {
        "node_discover_tools": "node_discover_tools",
        "node_error": "node_error"
    }
)
graph.add_edge('node_discover_tools','node_analyze_metadata')
graph.add_edge('node_analyze_metadata','node_categorize_tools')
graph.add_edge('node_categorize_tools',END)
graph.add_edge('node_error',END)

graph.compile()
