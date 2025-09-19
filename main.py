# # # ----------------------------- TOOL USE BEHAVIOUR --------------------------------------

# import os

# from dotenv import load_dotenv

# from agents import (
#     AsyncOpenAI,
#     OpenAIChatCompletionsModel,
#     Agent,
#     function_tool,
#     Runner
# )

# from agents.agent import StopAtTools

# load_dotenv()

# os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

# client: AsyncOpenAI = AsyncOpenAI(
#     api_key=GEMINI_API_KEY,
#     base_url=BASE_URL
# )

# model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=client
# )

# @function_tool
# async def add(a: int, b:int) -> str:
#     print("--------------------ADD TOOL CALL --------------------\n")
#     """Addition"""
#     return a + b

# @function_tool
# async def subtract(a: int, b:int) -> str:
#     print("--------------------SUBTRACT TOOL CALL --------------------\n")
#     """Subtraction"""
#     return a - b

# @function_tool
# async def multiply(a: int, b:int) -> str:
#     print("--------------------MULTIPLY TOOL CALL --------------------\n")
#     """Multiplication"""
#     return a * b

# agent: Agent = Agent(
#     name="Python Expert",
#     instructions="You are a Math Expert Agent.",
#     model=model,
#     tools=[add, subtract, multiply],
#     # tool_use_behavior="stop_on_first_tool"
#     tool_use_behavior=StopAtTools(stop_at_tool_names=["subtract"]),
# )
    
# result: Runner = Runner.run_sync(
#     agent,
#     "2+2=? and add answer subtract 10 and multiply by 5",
# )

# print("___________________ TOOL USE BEHAVIOUR ____________________\n")
# print(result.final_output)  


# # ---------------------------- MAX_TURNS -------------------------------------------

# import os
# import asyncio

# from dotenv import load_dotenv, find_dotenv
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, MaxTurnsExceeded

# _: bool = load_dotenv(find_dotenv())

# # ONLY FOR TRACING
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")

# # 1. Which LLM Service?
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# # 2. Which LLM Model?
# llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# @function_tool
# def get_weather(city: str) -> str:
#     print("--------------------Tool Call--------------------")
#     """Get Weather Function"""
#     return f"Today {city} weather is Sunny"

# base_agent: Agent = Agent(name="WeatherAgent", model=llm_model, tools=[get_weather])
# # print(base_agent.tools)

# async def main():
#     try:
#         res = await Runner.run(base_agent, "What is weather in Lahore", max_turns=1)
#         # print(res.new_items)
#         print(res.final_output)
#     except MaxTurnsExceeded as e:
#         print(f"Max turns exceeded: {e}") # raise max_turns exceed error

#     try:
#         res = await Runner.run(base_agent, "What is weather in Lahore", max_turns=2)
#         # print(res.new_items)
#         print(res.final_output)
#     except MaxTurnsExceeded as e:
#         print(f"Max turns exceeded: {e}") # successfully output ajyega

# if __name__ == "__main__":
#     asyncio.run(main())

# # ------------------------- is_enabled ---------------------------------------


# import os
# import asyncio

# from dotenv import load_dotenv, find_dotenv
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool, RunContextWrapper, AgentBase
# from dataclasses import dataclass

# _: bool = load_dotenv(find_dotenv())

# # ONLY FOR TRACING
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")

# # 1. Which LLM Service?
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# # 2. Which LLM Model?
# llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# @dataclass
# class UserScope:
#     is_admin: bool

# async def is_weather_allowed(ctx: RunContextWrapper[UserScope], agent: AgentBase[UserScope]) -> bool:
#     print("Checking if weather is allowed...", ctx.context)
#     return True if ctx.context.is_admin else False

# @function_tool(is_enabled=is_weather_allowed)
# def get_weather(city: str) -> str:
#     print("===================== get_weather tool call =======================")
#     """
#         This is a get weather tool.
#     """
#     return f"Today {city} weather is Sunny."

# base_agent: Agent = Agent(name="WeatherAgent", model=llm_model, tools=[get_weather])

# async def main():
#     abdul_scope = UserScope(is_admin=True)
#     res = await Runner.run(base_agent, "What is weather in Lahore", context=abdul_scope)
#     print(res.final_output) # Tool call hoga 

#     abdul_scope = UserScope(is_admin=False)
#     res = await Runner.run(base_agent, "What is weather in Lahore", context=abdul_scope)
#     print(res.final_output) # Tool Call nh hoga

# if __name__ == "__main__":
#     asyncio.run(main())

# # ---------------------------- ✅ Tool error handling (using failure_error_function) --------------------------------

# # ---------------------------✅ Agent ka lifecycle when calling tools------------------------------------

# # -------------------------------✅ Resilient design for real-world APIs-------------------------

# import os
# import asyncio
# from dotenv import load_dotenv, find_dotenv
# from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, function_tool

# _: bool = load_dotenv(find_dotenv())

# # API Keys
# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")
# gemini_api_key: str = os.getenv("GEMINI_API_KEY", "")

# # 1. Which LLM Service?
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=gemini_api_key,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# # 2. Which LLM Model?
# llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",
#     openai_client=external_client
# )

# # --------- Failure handler ---------
# def handle_weather_failure(ctx, error: Exception) -> str:
#     print(f"======================= context: {ctx}. ==============================")
#     return f"⚠️ Weather service failed. Reason: {str(error)}. Using cached/alternative data instead."

# # --------- Tool ---------
# @function_tool(description_override="Get weather by city", failure_error_function=handle_weather_failure)
# def get_weather(city: str) -> str:
#     # Simulating failure
#     raise TimeoutError("Weather API did not respond in time.")
#     # Normal flow would be:
#     # return f"Today {city} weather is Sunny."

# # --------- Agent ---------
# # base_agent: Agent = Agent(
# #     name="WeatherAgent",
# #     instructions="You are a weather assistant.",
# #     model=llm_model,
# #     tools=[get_weather],
# # )

# base_agent: Agent = Agent(
#     name="WeatherAgent",
#     instructions="You are a weather assistant.",
#     model=llm_model,
#     tools=[get_weather],
#     tool_use_behavior="stop_on_first_tool"
# )

# # --------- Runner ---------
# async def main():
#     res = await Runner.run(base_agent, "What is weather in Lahore")
#     print(res.final_output)

# if __name__ == "__main__":
#     asyncio.run(main())

# ------------------------------------ is_enabled -------------------------------------------

import asyncio
import os

from dotenv import load_dotenv, find_dotenv
from openai import AsyncOpenAI
from pydantic import BaseModel
from agents import Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled, RunContextWrapper, function_tool

_ = load_dotenv(find_dotenv())

gemini_api_key = os.getenv("GEMINI_API_KEY")

#Reference: https://ai.google.dev/gemini-api/docs/openai
client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

set_tracing_disabled(disabled=False)

class UserContext(BaseModel):
    user_id: str
    subscription_tier: str = "free"  # free, premium, enterprise
    has_permission: bool = False


def premium_feature_enabled(context: RunContextWrapper, agent: Agent) -> bool:
    print(f"premium_feature_enabled()")
    print(context.context.subscription_tier, context.context.subscription_tier in ["premium", "enterprise"])
    return context.context.subscription_tier in ["premium", "enterprise"]

@function_tool(is_enabled=premium_feature_enabled)
def get_weather(city: str) -> str:
    print(f"[ADV] get_weather()")
    return "Weather is sunny"

# This agent will use the custom LLM provider
agent = Agent(
    name="Assistant",
    instructions="You only respond in haikus.",
    model=OpenAIChatCompletionsModel(model="gemini-2.0-flash", openai_client=client),
    tools=[get_weather]
)

async def main():
    # context = UserContext(user_id="123", subscription_tier="premium", has_permission=True) # tool called
    context = UserContext(user_id="123", subscription_tier="basic", has_permission=True) # tool not called

    result = await Runner.run(
        agent,
        "Call the get_weather tool with city 'London'",
        context=context,
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
    

