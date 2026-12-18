from langgraph.graph import START, END, StateGraph
from agent.state import NewsletterState
from agent.nodes import  planning_node, research_node, summary_node, write_node, review_node, output_node, improve_node, human_approval_node

def should_improve(state):
    score = state.get("score", 0)
    revisions = state.get("revision_count", 0)

    if score < 5 and revisions < 2:
        return "improve"
    
    if state["mode"] == "human":
        return "human_approval"

    return "output"

graph = StateGraph(NewsletterState)

graph.add_node("planner", planning_node)
graph.add_node("research", research_node)
graph.add_node("summary", summary_node)
graph.add_node("writer", write_node)
graph.add_node("reviewer", review_node)
graph.add_node("improve", improve_node)
graph.add_node("output", output_node)
graph.add_node("human_approval",human_approval_node)

graph.add_edge(START, "planner")
graph.add_edge("planner", "research")
graph.add_edge("research", "summary")
graph.add_edge("summary", "writer")
graph.add_edge("writer", "reviewer")
graph.add_conditional_edges("reviewer",should_improve, { "improve":"improve", "human_approval":"human_approval", "output":"output" })
graph.add_edge("improve", "reviewer")
graph.add_edge("human_approval","output")
graph.add_edge("output", END)

Agent = graph.compile()







