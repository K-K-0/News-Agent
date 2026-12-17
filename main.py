from agent.graph import Agent


result = Agent.invoke(

    {
        "goal":
        "Create a weekly newsletter on latest indian political developments",

        "articles": [],

        "summaries": [],

        "newsletter": "",

        "review": "",

        "score": 0,

        "mode": "auto",

        "output_files": {}

    }

)



print("\nDONE")

print(
    result["output_files"]
)