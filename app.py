import streamlit as st
from models import GeminiModel, OpenAIModel

# Page configuration
st.set_page_config(page_title="Multi-Model Chat", layout="wide")

st.title("🤖 Multi-Model Chat Arena")

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Model Selection
    st.subheader("Select Models")
    use_gemini = st.checkbox("Google Gemini Pro", value=True)
    use_openai = st.checkbox("OpenAI GPT-3.5", value=True)
    
    st.divider()
    
    # API Keys
    st.subheader("API Keys")
    gemini_key = st.text_input("Google API Key", type="password", help="Required for Gemini")
    openai_key = st.text_input("OpenAI API Key", type="password", help="Required for OpenAI")

# Initialize Models
models = []
if use_gemini:
    models.append(GeminiModel())
if use_openai:
    models.append(OpenAIModel())

# Chat History Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
if prompt := st.chat_input("Ask something..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    if not models:
        st.error("Please select at least one model from the sidebar.")
    else:
        # Prepare columns for parallel responses
        cols = st.columns(len(models))
        
        # We'll store responses to add to history later
        # Note: In a real chat with history, we might want to store separate histories per model.
        # For this simple "arena" style, we'll just show the last query responses.
        
        response_promises = []

        for idx, model in enumerate(models):
            with cols[idx]:
                st.subheader(model.name)
                with st.spinner(f"{model.name} thinking..."):
                    # Determine which key to use
                    api_key = None
                    if isinstance(model, GeminiModel):
                        api_key = gemini_key
                    elif isinstance(model, OpenAIModel):
                        api_key = openai_key
                    
                    response_text = model.generate_response(prompt, api_key)
                    st.write(response_text)
                    
                    # Optionally append to history or just leave it visible
                    # For a multi-model comparison, adding all to the main linear history might be messy.
                    # We will just leave them in the UI for this turn.
