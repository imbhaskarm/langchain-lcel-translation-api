import os
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langserve import add_routes
import uvicorn

load_dotenv()

# ⚠️ Updated from deprecated duplicate model init → single clean init (latest as of 2025)
model = ChatGroq(
    model="llama-3.1-8b-instant",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

system_template = "Translate the following into {language}:"

prompt = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", "{text}")
])

parser = StrOutputParser()
chain = prompt | model | parser

app = FastAPI(
    title="LangChain Translation Server",
    version="1.0",
    description="REST API for LangChain LCEL translation chain using Groq"
)

add_routes(app, chain, path="/chain")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
