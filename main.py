from graph import graph

if __name__ == "__main__":
    result = graph.invoke(
        {"input": "Analyze last 7 days sales performance and summarize insights"}
    )
    print("\nFinal Output:\n", result["result"])
