from app.graph.builder import build_graph

graph = build_graph()

query = input("Enter Query: ")

result = graph.invoke({
    "query": query,
    "steps": [],
    "results": [],
    "current_step": 0,
    "final_answer": ""
})

print("\nFINAL ANSWER:\n")
print(result["final_answer"])