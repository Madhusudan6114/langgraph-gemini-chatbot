# 🤖 LangGraph Gemini AI Chatbot

An interactive AI-powered conversational chatbot built using **LangGraph, Google Gemini API, LangChain and Streamlit**.

## 🚀 Features

- AI-powered conversations using Google Gemini.
- Graph-based chatbot workflow using LangGraph.
- State management using TypedDict and add_messages.
- Conversation history management.
- Interactive and responsive Streamlit interface.
- Custom dark-themed UI.

## 🛠️ Tech Stack

- Python
- LangGraph
- LangChain
- Google Gemini API
- Streamlit
- Python-dotenv

## 🏗️ Project Architecture

User Input → Streamlit Interface → LangGraph Workflow → Chat Node → Gemini API → AI Response

## 📂 Project Structure

```text
langgraph-gemini-chatbot/
├── backend.py
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/langgraph-gemini-chatbot.git
```

2. Navigate to the project:

```bash
cd langgraph-gemini-chatbot
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```env
GOOGLE_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

## 📚 Concepts Learned

- LangGraph StateGraph
- Nodes and Edges
- START and END
- TypedDict and Annotated
- Message state management
- Gemini LLM integration
- Streamlit session state

## 👨‍💻 Author

Madhusudan

## Application Preview

![LangGraph Gemini Chatbot](screenshots/chatbot-demo.png)

