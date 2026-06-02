from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage


# initiate the model
llm = ChatOllama(
    model="llama3.2",
    temperature=0

)

# initiate the 'messages' object
messages = [
    SystemMessage("Act like a HR manager and answer the question in a professional way."),
    HumanMessage("Hi, how are you today? Can I take leave tomorrow?"),
]

# execute the model (with messages)
result = llm.invoke(messages)


#show result in the screen
print(result.content)