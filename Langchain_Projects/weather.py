from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

gemini_model = ChatGoogleGenerativeAI(
    model= "gemini-2.5-flash"
)

def get_weather(city : str,) -> str:
    """ Get weather for a given city  """
    return f"Its always Rainy in {city}"

agent = create_agent(
    model= gemini_model,
    tools=[get_weather],
    system_prompt="You are weather assistant agent, answer will be in 50 words"
)

response = agent.invoke(
    {
        "messages" : [ {"role" : "user", "content" : "What is weather in Delhi" }]
    }
)

print(response['messages'][-1].content)