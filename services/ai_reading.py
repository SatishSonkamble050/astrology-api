from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os



load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)


def generate_ai_reading(data):
    prompt = ChatPromptTemplate.from_template("""
        You are an expert astrologer.

        Explain the following birth chart in simple human language.

        Sun: {sun}
        Moon: {moon}
        Ascendant: {ascendant}

        Also include:
        - Personality
        - Emotions
        - Career suggestion

        Keep it simple and friendly.
        """)

    chain = prompt | llm

    response = chain.invoke({
        "sun": data["planets"]["sun"]["sign"],
        "moon": data["planets"]["moon"]["sign"],
        "ascendant": data["ascendant"]["sign"]
    })

    return response.content