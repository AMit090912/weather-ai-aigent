from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm = ChatGoogleGenerativeAI(model = 'gemini-2.5-flash')

prompt = PromptTemplate(

    input_variables=["purpose", "tone"],
    template= """
    Write a {tone} email for the following purpose:
    {purpose}
    keep it clear and concise, and make sure it doesn't look like written by AI.
    as short as possible.
    """
)

chain = prompt | llm

response = chain.invoke(
    {
        "purpose" : "Ask for 1 day leave",
        "tone" : "polite, friendly"
    }
)

print("------------")
print(response.content)
print("------------")

