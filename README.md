# 🤖 Streamlit GPT Chatbot

A **simple and stylish AI chatbot** built with **Streamlit** and the **OpenAI API**.
This application provides a clean chat interface where users can interact with different GPT models.

The UI includes **chat bubbles, model selection, conversation history, and a modern styled interface**.

---

# 🚀 Features

* 💬 **ChatGPT-style interface**
* 🧠 **Conversation memory using Streamlit session state**
* ⚙️ **Model selection from sidebar**
* 🎨 **Custom CSS styling with chat bubbles**
* 🔄 **Automatic UI refresh after each message**
* 📜 **Persistent chat history during the session**

---

# 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **OpenAI API**
* **HTML + CSS styling**

---

# 📂 Project Structure

```
Streamlit_Demo/
│
├── Streamlit_main.py          # Main Streamlit application
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/Streamlit_Demo.git
cd Streamlit_Demo
```

---

## 2️⃣ Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file:

```bash
pip install streamlit openai
```

---

# 🔑 Set OpenAI API Key

Set your OpenAI API key as an environment variable.

### Windows

```bash
set OPENAI_API_KEY=your_api_key_here
```

### Mac/Linux

```bash
export OPENAI_API_KEY="your_api_key_here"
```

---

# ▶️ Run the Application

```bash
streamlit run Streamlit_main.py 
or 
python -m streamlit run Streamlit_main.py
```

After running the command, Streamlit will open the app in your browser.

Default URL:

```
http://localhost:8501
```

---

# 🖥️ Application Overview

### Main Interface

* Chat input field for sending messages
* AI responses displayed in chat bubbles

### Sidebar

* Model selection
* App settings

### Supported Models

* `gpt-3.5-turbo`
* `gpt-4`
* `gpt-4o-mini`

---

# 💡 Example Usage

1. Select a GPT model from the sidebar.
2. Type your message in the chat box.
3. Click **Send**.
4. The AI response will appear in the chat interface.

---

# 📸 UI Features

* Modern gradient background
* User and AI chat bubbles
* Styled chat container
* Sidebar controls

---

# ⚠️ Error Handling

The application includes basic error handling:

* Displays API errors
* Prevents crashes during request failures

---

# 🔮 Future Improvements

Possible upgrades:

* 🌐 Streaming responses (token-by-token)
* 🎙 Voice input
* 📎 File upload support
* 🖼 Image generation
* 🧠 Persistent chat history (database)
* 🔐 User authentication

---

# 🤝 Contributing

Contributions are welcome!

Steps:

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Submit a Pull Request

---

# 📜 License

This project is licensed under the **MIT License**.

---

# ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!