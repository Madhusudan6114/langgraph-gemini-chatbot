from langgraph.graph import StateGraph,START,END
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict,Annotated
from langchain_core.messages import BaseMessage,HumanMessage
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

 
from dotenv import load_dotenv

load_dotenv()







llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
     
)

class ChatState(TypedDict):
     messages: Annotated[list[BaseMessage],add_messages]


def chat_node(state: ChatState):
    #extract messages from state and invoke the LLM
    messages=state['messages']
    response=llm.invoke(messages)
    
    return {'messages':[response]}
    
     
checkpointer=MemorySaver()    
graph=StateGraph(ChatState)

graph.add_node('chat_node',chat_node)

graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot=graph.compile(checkpointer=checkpointer)
 
# thread_id='1'
# while True:
#     # user_input=input("You: ")
#     # if user_input.strip().lower() in ['exit','quit','bye']:
#     #     break
    
#     # list_message.append(HumanMessage(content=user_input))
#     # initial_state={'messages':list_message}
#     # response=chatbot.invoke(initial_state)
#     # list_message.append(response['messages'][-1])
#     # print("Bot:",response['messages'][-1].content)
#     user_input = input("You: ")

    
#     if user_input.strip().lower() in ['exit', 'quit', 'bye']:
         
#         break

    
#     config={'configurable':{thread_id:thread_id}}  
#     response = chatbot.invoke({'messages':HumanMessage(content=user_input)}, config=config)

   

#     print("Bot:", response['messages'][-1].content)



 




