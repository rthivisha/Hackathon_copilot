from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from prompts import hackathon_prompt

llm = ChatGoogleGenerativeAI(
model="gemini-3.5-flash",
temperature=0.5
)

chain = (
hackathon_prompt
| llm
| StrOutputParser()
)
