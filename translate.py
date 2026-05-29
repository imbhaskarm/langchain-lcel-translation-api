import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

system_template = "Translate the following into {language}:"

prompt = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", "{text}")
])

parser = StrOutputParser()

# ⚠️ Updated from deprecated chaining style → LCEL pipe operator (latest as of 2025)
chain = prompt | model | parser

if __name__ == "__main__":
    result = chain.invoke({"language": "French", "text": "Hello, how are you?"})
    print(result)
