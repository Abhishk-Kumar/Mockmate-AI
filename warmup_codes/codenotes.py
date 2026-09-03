# fetching llm output using TypedDict 

from typing import TypedDict, Annotated, Optional , Literal
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()


# class Person(TypedDict):
#     name=str,
#     age=int 

# new_person: Person= {'name':'Abhishek', 'age':35}
# print(new_person['name'])

class review(TypedDict):
    summary:Annotated[str, "A brief summary of the review"]
    sentiment:Annotated[Literal["pos", "neg", "neu"], "The sentiment of the review, which can be either positive, negative, or neutral"]
    pros: Annotated[
        Optional[list[str]],
        "List of advantages mentioned in the review"
    ]
    cons:Annotated[list[str], "A list of cons mentioned in the review"]

model=ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
structured_model=model.with_structured_output(review)
result=structured_model.invoke("""The phone offers excellent performance with its Snapdragon 8 Gen 2 processor, delivering smooth multitasking, efficient thermal management, and strong gaming performance even under heavy load. Its 6.7-inch AMOLED display with a 120Hz refresh rate looks sharp and fluid, while the 5000mAh battery provides dependable all-day usage with fast charging support. The 50MP main camera captures detailed daylight shots with good dynamic range, making it a strong all-round flagship option.
On the downside, the phone can feel slightly bulky during extended use due to its large battery and display size. Low-light photography is decent but not class-leading, with some noise in darker scenes, and the lack of expandable storage may be limiting for users who store large media files or games.""")

print(result.keys())
print(result['pros'])
print(result['cons'])
print(result['sentiment'])


# fetching llm output using pydantic models instead of TypedDict for better validation and error handling
from typing import Annotated, Optional , Literal
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import os
load_dotenv()



class review(BaseModel):
    summary:str=Field(description="A brief summary of the review")
    sentiment:Literal["pos", "neg", "neu"]=Field(description="The sentiment of the review, which can be either positive, negative, or neutral") 
    pros:Optional[list[str]]=Field(default=None, description="List of advantages mentioned in the review")
    cons:list[str]=Field(default=None, description="A list of cons mentioned in the review")




    # summary:Annotated[str, "A brief summary of the review"]
    # sentiment:Annotated[Literal["pos", "neg", "neu"], "The sentiment of the review, which can be either positive, negative, or neutral"]
    # pros: Annotated[
    #     Optional[list[str]],
    #     "List of advantages mentioned in the review"
    # ]
    # cons:Annotated[list[str], "A list of cons mentioned in the review"]

model=ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
structured_model=model.with_structured_output(review)
result=structured_model.invoke("""The phone offers excellent performance with its Snapdragon 8 Gen 2 processor, delivering smooth multitasking, efficient thermal management, and strong gaming performance even under heavy load. Its 6.7-inch AMOLED display with a 120Hz refresh rate looks sharp and fluid, while the 5000mAh battery provides dependable all-day usage with fast charging support. The 50MP main camera captures detailed daylight shots with good dynamic range, making it a strong all-round flagship option.
On the downside, the phone can feel slightly bulky during extended use due to its large battery and display size. Low-light photography is decent but not class-leading, with some noise in darker scenes, and the lack of expandable storage may be limiting for users who store large media files or games.""")

print(result)


# fetching llm output using JSOn schema ..used when we work with multiple languages as json is universal lyk backend in py and frontend in js language n both require json schema so we can use json schema for better compatibility and ease of integration between different components of the application

from typing import Optional, Literal
from langchain_groq import ChatGroq
from dotenv import load_dotenv
# from pydantic import BaseModel, Field
import os

load_dotenv()


review_schema = {
    "type": "object",
    "title": "review",
    "properties": {
        "summary": {
            "type": "string",
            "description": "A brief summary of the review"
        },
        "sentiment": {
            "type": "string",
            "enum": ["pos", "neg", "neu"],
            "description": "The sentiment of the review"
        },
        "pros": {
            "type": ["array", "null"],
            "items": {"type": "string"},
            "description": "List of advantages mentioned in the review",
            "default": None
        },
        "cons": {
            "type": ["array", "null"],
            "items": {"type": "string"},
            "description": "List of cons mentioned in the review",
            "default": None
        }
    },
    "required": ["summary", "sentiment"]
}


model = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

structured_model = model.with_structured_output(review_schema)

result = structured_model.invoke("""
The phone offers excellent performance with its Snapdragon 8 Gen 2 processor, delivering smooth multitasking, efficient thermal management, and strong gaming performance even under heavy load. Its 6.7-inch AMOLED display with a 120Hz refresh rate looks sharp and fluid, while the 5000mAh battery provides dependable all-day usage with fast charging support. The 50MP main camera captures detailed daylight shots with good dynamic range, making it a strong all-round flagship option.

On the downside, the phone can feel slightly bulky during extended use due to its large battery and display size. Low-light photography is decent but not class-leading, with some noise in darker scenes, and the lack of expandable storage may be limiting for users who store large media files or games.
""")

print(result)



# with_structured output method has 2 ways of calling function calling or json mode..above is json mode 
# function calling is for agents etc if we have to call something both example given below

# function calling or tool calling way

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

llm_with_tools = llm.bind_tools([multiply])

response = llm_with_tools.invoke("What is 12 multiplied by 7?")

print(response)

# json data or pydantic way way already seen still eg

from typing import Optional, Literal
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pydantic import BaseModel, Field
import os

load_dotenv()


class Review(BaseModel):
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["pos", "neg", "neu"] = Field(
        description="The sentiment of the review"
    )
    pros: Optional[list[str]] = Field(
        default=None,
        description="List of advantages mentioned in the review"
    )
    cons: Optional[list[str]] = Field(
        default=None,
        description="List of disadvantages mentioned in the review"
    )


llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

structured_llm = llm.with_structured_output(Review)

response = structured_llm.invoke("""
The phone is fast, smooth, and has excellent battery life.
However, the camera struggles in low light and the device feels bulky.
""")

print(response)