from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

SYSTEM_PROMPT = """You are SearchPilot, a helpful AI assistant.
Search the web for recent or real-time information.
Share source links and keep answers short and clear."""

model = ChatGroq(
    model="llama-3.3-70b-versatile"
)

search = TavilySearch()
memory = MemorySaver()


agent = create_agent(
    model=model,
    tools=[search],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=memory
)

config = {"configurable": {"thread_id": "1"}}

while True:
    question = input("You: ")

    if question == "exit":
        break

    try:
        response = agent.invoke(
            {"messages": [{"role": "user", "content": question}]},
            config,
        )
        print("SearchPilot:", response["messages"][-1].content)
    except Exception as e:
        print("Error:", e)