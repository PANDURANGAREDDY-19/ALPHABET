import streamlit as st
from safety_engine import SafetyEngine
from gemini_client import GeminiClient
import config
import datetime

# Page configuration
st.set_page_config(
    page_title="ALPHABET - Pharmacy Operations Bot",
    page_icon="🔤",
    layout="wide"
)

# Initialize components
@st.cache_resource
def init_components():
    safety_engine = SafetyEngine()
    gemini_client = GeminiClient()
    return safety_engine, gemini_client

safety_engine, gemini_client = init_components()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Custom CSS for chat interface
st.markdown("""
<style>
.chat-container {
    max-height: 500px;
    overflow-y: auto;
    padding: 1rem;
    border: 1px solid #e0e0e0;
    border-radius: 10px;
    background-color: #fafafa;
}
.user-message {
    background-color: #007bff;
    color: white;
    padding: 10px 15px;
    border-radius: 18px;
    margin: 5px 0;
    margin-left: 20%;
    text-align: right;
}
.bot-message {
    background-color: #f1f3f4;
    color: #333;
    padding: 10px 15px;
    border-radius: 18px;
    margin: 5px 0;
    margin-right: 20%;
}
.error-message {
    background-color: #ff4444;
    color: white;
    padding: 10px 15px;
    border-radius: 18px;
    margin: 5px 0;
    margin-right: 20%;
}
.timestamp {
    font-size: 0.8em;
    color: #666;
    text-align: center;
    margin: 5px 0;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🔤 ALPHABET")
st.markdown("**AI-Powered Pharmacy Operations Assistant**")

# Safety disclaimer
with st.expander("⚠️ Important Safety Notice"):
    st.warning("""
    This system provides general educational information about pharmacy operations only. 
    It does NOT provide medical advice, diagnoses, or treatment recommendations. 
    Always consult licensed healthcare professionals for medical guidance.
    """)

# Chat interface layout
col1, col2 = st.columns([3, 1])

with col1:
    # Chat messages container
    st.subheader("💬 Chat")
    
    # Display chat messages
    chat_container = st.container()
    with chat_container:
        if st.session_state.messages:
            for message in st.session_state.messages:
                if message["role"] == "user":
                    st.markdown(f'<div class="user-message">👤 {message["content"]}</div>', unsafe_allow_html=True)
                elif message["role"] == "assistant":
                    st.markdown(f'<div class="bot-message">🤖 {message["content"]}</div>', unsafe_allow_html=True)
                elif message["role"] == "error":
                    st.markdown(f'<div class="error-message">⚠️ {message["content"]}</div>', unsafe_allow_html=True)
                
                # Show timestamp
                if "timestamp" in message:
                    st.markdown(f'<div class="timestamp">{message["timestamp"]}</div>', unsafe_allow_html=True)
        else:
            st.info("👋 Welcome! Ask me about pharmacy operations, storage guidelines, or professional responsibilities.")
    
    # Chat input
    st.markdown("---")
    
    # Input form
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_input(
            "Type your question here...",
            placeholder="e.g., How should insulin be stored in a pharmacy?",
            key="user_input"
        )
        
        col_send, col_clear = st.columns([1, 1])
        with col_send:
            send_button = st.form_submit_button("Send 📤", use_container_width=True)
        with col_clear:
            clear_button = st.form_submit_button("Clear Chat 🗑️", use_container_width=True)
    
    # Handle clear chat
    if clear_button:
        st.session_state.messages = []
        st.rerun()
    
    # Handle send message
    if send_button and user_input.strip():
        # Add user message
        timestamp = datetime.datetime.now().strftime("%H:%M")
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "timestamp": timestamp
        })
        
        # Process the query
        with st.spinner("🤔 Thinking..."):
            # Safety check
            is_safe, safety_message = safety_engine.validate_query(user_input)
            
            if not is_safe:
                # Add error message
                st.session_state.messages.append({
                    "role": "error",
                    "content": safety_message,
                    "timestamp": timestamp
                })
            else:
                try:
                    # Get response from Gemini
                    response = gemini_client.get_response(user_input)
                    
                    # Add bot response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "timestamp": timestamp
                    })
                    
                except Exception as e:
                    # Add error message
                    st.session_state.messages.append({
                        "role": "error",
                        "content": f"I encountered an error: {str(e)}. Please try again.",
                        "timestamp": timestamp
                    })
        
        st.rerun()

with col2:
    # Sidebar with examples and info
    st.subheader("💡 Example Questions")
    
    example_questions = [
        "What information must be on a prescription label?",
        "How should medicines be stored?",
        "What are pharmacist legal responsibilities?",
        "How should controlled substances be secured?",
        "What steps are involved in prescription verification?",
        "How should expired medications be disposed of?"
    ]
    
    for i, question in enumerate(example_questions, 1):
        if st.button(f"Q{i}: {question[:30]}...", key=f"example_{i}", use_container_width=True):
            # Add the example question to chat
            timestamp = datetime.datetime.now().strftime("%H:%M")
            st.session_state.messages.append({
                "role": "user",
                "content": question,
                "timestamp": timestamp
            })
            
            # Process the example question
            with st.spinner("🤔 Thinking..."):
                try:
                    response = gemini_client.get_response(question)
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "timestamp": timestamp
                    })
                except Exception as e:
                    st.session_state.messages.append({
                        "role": "error",
                        "content": f"Error: {str(e)}",
                        "timestamp": timestamp
                    })
            
            st.rerun()
    
    st.markdown("---")
    
    # Chat statistics
    st.subheader("📊 Chat Stats")
    total_messages = len(st.session_state.messages)
    user_messages = len([m for m in st.session_state.messages if m["role"] == "user"])
    bot_messages = len([m for m in st.session_state.messages if m["role"] == "assistant"])
    
    st.metric("Total Messages", total_messages)
    st.metric("Questions Asked", user_messages)
    st.metric("Responses Given", bot_messages)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8em;'>
<p><strong>For personalized medical advice, consult your pharmacist or healthcare provider.</strong></p>
<p>This tool is for educational purposes only and should not replace professional medical consultation.</p>
</div>
""", unsafe_allow_html=True)