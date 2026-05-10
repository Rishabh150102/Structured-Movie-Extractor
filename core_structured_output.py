from dotenv import load_dotenv

load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Optional, List
from langchain_core.output_parsers import PydanticOutputParser

# Code for Using Mistral model.
model = ChatMistralAI(model = "mistral-small-2506")

# We are creating a schema for the structured output.
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

# Parses LLM output into a structured Movie object using Pydantic schema (validates fields and types)
parser = PydanticOutputParser(pydantic_object=Movie)



prompt = ChatPromptTemplate.from_messages(
 [
     ('system',
        """Extract movie information from the paragraph
        {format_instructions}"""),
        ('human', "Paragraph: {paragraph}")
 ]
)

para = input("Enter a paragraph about a movie: ")

final_prompt = prompt.invoke(
    {"paragraph": para,
     'format_instructions': parser.get_format_instructions()
     }
)

# print(parser.get_format_instructions())

response = model.invoke(final_prompt)

print(response.content)