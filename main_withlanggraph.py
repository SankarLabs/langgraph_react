from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

#Tool annotation identifies a function as a tool automatically
@tool
def find_sum(x:int, y:int) -> int:
    #The docstring comment describers the capabilities of the function
    # It is used by the agent to discover the functions inputs, outputs and capabilities  
    """This function is used to add two numbers and return their sum.
        It takes two integers as input and returns their sum as output."""
    return x + y
@tool
def find_product(x:int, y:int) -> int:
    """This function is used to multiply two numbers and return their product.
        It takes two integers as input and returns their product as output."""
    return x * y    


load_dotenv(override=True)      
model = ChatOpenAI(model="gpt-4o-mini") 

agent_tools=[find_sum,find_product]

#System prompt to guide the agent
system_prompt=SystemMessage(
    """You are a Math genius. who can solve math problems. 
        Solve the problems provided by the user, by using only tools available. 
        Do not solve the problem yourself"""
)

agent_graph = create_react_agent(
    model=model,
    prompt=system_prompt,
    tools=agent_tools
)

inputs = {"messages":[("user", "What is the sum of 5 and 10?")]}

results = agent_graph.invoke(inputs)

print("Agent Response: ", results['messages'][-1].content)


