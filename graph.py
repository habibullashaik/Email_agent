from langgraph.graph import START,END,StateGraph
from langgraph.graph.message import add_messages
from typing import Annotated
from typing_extensions import TypedDict
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

from composer_agent import compose_email
from sender_agent import run_sender_agent

class EmailState(TypedDict):
    topic:str
    context:str
    recipient:str
    subject:str
    body:str
    send_result:str

def composer(state:EmailState)->dict:
    draft = compose_email(state['topic'],state.get('context',""))
    return {"subject":draft.subject,"body":draft.body}


def sender_node(state:EmailState)->dict:
    result = run_sender_agent(state['recipient'],state['subject'],state['body'])
    return {"send_result":result}


def build_graph():
    graph = StateGraph(EmailState)
    graph.add_node("composer",composer)
    graph.add_node("sender_node",sender_node)

    graph.add_edge(START,"composer")
    graph.add_edge("composer","sender_node")
    graph.add_edge("sender_node",END)

    return graph.compile()

if __name__ =='__main__':
    app = build_graph()

    final_state = app.invoke({
        "topic":"requesting 2days leave for home seek",
        "context":"to manager about missing home ",
        "recipient":"kalagamadhu5@gmail.com"
    })

    print("Subject\n:",final_state['subject'])
    print("+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    print("Body:\n",final_state['body'])
    print('+++++++++++++++++++++++++++++++++++++++++++++++++++++++++++')
    print("Message status:\n",final_state['send_result'])

