from urllib3 import response
import json
import gradio as gr
from toolProductINfo import get_product_info_tool, getProductInfo
from evaluate import evaluate, rerun
from models import gemini
from systems_poromts import system_prompt

tools = [{"type": "function", "function": get_product_info_tool}]


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        tool = globals().get(tool_name)
        result = tool(**arguments) if tool else {}

        print("results: ", result)
        results.append(
            {
                "role": "tool",
                "content": json.dumps(result),
                "tool_call_id": tool_call.id,
            }
        )
    return results


def chat(message, history):
    messages = (
        [{"role": "system", "content": system_prompt}]
        + history
        + [{"role": "user", "content": message}]
    )
    done = False
    while not done:
        response = gemini.chat.completions.create(
            model="gemini-2.0-flash", messages=messages, tools=tools
        )
        finish_reason = response.choices[0].finish_reason
        if finish_reason == "tool_calls":
            print("Tool called")
            message_from_model = response.choices[0].message
            tool_calls = message_from_model.tool_calls or []
            print("tool_calls: ", tool_calls)
            results = handle_tool_calls(tool_calls)
            messages.append(message_from_model)
            messages.extend(results)
        else:
            done = True
    reply = response.choices[0].message.content
    evaluation = evaluate(reply, message, history)
    print("evaluation: ", evaluation)
    if evaluation.is_acceptable:
        print("Passed evaluation - returning reply")
    else:
        reply = rerun(reply, message, history, evaluation.feedback)
    return reply


gr.ChatInterface(chat, type="messages").launch()
