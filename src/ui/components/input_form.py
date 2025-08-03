# Component for the post topic input form
import streamlit as st
from datetime import datetime

def post_input_form():
    """
    Display the input form for entering a post topic and additional options.
    
    Returns:
        tuple: (topic, submitted) The entered topic and whether the form was submitted
    """
    st.markdown("<div class='sub-header'>Create engaging social media content with AI</div>", unsafe_allow_html=True)
    
    # Create a form for input
    with st.form(key="post_input_form"):
        # Topic input
        topic = st.text_area(
            "Enter your post topic:",
            "The Impact of Artificial Intelligence on Modern Healthcare",
            height=100,
            help="Provide a clear topic for your social media post"
        )
        
        # Advanced options in an expander
        with st.expander("Advanced Options"):
            # Content type selection
            content_type = st.radio(
                "Content Type",
                ["LinkedIn Post (3000 character limit)", "Blog Post (No length limit)"],
                index=0,
                help="Select the type of content you want to create"
            )
            
            
            # Tone selection
            tone = st.select_slider(
                "Content Tone",
                options=["Formal", "Professional", "Neutral", "Conversational", "Casual"],
                value="Professional",
                help="Select the tone for your post"
            )
            
            # Length selection (only shown for LinkedIn post)
            length = 10000
            if content_type == "LinkedIn Post (3000 character limit)":
                length = st.slider(
                    "Approximate Length",
                    min_value=50,
                    max_value=3000,
                    value=2500,
                    step=50,
                    help="Target character count for your post"
                )
        
        # Submit button
        submitted = st.form_submit_button(
            "Generate Content", 
            type="primary",
            use_container_width=True
        )
    
    # Return the form data and submission status
    return {
        "topic": topic,
        "content_type": content_type,
        "platform": "LinkedIn",  # Remove the conditional check
        "tone": tone,
        "length": length,  # Remove the conditional check
        "current_year": str(datetime.now().year)
    }, submitted