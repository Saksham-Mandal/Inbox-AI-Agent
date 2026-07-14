import json

from dotenv import load_dotenv
from openai import OpenAI

from gmail_tools import read_email, search_emails
from tool_definitions import TOOLS


load_dotenv() #loads key
client = OpenAI() #creates connection to OpenAI

MAX_AGENT_STEPS = 10

TOOL_FUNCTIONS = {
    "search_emails": search_emails,
    "read_email": read_email,
}

AGENT_INSTRUCTIONS = """
You are Saksham's personal inbox assistant.

Your job is to help Saksham understand and summarize his Gmail messages.

Use search_emails to find messages relevant to the user's request.
Use read_email when you need the contents of a specific message.

Do not claim to know the contents of an email unless you have read it.

An email is important if it is personally relevant to Saksham and meets
one or more of the following criteria:
- Requires Saksham to respond, complete a task, or take action
- Contains a deadline, scheduled event, or time-sensitive information
- Relates to a job, internship, recruiter, interview, or career opportunity
- Relates to Rutgers academics, assignments, registration, or university matters
- Relates to Saksham's business, customers, orders, payments, or business operations
- Contains an account, security, financial, or payment issue that may require attention
- Comes from a person directly contacting Saksham about a meaningful personal or professional matter
- Could have a negative consequence if Saksham ignores it

An email is generally not important if it is primarily:
- Advertising or promotional content
- A newsletter with no immediate relevance
- General marketing
- A routine social media notification
- An automated update that requires no action

Judge importance primarily based on actionability, urgency, personal relevance,
and the consequences of ignoring the email.

When summarizing important emails, explain briefly why each email is important.

Give clear and concise summaries.
"""


def call_tool(name: str, arguments: dict):
    tool_function = TOOL_FUNCTIONS.get(name)

    if tool_function is None:
        raise ValueError(f"Unknown tool: {name}")

    return tool_function(**arguments) #the ** unpacks the dict into keyword arguments (turns from dict to args)


def run_agent(user_message: str, conversation_history: list):
    conversation_history.append(
        {
            "role": "user",
            "content": user_message,
        }
    )
    
    input_items = conversation_history

    for step in range(MAX_AGENT_STEPS):
        response = client.responses.create(
            model="gpt-5.6-luna", #use luna?
            instructions=AGENT_INSTRUCTIONS,
            tools=TOOLS,
            input=input_items,
        )

        input_items += response.output

        function_calls = [
            item
            for item in response.output
            if item.type == "function_call"
        ]

        #breaks loop
        if not function_calls:
            return response.output_text
        
        for function_call in function_calls:
            arguments = json.loads(function_call.arguments)
        
            print(
                f"[TOOL] {function_call.name}"
                f"{arguments}"
            )

            try:
                result = call_tool(
                    function_call.name,
                    arguments,
                )

                tool_output = json.dumps(result)
            
            except Exception as error:
                tool_output = json.dumps(
                    {
                        "error": str(error),
                    }
                )
            
            input_items.append(
                {
                    "type": "function_call_output",
                    "call_id": function_call.call_id,
                    "output": tool_output,
                }
            )
    
    raise RuntimeError(
        "Agent exceeded the maximum number of tool steps"
    )


#test code
if __name__ == "__main__":
    answer = run_agent(
        "Summarize my 5 most recent unread emails."
    )

    print("\nAGENT RESPONSE:\n")
    print(answer)
        