# Advanced Tools in OpenAI Agent SDK

This repository demonstrates advanced features of the **OpenAI Agent SDK**, including tool integration, context-based tool enablement, failure handling, and workflow management for building resilient AI agents.

---

## 🔹 Overview

The OpenAI Agent SDK allows you to:

- Create **agents** powered by LLMs (like OpenAI/Gemini).  
- Integrate **custom tools** that the agent can call dynamically.  
- Control **tool execution** with rules like `is_enabled` and `tool_use_behavior`.  
- Handle errors gracefully using **failure handlers**.  
- Limit the number of interaction turns using `max_turns`.  

---

## 🔹 Features Demonstrated

### 1. Tools with Tracing (Gemini API)

Agents can call tools like `add`, `subtract`, and `multiply`.

- **StopAtTools** behavior allows stopping after a specific tool is called.

```python
agent: Agent = Agent(
    name="Python Expert",
    instructions="Explain only Python related queries in detail.",
    model=model,
    tools=[add, subtract, multiply],
    tool_use_behavior=StopAtTools(stop_at_tool_names=["subtract"]),
)

```

---

## 🔹 Workflow:

- Agent parses the input query.

- Calls add tool → logs execution.

- Calls subtract tool → stops here because of StopAtTools.

- multiply tool is skipped.

- Final output returned to the user.

---

## 🔹 2. Max Turns

Restricts how many "conversation turns" an agent can take.

---

```

res = await Runner.run(base_agent, "What is weather in Lahore", max_turns=1)

```

### Use Case:

Prevent infinite loops or runaway computations in multi-tool workflows.

Raises MaxTurnsExceeded if exceeded.

### 3. Context-Based Tool Enablement (is_enabled)
Tools can be dynamically enabled based on user context.

```

@dataclass
class UserScope:
    is_admin: bool

async def is_weather_allowed(ctx: RunContextWrapper[UserScope], agent: AgentBase[UserScope]) -> bool:
    return ctx.context.is_admin

@function_tool(is_enabled=is_weather_allowed)
def get_weather(city: str) -> str:
    return f"Today {city} weather is Sunny."

```

---

### Workflow:

- Runner passes the user context.

- SDK evaluates is_enabled before tool execution.

- Tool runs only if True.

---

### 4. Tool Failure Handling

Tools can include failure handlers for resilient design.

```

def handle_weather_failure(ctx, error: Exception) -> str:
    return f"⚠️ Weather service failed. Reason: {str(error)}. Using cached data."

@function_tool(failure_error_function=handle_weather_failure)
def get_weather(city: str) -> str:
    raise TimeoutError("Weather API did not respond in time.")

``` 

---

### Outcome:

- Instead of crashing, the agent returns a fallback message.

- Ensures reliability when calling real-world APIs.

---

### 5. User Subscription-Based Tool Access

Use RunContextWrapper to enforce feature access:

```
class UserContext(BaseModel):
    user_id: str
    subscription_tier: str = "free"  # free, premium, enterprise

def premium_feature_enabled(context: RunContextWrapper, agent: Agent) -> bool:
    return context.context.subscription_tier in ["premium", "enterprise"]

@function_tool(is_enabled=premium_feature_enabled)
def get_weather(city: str) -> str:
    return "Weather is sunny"

```
---

### Workflow:

- Agent receives context with subscription tier.

- premium_feature_enabled() checks eligibility.

- Tool runs only for premium/enterprise users; skipped for free users.

---

### 🔹 Key Concepts

1. Agents - LLM-powered entities that can call tools dynamically.

2. Tools - Functions that the agent can execute (e.g., calculations, API calls).

3. RunContextWrapper - Wraps contextual data (like user permissions) passed to agents.

4. is_enabled - Conditional logic to enable/disable a tool at runtime.

5. failure_error_function - Graceful error handling for tools.

6. tool_use_behavior - Control tool execution flow (e.g., stop after a tool).

7. max_turns - Limit the number of steps an agent can take in a single query.

---

#### 🔹 Summary

This repository demonstrates how to:

- Build agents that intelligently choose tools based on context.

- Trace tool calls and understand the agent workflow.

- Prevent runaway loops using max turn limits.

- Handle tool failures gracefully in production-ready scenarios.

- Implement user subscription logic for feature gating.