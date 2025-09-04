import streamlit as st
from transformers import pipeline
import json
import os
from gtts import gTTS

# Set up the UI page
st.set_page_config(
    layout="wide", 
    page_title="AI Intelligence Hub",
    initial_sidebar_state="expanded"
)

# --- 1. Fix Activity Log: Session State and Persistent Storage ---
LOG_FILE = "activity_log.json"

def load_log():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    return []

def save_log(log_data):
    with open(LOG_FILE, "w") as f:
        json.dump(log_data, f, indent=4)

if 'activity_log' not in st.session_state:
    st.session_state.activity_log = load_log()

def log_activity(tool, description):
    entry = {"tool": tool, "description": description, "timestamp": st.session_state.get('start_time', 'N/A')}
    st.session_state.activity_log.append(entry)
    save_log(st.session_state.activity_log)

def clear_activity_log():
    st.session_state.activity_log = []
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)

# --- Caching Models ---
@st.cache_resource(show_spinner=False)
def get_model(task, model_name):
    return pipeline(task, model=model_name)

# --- 2. Correct Text-to-Speech Functionality ---
def generate_audio(text, lang_code):
    if text:
        tts = gTTS(text, lang=lang_code)
        # Use a temporary file path
        audio_file = "temp_audio.mp3"
        tts.save(audio_file)
        st.audio(audio_file, format="audio/mp3", autoplay=True)
        # Clean up the file after playing
        os.remove(audio_file)
    else:
        st.warning("No text to speak.")

# --- 3. UI and Feature Logic ---
st.title("AI Intelligence Hub")
st.markdown("A professional suite for advanced Natural Language Processing.")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Summarizer", 
    "Sentiment Analysis", 
    "Text Generator", 
    "Q&A", 
    "Translator",
    "Named Entity Recognition"
])

# --- Summarizer Tab ---
with tab1:
    st.header("Text Summarizer")
    text_to_summarize = st.text_area("Paste text to summarize...", height=250, key="summarizer_input")
    
    if st.button("Summarize"):
        if text_to_summarize:
            with st.spinner("Summarizing..."):
                summarizer = get_model("summarization", "sshleifer/distilbart-cnn-12-6")
                summary = summarizer(text_to_summarize, max_length=150, min_length=30)
                st.session_state.summarized_text = summary[0]['summary_text']
                st.subheader("Summary")
                st.write(st.session_state.summarized_text)
                log_activity("Summarizer", "Text summarized.")
        else:
            st.warning("Please enter text to summarize.")

    if 'summarized_text' in st.session_state and st.session_state.summarized_text:
        if st.button("Speak Summary"):
            with st.spinner("Generating audio..."):
                generate_audio(st.session_state.summarized_text, 'en')

# --- Sentiment Analysis Tab ---
with tab2:
    st.header("Sentiment Analysis")
    text_to_analyze = st.text_area("Enter text to analyze...", height=250)
    if st.button("Analyze Sentiment"):
        if text_to_analyze:
            with st.spinner("Analyzing..."):
                sentiment_analyzer = get_model("sentiment-analysis", "distilbert-base-uncased-finetuned-sst-2-english")
                result = sentiment_analyzer(text_to_analyze)
                st.subheader("Analysis Result")
                label = result[0]['label']
                score = result[0]['score'] * 100
                st.info(f"Sentiment: **{label}** (Confidence: {score:.2f}%)")
                log_activity("Sentiment", "Sentiment analyzed.")
        else:
            st.warning("Please enter text to analyze.")

# --- Text Generator Tab ---
with tab3:
    st.header("Text Generator")
    prompt = st.text_area("Enter a prompt...", height=150)
    max_length = st.slider("Max Length", 50, 200, 100)
    if st.button("Generate Text"):
        if prompt:
            with st.spinner("Generating..."):
                text_generator = get_model("text-generation", "gpt2")
                generated_text = text_generator(prompt, max_length=max_length, do_sample=True)
                st.session_state.generated_text = generated_text[0]['generated_text']
                st.subheader("Generated Text")
                st.write(st.session_state.generated_text)
                log_activity("Generator", "Text generated.")
        else:
            st.warning("Please enter a prompt.")
    
    if 'generated_text' in st.session_state and st.session_state.generated_text:
        if st.button("Speak Generated Text"):
            with st.spinner("Generating audio..."):
                generate_audio(st.session_state.generated_text, 'en')


# --- Q&A Tab ---
with tab4:
    st.header("Question Answering")
    question = st.text_input("Enter your question:")
    context = st.text_area("Provide the context:", height=250)
    if st.button("Find Answer"):
        if question and context:
            with st.spinner("Searching for answer..."):
                qa_model = get_model("question-answering", "distilbert-base-cased-distilled-squad")
                answer = qa_model(question=question, context=context)
                st.subheader("Answer")
                st.success(f"Answer: **{answer['answer']}** (Confidence: {answer['score'] * 100:.2f}%)")
                st.subheader("Answer Location")
                # Highlight the answer in the context
                highlighted_context = context[:answer['start']] + f"**<span style='background-color:#0f9;padding:2px;border-radius:5px;'>{answer['answer']}</span>**" + context[answer['end']:]
                st.markdown(highlighted_context, unsafe_allow_html=True)
                log_activity("Q&A", "Answer found.")
        else:
            st.warning("Please enter both a question and a context.")

# --- Translator Tab ---
with tab5:
    st.header("Multilingual Translator")
    st.info("Using an advanced NLLB model for high-quality translation.")
    
    # Language mapping for the NLLB model and gTTS (example subset)
    lang_map_nllb = {
        "English": "eng_Latn",
        "Telugu": "tel_Telu",
        "Kannada": "kan_Knda",
        "Hindi": "hin_Deva",
        "French": "fra_Latn",
        "German": "deu_Latn",
        "Spanish": "spa_Latn"
    }

    # gTTS language codes (ISO 639-1) for speech
    lang_map_gtts = {
        "English": "en",
        "Telugu": "te",
        "Kannada": "kn",
        "Hindi": "hi",
        "French": "fr",
        "German": "de",
        "Spanish": "es"
    }

    source_lang_name = st.selectbox("Select Source Language", list(lang_map_nllb.keys()), key="source_lang_select")
    target_lang_name = st.selectbox("Select Target Language", list(lang_map_nllb.keys()), index=1, key="target_lang_select")
    
    if source_lang_name == target_lang_name:
        st.error("Source and target languages cannot be the same.")
    
    text_to_translate = st.text_area("Enter text to translate...", height=250)
    
    if st.button("Translate"):
        if text_to_translate and source_lang_name != target_lang_name:
            with st.spinner(f"Translating from {source_lang_name} to {target_lang_name}..."):
                translator = get_model("translation", "facebook/nllb-200-distilled-600M")
                translated_output = translator(text_to_translate, src_lang=lang_map_nllb[source_lang_name], tgt_lang=lang_map_nllb[target_lang_name])
                st.session_state.translated_text = translated_output[0]['translation_text']
                st.session_state.translated_lang_gtts = lang_map_gtts[target_lang_name]

                st.subheader("Translated Text")
                st.write(st.session_state.translated_text)
                log_activity("Translator", f"Translated text from {source_lang_name} to {target_lang_name}.")
        else:
            st.warning("Please enter text and select different languages.")
    
    if 'translated_text' in st.session_state and st.session_state.translated_text:
        if st.button("Speak Translation"):
            with st.spinner("Generating audio..."):
                generate_audio(st.session_state.translated_text, st.session_state.translated_lang_gtts)
                tts = gTTS(st.session_state.translated_text, lang=st.session_state.translated_lang_gtts)
                tts.save("translated_audio.mp3")
                st.audio("translated_audio.mp3", format="audio/mp3")

# --- Named Entity Recognition (NER) Tab ---
with tab6:
    st.header("Named Entity Recognition (NER)")
    ner_text = st.text_area("Enter text for NER...", height=250)
    if st.button("Find Entities"):
        if ner_text:
            with st.spinner("Finding entities..."):
                ner_model = get_model("ner", "dslim/bert-base-NER")
                entities = ner_model(ner_text)
                st.subheader("Identified Entities")
                st.json(entities)
                log_activity("NER", "Entities identified.")
        else:
            st.warning("Please enter text for NER.")

# --- Sidebar for Activity Log ---
st.sidebar.header("Recent Activity")
st.sidebar.button("Clear Log", on_click=clear_activity_log)
if st.session_state.activity_log:
    for entry in reversed(st.session_state.activity_log):
        st.sidebar.info(f"**{entry['tool']}**: {entry['description']}")
else:
    st.sidebar.write("No activity yet.")