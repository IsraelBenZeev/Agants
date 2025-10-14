import json
from openai import responses
from pydantic import BaseModel
# from app import , system_prompt
from models import deepseek
from systems_poromts import evaluator_prompt,system_prompt

def evaluator_user_prompt(reply, message, history):
    user_prompt = (
        f"Here's the conversation between the User and the Agent: \n\n{history}\n\n"
    )
    user_prompt += f"Here's the latest message from the User: \n\n{message}\n\n"
    user_prompt += f"Here's the latest response from the Agent: \n\n{reply}\n\n"
    user_prompt += "Please evaluate the response, replying with whether it is acceptable and your feedback."
    return user_prompt


class Evaluation(BaseModel):
    is_acceptable: bool
    feedback: str


def evaluate(reply, message, history) -> Evaluation:
    messages = [{"role": "system", "content": evaluator_prompt}] + [
        {"role": "user", "content": evaluator_user_prompt(reply, message, history)}
    ]
    response = deepseek.chat.completions.create(
        model="deepseek-chat", messages=messages
    )
    print("answer of the evaluate: ", response.choices[0].message.content)
    response = json.loads(response.choices[0].message.content)
    print("response: ", response)
    return Evaluation(**response)



def rerun(reply, message, history, feedback):
    updated_system_prompt = (
        system_prompt
        + "\n\n## Previous answer rejected\nYou just tried to reply, but the quality control rejected your reply\n"
    )
    updated_system_prompt += f"## Your attempted answer:\n{reply}\n\n"
    updated_system_prompt += f"## Reason for rejection:\n{feedback}\n\n"
    messages = (
        [{"role": "system", "content": updated_system_prompt}]
        + history
        + [{"role": "user", "content": message}]
    )
    response = deepseek.chat.completions.create(
        model="deepseek-chat", messages=messages
    )
    return response.choices[0].message.content
