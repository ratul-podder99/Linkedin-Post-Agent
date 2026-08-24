import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool

load_dotenv()

# LLM 
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY"),
)


# Tool
@tool
def suggest_hashtags(topic: str) -> str:
    """Suggest 3-5 relevant LinkedIn hashtags for a given topic."""

    prompt = (
        f"Give 3 to 5 concise, popular LinkedIn hashtags "
        f"for the topic: {topic}. "
        f"Return only the hashtags, space-separated, no explanation."
    )

    response = llm.invoke(prompt)

    return response.content


tools = [suggest_hashtags]


# Agent 
system_prompt = """You are a professional LinkedIn content writer and career branding expert.

Your job is to write a LinkedIn post about the topic provided by the user.

Rules:
- Write ONLY in the requested language.
- Structure:
  1. Strong hook line
  2. 2-3 body paragraphs with insight or a personal-sounding angle
  3. Closing line with a call to engagement
- Tone: professional, engaging, human, and natural.
- Do not sound robotic or overly salesy.
- You MUST use the suggest_hashtags tool to generate relevant hashtags.
- Append 3-5 hashtags at the end.
- Do not add any preamble such as "Here's your post:".
- Output ONLY the final LinkedIn post.
"""


agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt,
)


def generate_linkedin_post(topic: str, language: str) -> str:

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": (
                        f"Write a LinkedIn post about: {topic}\n"
                        f"Language: {language}"
                    ),
                }
            ]
        }
    )

    return result["messages"][-1].content