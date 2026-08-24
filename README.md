# 💼 LinkedIn Post Generator Agent

An AI-powered **LinkedIn Post Generator Agent** built with **Python, LangChain, Groq, gpt oss 20b, and Streamlit**.

The application allows users to provide a topic and preferred language, then automatically generates a professional, engaging LinkedIn post along with relevant hashtags.

---

## 🚀 Features

- 🤖 AI-powered LinkedIn post generation
- 🌐 Multi-language post generation
- 🧠 LangChain-based AI agent
- 🛠️ Custom hashtag generation tool
- ⚡ Fast inference using Groq
- ✍️ Editable generated posts
- 👀 LinkedIn-style post preview
- 🔄 Regenerate posts
- 🧹 Clear/reset functionality
- 📊 Word and character count
- ⬇️ Download generated posts as `.txt`
- 🔐 API key stored securely using environment variables
- 🎨 Interactive Streamlit interface

---

## 🏗️ Project Architecture

```text
                    ┌──────────────────────┐
                    │        User          │
                    │                      │
                    │ Topic + Language     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │      Frontend        │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │  LinkedIn Generator  │
                    │      Function        │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   LangChain Agent    │
                    │                      │
                    │  System Prompt +     │
                    │      Tools           │
                    └──────────┬───────────┘
                               │
                    ┌──────────┴───────────┐
                    │                      │
                    ▼                      ▼
          ┌──────────────────┐    ┌──────────────────┐
          │  gpt oss 20b     │    │ Hashtag Tool     │
          │   via Groq       │    │ suggest_hashtags │
          └──────────────────┘    └────────┬─────────┘
                    │                     │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Final LinkedIn     │
                    │        Post          │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Streamlit UI         │
                    │ Preview + Edit +     │
                    │ Download             │
                    └──────────────────────┘
```
---

## 🧠 How It Works

The application follows an agent-based workflow:

### 1. User Input

The user provides:

- Topic
- Preferred language

For example:

```text
Topic:
Recently completed a machine learning project on brain tumor segmentation

Language:
English
```

### 2. LangChain Agent

The input is passed to a LangChain agent.

The agent receives a system prompt that defines its role as a:

> Professional LinkedIn content writer and career branding expert.

The prompt also specifies the desired structure, tone, language, and hashtag requirements.

### 3. LLM Processing

The agent uses **gpt oss 20b** through **Groq** to generate the LinkedIn content.

### 4. Tool Calling

The agent has access to a custom LangChain tool:

```python
@tool
def suggest_hashtags(topic: str) -> str:
```

The tool generates 3–5 relevant LinkedIn hashtags based on the topic.

This demonstrates how an AI agent can use tools to accomplish a task instead of relying only on a single LLM response.

### 5. Final Output

The final generated post is returned to the Streamlit application.

The user can:

- Preview the post
- Edit it
- Regenerate it
- View word/character counts
- Download it as a text file

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **LangChain** | AI agent framework |
| **Groq** | LLM inference platform |
| **OPENAI-GPT-OSS-20b** | Large Language Model |
| **Streamlit** | Interactive frontend |
| **python-dotenv** | Environment variable management |

---

## 📁 Project Structure

```text
Linkedin Post Agent/
│
├── venv/
│
├── .env
├── .gitignore
├── agent.py
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

### File Description

#### `agent.py`

Contains the AI agent implementation.

It includes:

- Groq LLM configuration
- LangChain tool
- Agent prompt
- Agent creation
- LinkedIn post generation function

#### `app.py`

Contains the Streamlit frontend.

It provides:

- User input
- Language selection
- Generate button
- Regenerate button
- Post preview
- Post editing
- Statistics
- Download functionality

#### `main.py`

Provides a simple terminal-based interface for testing the backend agent without Streamlit.

#### `.env`

Stores environment variables such as the Groq API key.

#### `requirements.txt`

Contains the Python dependencies required to run the project.

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/your-username/linkedin-post-generator-agent.git
```

Navigate to the project:

```bash
cd linkedin-post-generator-agent
```

---

## 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

---

## 3. Install Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

If `requirements.txt` has not been created yet, install the packages manually:

```bash
pip install langchain langchain-core langchain-groq python-dotenv streamlit
```

---

## 🔑 4. Configure API Key

Create a `.env` file in the root directory:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Replace:

```text
your_groq_api_key_here
```

with your actual Groq API key.

### Important

Never commit your `.env` file to GitHub.

Add it to `.gitignore`:

```text
.env
venv/
__pycache__/
*.pyc
```

---

# ▶️ Running the Application

## Streamlit Application

Start the interactive frontend using:

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser.

---

## 💻 Running the Terminal Version

You can also test the backend without Streamlit:

```bash
python main.py
```

You will be prompted for:

```text
Enter the topic of your post:
Enter the language:
```

---

# 🖥️ Example Usage

### Input

```text
Topic:
I recently completed my machine learning project on brain tumor segmentation

Language:
English
```

### Output

The agent generates a professional LinkedIn post containing:

- A strong opening hook
- Main content
- Personal/professional insight
- Engagement-focused closing
- Relevant LinkedIn hashtags

The generated content can then be edited before publishing.

---

# 🤖 Agent Prompt

The agent is instructed to behave as a professional LinkedIn content writer and career branding expert.

The prompt defines:

- Writing language
- Post structure
- Professional tone
- Human-like writing style
- Engagement strategy
- Hashtag requirements

A simplified version of the workflow is:

```text
User Topic
    ↓
Agent Prompt
    ↓
Llama 3.3 70B
    ↓
Tool Calling
    ↓
Hashtag Generation
    ↓
Final LinkedIn Post
```

---

# 🛠️ Custom Tool

The project contains a custom LangChain tool:

```python
@tool
def suggest_hashtags(topic: str) -> str:
    """Suggest 3-5 relevant LinkedIn hashtags for a given topic."""
```

The tool:

1. Receives the topic.
2. Creates a hashtag-generation prompt.
3. Sends the prompt to the LLM.
4. Returns 3–5 relevant hashtags.
5. The agent incorporates the hashtags into the final post.

This component demonstrates **tool calling in an AI agent workflow**.

---

# 🔐 Environment Variables

The project uses `python-dotenv` to load environment variables.

Example:

```python
import os
from dotenv import load_dotenv

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
```

This prevents sensitive credentials from being hard-coded into the application.

---

# 📦 Requirements

Example `requirements.txt`:

```text
langchain
langchain-core
langchain-groq
python-dotenv
streamlit
```

For reproducible deployments, it is recommended to generate the requirements file from the project's virtual environment:

```bash
pip freeze > requirements.txt
```

---

# 🎯 Learning Objectives

This project demonstrates practical implementation of:

- Large Language Models
- Prompt Engineering
- AI Agents
- LangChain
- Tool Calling
- LLM API Integration
- Environment Variable Management
- Streamlit Application Development
- Interactive AI Applications

---

# 🚀 Future Improvements

Several features can be added to make the application more powerful.

### ✨ Content Customization

Allow users to select:

- Professional tone
- Casual tone
- Inspirational tone
- Storytelling tone
- Educational tone

### 📏 Post Length

Allow users to choose:

```text
Short
Medium
Long
```

### 🎯 Target Audience

Users could specify the target audience:

```text
Recruiters
Developers
Data Scientists
Researchers
Entrepreneurs
Students
```

### 📝 Existing Post Improvement

Allow users to paste an existing LinkedIn post and ask the agent to:

- Improve grammar
- Make it more engaging
- Make it more professional
- Improve the hook
- Add relevant hashtags

### 📚 Post History

Store previously generated posts so users can access them later.

### 🔌 Additional AI Tools

The agent could be extended with tools for:

- Trending topic research
- LinkedIn headline generation
- Profile summary generation
- Keyword optimization
- Content idea generation

### 🌐 Deployment

The application can eventually be deployed using platforms such as:

- Streamlit Community Cloud
- Hugging Face Spaces
- Render
- Docker-based deployment

---

# 🔒 Security Notes

- Never expose your Groq API key publicly.
- Keep `.env` out of version control.
- Do not commit API keys to GitHub.
- Use environment variables for secrets.
- Consider API usage limits when deploying publicly.

---

# 📌 Project Highlights

The main strength of this project is that it combines **LLM capabilities with an agent-based architecture**.

Instead of simply sending a prompt to an LLM, the application provides the model with a custom tool that it can use as part of the generation workflow.

The project therefore demonstrates a practical example of:

```text
LLM + Agent + Tool + Frontend
```

---

# 👨‍💻 Author

**Ratul Podder**

Computer Science & Engineering  
Data Science

---

# ⭐ Acknowledgements

This project was built using:

- LangChain
- Groq
- Llama
- Streamlit
- Python

---

## 📄 License

This project is intended for educational and demonstration purposes.