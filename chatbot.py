import streamlit as st
import ollama

# 1. Page Configuration
st.set_page_config(page_title="My 10/10 Local AI", page_icon="🤖")
st.title("🤖 My Fast Local Chatbot")

# 2. Initialize Memory (Chat History)
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Display the Chat History on screen
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Handle New User Input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to history and show it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 5. Generate Assistant Response with Streaming
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        
        try:
            # Call Ollama with streaming enabled
            stream = ollama.chat(
                model='llama3',
                messages=st.session_state.messages,
                stream=True,
            )
            
            # Update the UI word-by-word
            for chunk in stream:
                content = chunk['message']['content']
                full_response += content
                response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            
        except Exception as e:
            st.error(f"Error: {str(e)}")
            st.info("Make sure Ollama is running in your taskbar!")