# AI Intelligence Hub

## 🚀 Project Overview

The AI Intelligence Hub is a professional, full-stack web application built with Python and Streamlit. It provides a suite of advanced Natural Language Processing (NLP) tools, including text summarization, sentiment analysis, text generation, question answering, and multilingual translation.

This project demonstrates proficiency in building and deploying AI-powered applications, managing dependencies, and creating a user-friendly interface for complex tasks.

## ✨ Features

- **Text Summarizer**: Condenses long articles or documents into concise summaries.
- **Sentiment Analysis**: Analyzes text to determine the emotional tone (positive, negative, neutral).
- **Text Generator**: Generates creative and coherent text based on a user-provided prompt.
- **Question Answering**: Finds precise answers to questions within a given context, with a highlighted answer location.
- **Multilingual Translator**: Translates text between multiple languages, including English, French, German, Spanish, Hindi, Telugu, and Kannada.
- **Named Entity Recognition (NER)**: Identifies and classifies named entities (e.g., names, locations, organizations) in text.
- **Text-to-Speech**: Converts AI-generated text output into playable audio.
- **Persistent Activity Log**: Stores a history of all user interactions in a local file, which persists even after the app is closed.

## ⚙️ Technologies Used

- **Frontend/Backend**: Python, Streamlit
- **AI/ML**: Hugging Face `transformers` library
- **Model Backend**: `torch` (for model inference)
- **Audio Generation**: `gTTS` (Google Text-to-Speech)
- **Data Persistence**: Python's built-in `json` and `os` libraries for local file handling.

## 📦 How to Run the App Locally

1.  **Clone the Repository**:
    ```bash
    git clone [https://github.com/mounimounish/AI_Intelligence_Hub.git](https://github.com/mounimounish/AI_Intelligence_Hub.git)
    cd AI_Intelligence_Hub
    ```

2.  **Set up the Python Environment**:
    It is highly recommended to use a virtual environment.
    ```bash
    # Create a virtual environment
    python -m venv venv

    # Activate the virtual environment
    # On Windows: venv\Scripts\activate
    # On macOS/Linux: source venv/bin/activate
    ```

3.  **Install Dependencies**:
    The required libraries are listed in `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the App**:
    ```bash
    streamlit run app.py
    ```
    The app will open in your default web browser at `http://localhost:8501`.

## 📁 Project Structure
```AI_Intelligence_Hub/
│├── app.py                  # Main Streamlit application
│├── requirements.txt        # List of dependencies
│├── README.md               # Project documentation
│├── LICENSE.md              # License information
│├── .gitignore              # Git ignore file
│├── venv/                   # Virtual environment (not included in repo)
│├── temp_audio.mp3         # Temporary audio file for text-to-speech
│└── activity_log.json      # Persistent activity log file
```
## 📝 License

This project is licensed under the MIT License - see the LICENSE.md file for details.

---

### 4. Other Files for a Professional Touch

To make the project look even more robust, include these standard files in your repository:

* **`.gitignore`**: This file tells Git to ignore certain files that should not be in your repository, such as virtual environment folders and temporary files. This keeps your repository clean.
    ```
    # Virtual environment
    venv/
    
    # Python files
    __pycache__/
    *.pyc
    
    # Streamlit files
    .streamlit/
    temp_audio.mp3
    activity_log.json
    
    # IDE files
    .vscode/
    .idea/
    ```

* **`LICENSE.md`**: Including a license file is a professional courtesy and a legal necessity for open-source projects. The MIT License is a common choice as it is very permissive. You can generate one from [choosealicense.com](https://choosealicense.com/).

These files, combined with your impressive `app.py`, create a professional-grade project that will clearly demonstrate your skills and be a strong asset for your resume.

***

For a visual guide on building a `requirements.txt` file and other best practices, check out a tutorial like this one. [How to Create requirements.txt File with One Command](https://www.youtube.com/watch?v=Tzda0Q2zfPA) This video is relevant because it shows how to use `pipreqs` to automatically generate a `requirements.txt` file, which is a useful skill for managing project dependencies.
http://googleusercontent.com/youtube_content/1