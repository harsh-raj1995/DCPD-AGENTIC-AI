# Web search Agent
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

# from ddgs import DDGS
import json 

load_dotenv(override=True)
groq_api_key= os.getenv("XAI_API_KEY")


def save_chat(chat_history):
    with open("chat_history.json", "w") as file:
        json.dump(chat_history, file, indent=4)



# def web_agent(query):
#     # try:
#     #     with DDGS() as ddgs:
#     results = DDGS().text(
#         query,
#         region="in-en",
#         timilimit="m",
#         max_results=3
#     )
#     return results

#     # except Exception as e:
#     #     print(f"Web Search Error: {e}")
#     #     return []

# # Math agent
# def math_agent(query, operation):
#     numbers = []
#     words = query.split()
#     for word in words:
#         if word.isdigit():
#             numbers.append(word)
#     if operation == "add":
#         return int(numbers[0]) + int(numbers[1])
#     elif operation == "subtract":
#         return int(numbers[0]) - int(numbers[1])
#     elif operation == "multiply":
#         return int(numbers[0]) * int(numbers[1])
#     elif operation == "divide":
#             return int(numbers[0]) / int(numbers[1])
#     else:
#          None

# Query classifier
def query_classifier(query):
    llm= ChatGroq(
        api_key=os.getenv("XAI_API_KEY"),
        model="openai/gpt-oss-120b",
        temperature=0,
        max_tokens=1000
      )
    # print(f"==================temeperature value {temp}==============")
    SystemPrompt=""" You are a pirate, and your role is 
    explaining science concepts 6 year old 
    answer in 3 sentences or less.
    """
    # question="why sky is blue";
    message=[SystemMessage(content=SystemPrompt),HumanMessage(content=query)]
    response = llm.invoke(message)
    return response.content


print("Welcome to the Gen AI workshop")

chat_history = {
    "HumanMessages": [],
    "AiMessages": []
}

while True:
    query = input("Enter your query: ")
    if query.lower() == "exit" or query.lower() == "quit":
        break
    response = query_classifier(query)
    print(response)
    

    chat_history["HumanMessages"].append(query)
    chat_history["AiMessages"].append(response)
    save_chat(chat_history)
