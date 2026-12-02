"""An AI agent that uses eStats tools through function calling.

Works with any model behind an OpenAI-compatible Chat Completions API (OpenAI, Azure OpenAI,
OpenRouter, Groq, Together, a local Ollama or vLLM server, ...).

    pip install openai requests
    export ESTATS_API_KEY="est_..."
    export OPENAI_API_KEY="..."            # the model provider's key
    export MODEL="your-model-name"         # any model that supports tool/function calling
    # export OPENAI_BASE_URL="https://..." # for providers other than OpenAI
    python function_calling.py "Find low-competition keywords for dog bandanas and write 13 tags"

The agent gets every eStats tool (GET /api/v1/agent/tools returns them in the function format),
the model picks tools and arguments, and this script runs them with POST /api/v1/agent/tools/<name>.
"""
import json
import os
import sys

from openai import OpenAI

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from estats_client import Estats, EstatsError  # noqa: E402

MAX_TURNS = 8
SYSTEM = ("You are an Etsy research assistant. Use the eStats tools for live Etsy data instead of guessing. "
          "When a tool result has status 'processing', call the tool named in next_step. "
          "Image results are download links valid for 24 hours.")


def main(question: str):
    estats = Estats()
    llm = OpenAI()  # reads OPENAI_API_KEY and OPENAI_BASE_URL
    model = os.environ["MODEL"]
    tools = estats.tools()
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": question}]

    for _ in range(MAX_TURNS):
        reply = llm.chat.completions.create(model=model, messages=messages, tools=tools).choices[0].message
        messages.append(reply)
        if not reply.tool_calls:
            print(reply.content)
            return
        for call in reply.tool_calls:
            args = json.loads(call.function.arguments or "{}")
            print(f"→ {call.function.name}({json.dumps(args, ensure_ascii=False)})", file=sys.stderr)
            try:
                result = estats.run(call.function.name, **args)
            except EstatsError as exc:
                result = {"error": exc.code, "message": exc.message}
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result, ensure_ascii=False)[:20000]})
    print("Stopped after", MAX_TURNS, "turns.")


if __name__ == "__main__":
    main(" ".join(sys.argv[1:]) or "What Etsy keywords are trending for Christmas, and which have low competition?")
