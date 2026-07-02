from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage,HumanMessage
from dotenv import load_dotenv
from langchain_core.tools import tool
import json
import os

load_dotenv()
llm =ChatGroq(model = "llama-3.3-70b-versatile")

CONTACT_FILE = "contact.json"

def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        with open(CONTACT_FILE,"w") as f:
            json.dump([],f,indent=4
            )
    with open(CONTACT_FILE, "r") as f:
        return json.load(f)
def save_contacts(data):
    with open(CONTACT_FILE,"w") as f:
        json.dump(data,f,indent=4)


@tool
def add_contact(name:str,email:str)->str:
    """Add a new contact"""
    contact =load_contacts()
    for c in contact:
        if c['email'].lower() == email.lower():
            return "Contact already exists"
    contact.append({
        "name":name,
        "email":email
    })
    save_contacts(contact)
    return f"{name} added successfully"

@tool
def find_contact(name:str)->str:
    """Find email address by contact name"""
    contact = load_contacts()

    for c in contact:
        if c['name'].lower() == name.lower():
            return c['email']
    return "NOT_FOUND"

@tool
def get_all_contacts()->list:
    """Return all email addresses"""
    contact = load_contacts()

    return [c['email'] for c in contact]

@tool
def list_contacts()->list:
    """list all contacts"""
    return load_contacts()

tools = [add_contact,find_contact,get_all_contacts,list_contacts]
tool_registry = {
    "add_contact":add_contact,
    "find_contact":find_contact,
    "get_all_contacts":get_all_contacts,
    "list_contacts":list_contacts
}

llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = """
You are a Contact Management AI.

You ONLY manage contacts.

Available tools:

- add_contact
- find_contact
- get_all_contacts
- list_contacts

Rules:

1. Always use tools.

2. Never invent an email address.

3. If user asks:

"Send to 'name'"

Call find_contact.

4. If user asks:

"Send to all contacts"

Call get_all_contacts.

5. If user asks:

"Add name name@gmail.com"

Call add_contact.

6. Return only tool results.
"""

def run_contact_agent(user_req:str):
    message = [HumanMessage(content=SYSTEM_PROMPT+"\n\nUser Request:"+user_req)]

    ai_msg = llm_with_tools.invoke(message)
    message.append(ai_msg)

    if not ai_msg.tool_calls:
        return "No tool calls"

    for tool_call in ai_msg.tool_calls:
        tool_name = tool_call['name']
        tool_args = tool_call['args']

        selected_tool = tool_registry.get(tool_name)
        if selected_tool is None:
            return f"Unknown tool: {tool_name}"

        final_res = selected_tool.invoke(tool_args)
        message.append(ToolMessage(content=str(final_res),tool_call_id = tool_call['id']))

        result = final_res
    
    return result


if __name__ =='__main__':
    while True:
        query = input("You: ")
        if query.lower() == "exit":
            break
        result = run_contact_agent(query)

        print("Result:\n\n")
        print(result)

