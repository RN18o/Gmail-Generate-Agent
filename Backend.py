from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from langchain_core.runnables import RunnableLambda

from prompts import *
from Schema import *

# Load environment
load_dotenv()
KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-2.5-flash")


# SINGLE LLM INSTANCE
llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    temperature=0.3,
    google_api_key=KEY,
)


def generate_email(user_query: str):
    if not user_query.strip():
        return "Please enter a valid request."

    try:
        # Convert LLM into structured versions once
        llm_schema1 = llm.with_structured_output(Schema1)
        llm_schema2 = llm.with_structured_output(Schema2)
        llm_schema3 = llm.with_structured_output(Schema3)

        # Templates
        explaination_prompt = PromptTemplate(
            template=prompt1, input_variables=["query"]
        )

        summary_prompt = PromptTemplate(
            template=prompt2,
            input_variables=[
                "user_name", "role", "package",
                "company_name", "hr_name", "subject", "experience"
            ]
        )

        improvement_prompt = PromptTemplate(
            template=prompt3,
            input_variables=['subject', 'email', 'improve_email']
        )

        # Mapping Functions
        def _schema1_to_p2_input(schema1: Schema1):
            return {
                "subject": schema1['subject'],
                "user_name": schema1['user_name'],
                "role": schema1["role"],
                "package": schema1["package"],
                "company_name": schema1["company_name"],
                "hr_name": schema1["hr_name"],
                "experience": schema1.get("experience", "not provided")
            }

        def _schema2_to_p3_input(schema2: Schema2):
            return {"subject": schema2['subject'], "email": schema2['email'], "improve_email": ""}

        # Build Chain
        stage1 = explaination_prompt | llm_schema1
        stage2 = RunnableLambda(_schema1_to_p2_input) | summary_prompt | llm_schema2
        stage3 = RunnableLambda(_schema2_to_p3_input) | improvement_prompt | llm_schema3

        chain = stage1 | stage2 | stage3

        result = chain.invoke({"query": user_query})

        final_email = result.get('improve_email', None)

        return final_email if final_email else "Model returned empty result."

    except Exception as e:
        return f" Error Occurred: {str(e)}"
