# import chainlit as cl

from agents import Agent,AgentExecutor, create_openai_agent, RunConfig, AsyncOpenAI, OpenAIChatCompletion
from dotenv import load_dotenv, find_dotenv
import os
load_dotenv(find_dotenv())

gemini_api_key = os.getenv("GEMINI_API_KEY")
#step 1: Provoder
provider = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://api.gemini.com/v1",
)
#step 2: Model
model = OpenAIChatCompletion(
    model="text-davinci-003",
    provider=provider,
)
 # Config: Defined at Run level
run_config=RunConfig(
    model=model,    
    model_provider=provider,
    tracing_disabled=True,  
   )  
 #step 3: Agent 
agent = Agent(
    instructions="You are a helpful assistant.",
    name="Panaversity Support Agent",
 )
 #step 4: Runner
result = Runner.run_sync(
    input="What is the capital of France?",
    run_config=run_config,
)
print(result)

# @cl.on_message
# async def main(message: cl.Message):
#     # Our custom logic goes here...
#     # Send a fake response back to the user
#     await cl.Message(
#         content=f"Received: {message.content}",
#     ).send()
from dataclasses import dataclass
from typing import ClassVar
@dataclass
class American:
  def _init_(self, name, age, weight):
    self.name = name
    self.age = age
    self.wight = weight   
  name: str
  age: int
  weight: float
  language: ClassVar[str] = "English"
# class American:
#   def _init_(self, name, age, weight):
#     self.name = name
#     self.age = age
#     self.wight = weight   

  def speaks(self):
      return f"{self.name} is speaking ...{American.language}"

  def eats(self):
      return f"{self.name} is eating ..."

  @staticmethod
  def country_language():
      return American.language
  john = American(name="John", age=25, weight=70)

print(john.speaks())
print(john.eats())
print(American.language)
print(American.country_language())

#attributes calling
print(john.name)
print(john.age)
print(john.weight)
print(john)
print(American.country_language)