# Component for displaying the generated social media post
import streamlit as st
from utils.file_utils import get_download_link, save_to_post_history

def display_post_with_feedback(post_content, topic, content_type="LinkedIn Post (3000 character limit)"):
    """
    Display the generated post with editing and feedback capabilities.
    
    Args:
        post_content (str): The content of the generated post
        topic (str): The topic of the post
        content_type (str): The type of content (LinkedIn Post or Blog Post)
        
    Returns:
        dict: Contains edited_content, feedback, and action (if any)
    """
    st.markdown("<div class='post-container'>", unsafe_allow_html=True)
    
    # Display appropriate header based on content type
    if "Blog Post" in content_type:
        st.markdown("### Generated Blog Post")
        char_count = len(post_content)
        st.caption(f"Content length: {char_count} characters")
    else:
        st.markdown("### Generated LinkedIn Post")
        char_count = len(post_content)
        if char_count <= 3000:
            st.caption(f"Character count: {char_count}/3000 ✅")
        else:
            st.caption(f"Character count: {char_count}/3000 ⚠️ (Exceeds limit)")
    
    # Create two columns for content and feedback
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("#### Content (Editable)")
        # Editable text area for content
        edited_content = st.text_area(
            "Edit the generated content:",
            value=post_content,
            height=300,
            key="content_editor"
        )
        
        # Show updated character count
        if "Blog Post" not in content_type:
            new_char_count = len(edited_content)
            if new_char_count <= 3000:
                st.caption(f"Updated character count: {new_char_count}/3000 ✅")
            else:
                st.caption(f"Updated character count: {new_char_count}/3000 ⚠️ (Exceeds limit)")
    
    with col2:
        st.markdown("#### Feedback to Agents")
        
        # Feedback text area
        feedback = st.text_area(
            "What would you like the agents to improve?",
            placeholder="Examples:\n- Content not accurate, need better research\n- Refine the wording to be more professional\n- Add more engaging hooks\n- Too technical, make it simpler",
            height=150,
            key="agent_feedback"
        )
        
        # Quick feedback buttons
        st.markdown("**Quick Actions:**")
        
        col2a, col2b = st.columns(2)
        with col2a:
            if st.button("🔍 Re-research", help="Send back to research agent"):
                return {
                    "edited_content": edited_content,
                    "feedback": "Content needs better research and more accurate information.",
                    "action": "research"
                }
            
            if st.button("✨ Refine Wording", help="Send to refine agent"):
                return {
                    "edited_content": edited_content,
                    "feedback": "Please refine the wording and improve the language.",
                    "action": "refine"
                }
        
        with col2b:
            if st.button("📝 Regenerate", help="Generate completely new content"):
                return {
                    "edited_content": edited_content,
                    "feedback": "Please generate completely new content with a different approach.",
                    "action": "regenerate"
                }
            
            if st.button("🔄 Review Again", help="Send to review agent"):
                return {
                    "edited_content": edited_content,
                    "feedback": "Please review this content again for quality and improvements.",
                    "action": "review"
                }
        
        # Custom feedback submission
        if st.button("📤 Send Custom Feedback", type="primary"):
            if feedback.strip():
                return {
                    "edited_content": edited_content,
                    "feedback": feedback,
                    "action": "custom"
                }
            else:
                st.warning("Please enter feedback before sending.")
    
    # Action buttons row
    st.markdown("---")
    col3, col4, col5 = st.columns([1, 1, 1])
    
    with col3:
        # Download button
        if "Blog Post" in content_type:
            filename = f"{topic.replace(' ', '_')[:30]}_blog.md"
            button_text = "📄 Download Blog Post"
        else:
            filename = f"{topic.replace(' ', '_')[:30]}_linkedin.md"
            button_text = "📄 Download as Markdown"
        
        st.markdown(get_download_link(edited_content, filename, button_text), unsafe_allow_html=True)
    
    with col4:
        if st.button("💾 Save Current Version"):
            save_to_post_history(topic, edited_content)  # Fixed parameter order
            st.success("Content saved to history!")
    
    with col5:
        if st.button("✅ Approve Final"):
            return {
                "edited_content": edited_content,
                "feedback": "Content approved as final version.",
                "action": "approve"
            }
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    return {
        "edited_content": edited_content,
        "feedback": None,
        "action": None
    }

# Keep the original function for backward compatibility
def display_post(post_content, topic, content_type="LinkedIn Post (3000 character limit)"):
    """Original display function for backward compatibility"""
    result = display_post_with_feedback(post_content, topic, content_type)
    return result["edited_content"] if result else post_content


def display_error(error_message):
    """
    Display an error message with helpful information.
    
    Args:
        error_message (str): The error message to display
        
    Returns:
        None
    """
    st.error(f"An error occurred: {error_message}")
    
    # Provide helpful troubleshooting information
    with st.expander("Troubleshooting"):
        st.markdown("""
        ### Common Issues and Solutions
        
        1. **API Key Errors**
           - Ensure all required API keys are correctly set in your `.env` file
           - Check that the API keys are valid and have not expired
           - Verify you have sufficient credits/quota for the API services
        
        2. **File Not Found Errors**
           - Make sure the project structure is intact
           - Check that the `final_post.md` file is being created in the expected location
        
        3. **Import Errors**
           - Verify all dependencies are installed
           - Check that the project structure matches the import paths
        
        4. **Connection Errors**
           - Verify your internet connection
           - Check if the API services are currently available
        """)


def display_progress(step, progress_value):
    """
    Display a progress indicator for the post generation process.
    
    Args:
        step (str): Description of the current step
        progress_value (float): Progress value between 0 and 1
        
    Returns:
        tuple: (progress_bar, status_text) Streamlit elements for updating
    """
    status_text = st.empty()
    progress_bar = st.progress(0)
    
    status_text.text(step)
    progress_bar.progress(progress_value)
    
    return progress_bar, status_text
