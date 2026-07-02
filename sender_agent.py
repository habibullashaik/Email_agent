import os
import smtplib
from email.message import EmailMessage
from langchain_groq import ChatGroq
from langchain_core.messages import ToolMessage,HumanMessage
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()
EMAIL = os.getenv("EMAIL_ADDRESS")
PASSWORD = os.getenv("EMAIL_PASSWORD")
llm = ChatGroq(model="llama-3.3-70b-versatile")
@tool
def send_email(recipient:str,subject:str,body:str)->str:
    """Use this tool for sending an email"""
    try:
        message = EmailMessage()
        message['From'] = EMAIL
        message['To'] = recipient
        message['Subject'] = subject
        message.set_content(body)
        with smtplib.SMTP_SSL("smtp.gmail.com",465) as st:
            st.login(EMAIL,PASSWORD)
            st.send_message(message)
        return "Sent Successfully"

    except Exception as e:
        return f"Error {e}"

tools = [send_email]
tool_registry = {"send_email":send_email}
llm_with_send = llm.bind_tools(tools)

def run_sender_agent(recipient:str,subject:str,body:str)->str:
    """Use this tool when user ask for sending email"""
    instructions = (
    f"Send an email to {recipient} with subject '{subject}' and this body:\n\n"
    f"{body}\n\nUse the send_email tool to do this."
)
    message =[HumanMessage(content=instructions)]
    
    ai_msg = llm_with_send.invoke(message)
    message.append(ai_msg)

    if not ai_msg.tool_calls:
        return "User did not calls the sender agent"
    
    for tool_call in ai_msg.tool_calls:
        tool_name = tool_call['name']

        tool_args = tool_call['args']

        selected_tool = tool_registry.get(tool_name)
        tool_result = selected_tool.invoke(tool_args)

        message.append(ToolMessage(content=str(tool_result),tool_call_id = tool_call['id']))

        result = tool_result
    
    return result

if __name__ == "__main__":
    print(run_sender_agent("kalagamadhu5@gmail.com","Email Test","Full body checkup"))
