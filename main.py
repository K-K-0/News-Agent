from agent.graph import Agent


result = Agent.invoke(

    {
        "goal": "chattisgarh news",

        "articles": [],

        "summaries": [],

        "newsletter": "",

        "review": "",

        "score": 0,

        "mode": "human",

        "output_files": {},

        "revision_count": 0,

        "approved":False,

    }

)



print("\nDONE")

print(
    result["output_files"]
)