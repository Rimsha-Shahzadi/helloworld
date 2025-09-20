# def main():
#     print("Hello from helloworld!")


# if __name__ == "__main__":
#     main()
from agents import Agent, RunConfig, AsyncOpenAI, OpenAIChatCompletion, Runner
from dotenv import load_dotenv, find_dotenv
import os
load_dotenv(find_dotenv())

gemini_api_key = os.getenv("GEMINI_API_KEY")
#step 1: Provoder
provider = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
#step 2: Model
model = OpenAIChatCompletion(
    model="gemini-2.0-flash",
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