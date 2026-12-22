from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

SYSTEM_PROMPT = """You are SearchPilot, a helpful AI assistant.
Search the web for recent or real-time information.
Share source links and keep answers short and clear."""

agent = create_agent(
    model=ChatGroq(model="openai/gpt-oss-120b"),
    tools=[TavilySearch(max_results=3)],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=MemorySaver(),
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