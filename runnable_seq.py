from langchain_groq import ChatGroq

from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")

prompt = PromptTemplate(
template='Write a joke about{topic}',
input_variables=['topic']
)
parser = StrOutputParser()
chain = RunnableSequence(prompt,model,parser)
print(chain.invoke({'topic':'Narendra modi pm'}))