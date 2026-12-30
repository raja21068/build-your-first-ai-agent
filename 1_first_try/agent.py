import json, os, sys
from openai import OpenAI
from tools import TOOLS, TOOL_LIST

# Free model on your own computer. To use an online model, change these 3 settings.
client = OpenAI(base_url=os.getenv("AI_URL", "http://localhost:11434/v1"),
                api_key=os.getenv("AI_KEY", "not-needed"))
MODEL = os.getenv("AI_MODEL", "qwen2.5:7b")

RULES = """You are a flight helper. Use the tools. Never guess a price or a fee.
Check the bag fee of every flight you find. Total = price + bag fee.
In the final answer, show every flight with price, bag fee and total,
then say which totals are under the user's limit. You cannot book."""
MAX_STEPS = 8


def run_agent(goal, show=print):
    messages = [{"role": "system", "content": RULES},
                {"role": "user", "content": goal}]                  # 1. the goal
    for step in range(1, MAX_STEPS + 1):                            # the loop
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=TOOL_LIST, temperature=0
        ).choices[0].message                                        # 2. the model decides
        messages.append(reply)
        if not reply.tool_calls:                                    # 4. no tool needed: done
            show(f"\nSTEP {step}  DONE")
            return reply.content
        for call in reply.tool_calls:                               # 3. run the tool
            name, args = call.function.name, json.loads(call.function.arguments)
            try:
                result = TOOLS[name](**args)
            except Exception as error:
                result = f"Tool error: {error}"
            show(f"\nSTEP {step}  TOOL    {name} {args}\n        RESULT  {result}")
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result)})        # result goes back
    return "Stopped: too many steps."                               # the stop rule


if __name__ == "__main__":
    goal = " ".join(sys.argv[1:]) or \
        "Find flights from Dubai to Istanbul under 300 dollars, with one bag."
    print("GOAL:", goal)
    print("\n" + run_agent(goal))
