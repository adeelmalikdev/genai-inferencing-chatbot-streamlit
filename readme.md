# Gemini Chatbot

## Overview

Gemini Chatbot is a simple Streamlit-based web application that allows users to chat with Google's Gemini AI model through an interactive browser interface.

The project demonstrates how to connect a Python app with the Gemini API and maintain a basic chat history using Streamlit session state.

## Features

- Interactive chatbot interface
- Powered by Google Gemini API
- Streamlit-based web UI
- Maintains chat history during the session
- Simple and beginner-friendly project structure
- Separate example script for direct Gemini API inferencing

## Tech Stack

- Python 3.x
- Streamlit
- Google Gemini API
- google-generativeai
- google-genai

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/your-username/gemini-chatbot.git
cd gemini-chatbot
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Add your Gemini API key:

Create a `.env` file in the project root and add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

6. Run the Streamlit app:

```bash
streamlit run app.py
```

## Usage

After running the app, Streamlit will open a local browser window.

Enter your question in the chat input box and the Gemini model will generate a response. Previous messages remain visible during the current session.

You can also run the standalone inferencing script:

```bash
python inferencing.py
```

## Screenshots

![App UI](image.png)

## Future Improvements

- Move API key handling fully to environment variables
- Add error handling for failed API requests
- Add loading indicators while generating responses
- Support multiple Gemini models
- Add chat export functionality

## License

This project is licensed under the MIT License.

## Author

Muhammad Adeel Tariq