from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_community.chat_message_histories import ChatMessageHistory

load_dotenv()

llm = ChatGroq(model = 'qwen/qwen3-32b', reasoning_format="parsed")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant, always answer in 1 line"),
        ("human" , "{input}")
    ]
)

chain = prompt | llm
store = {}

def get_session_history(session_id : str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]

chain_with_memory = RunnableWithMessageHistory(
    chain, 
    get_session_history,
    input_messages_key="input"
)
print("-------------------------")
print("Hi im Chatbot, type 'exit' to quit\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("GoodBye")
        break

    response = chain_with_memory.invoke(

        {"input": user_input},
        config = {"configurable": {"session_id": "user1"}}
    )

    print("AI: ", response.content)


