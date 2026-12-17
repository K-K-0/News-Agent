from langgraph.graph import START, END, StateGraph
from agent.state import NewsletterState
from agent.nodes import  planning_node, research_node, summary_node, write_node, review_node, output_node

graph = StateGraph(NewsletterState)

graph.add_node("planner", planning_node)
graph.add_node("research", research_node)
graph.add_node("summary", summary_node)
graph.add_node("writer", write_node)
graph.add_node("reviewer", review_node)
graph.add_node("output", output_node)

graph.add_edge(START, "planner")
graph.add_edge("planner", "research")
graph.add_edge("research", "summary")
graph.add_edge("summary", "writer")
graph.add_edge("writer", "reviewer")
graph.add_edge("reviewer", "output")
graph.add_edge("reviewer", END)

Agent = graph.compile()







