from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from pydantic import BaseModel,Field

load_dotenv()
llm = ChatGroq(model = "llama-3.3-70b-versatile")

class Composer(BaseModel):
    subject:str = Field(description="A concise , Professional email subject")
    body:str = Field(description="Full form email body, with greeting and signing off")

structured_llm = llm.with_structured_output(Composer)

email_creator = ChatPromptTemplate(
    [
        ("system",
        """Your a professional email writer. Given a topic, write a formal well structured email.
        Use a proper greeting , clear body paragraphs in simple and polite signing off (regards).
        Do not invent names unless the user mention name of recipient."""
        
        ),
        ("human","""Write a formal email about: {topic}\n\n Additional context:{context}""")
    ]
)

def compose_email(topic:str,context:str)->Composer:
    """Run the composer agent and return a structured email draft"""
    chain =email_creator|structured_llm
    return chain.invoke(
        {"topic":topic,"context":context or None}
        )

if __name__=='__main__':
    draft = compose_email("requesting a 3 days extension on the project deadline ","this is for manager")
    print("Subject: \n",draft.subject)
    print("=================================================================")
    print("Body:\n",draft.body)
    print("=====================================================================")
    print(draft)