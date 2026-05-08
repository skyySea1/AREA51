from IPython.display import display, Image
from langgraph.graph.state import CompiledStateGraph


def get_graph(agent: CompiledStateGraph):
    return display(Image(agent.get_graph().draw_mermaid_png()))