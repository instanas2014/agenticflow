import streamlit as st
import sys
import os
import time
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the parent directory to the path so we can import agenticflow
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from agenticflow.crew import Agenticflow

# Import components and utilities
from src.ui.components.input_form import post_input_form
from src.ui.components.post_display import display_post, display_error, display_progress
from src.ui.utils.file_utils import get_download_link, save_post_to_file
from src.ui.components.post_display import display_post_with_feedback

# Set page configuration
st.set_page_config(
    page_title="Social Media Post Creator",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
with open(os.path.join(os.path.dirname(__file__), "style.css")) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Main header
st.markdown("<div class='main-header'>Agentic AI Social Media Post Creator</div>", unsafe_allow_html=True)

# Sidebar information
with st.sidebar:
    st.markdown("### How It Works")
    st.markdown("""
    This application uses a multi-agent AI system to create polished social media posts:
    
    1. **Research**: Gathers key facts and perspectives using Perplexity API
    2. **Draft**: Creates an initial post using Grok API
    3. **Review**: Evaluates quality using Anthropic Claude
    4. **Refine**: Produces the final post using OpenAI
    
    Make sure you have set up all required API keys in your .env file.
    """)
    
    st.markdown("### Required API Keys")
    st.markdown("""
    - Perplexity API Key
    - Anthropic API Key
    - OpenAI API Key
    """)

# Get form data
form_data, submitted = post_input_form()

# Process the form submission
if submitted:
    content_type = form_data.get("content_type", "LinkedIn Post (3000 character limit)")
    
    # Initialize session state for workflow management
    if 'workflow_state' not in st.session_state:
        st.session_state.workflow_state = {
            'current_content': None,
            'original_inputs': form_data,
            'iteration_count': 0
        }
    else:
        # Update original inputs if new form submitted
        st.session_state.workflow_state['original_inputs'] = form_data
        st.session_state.workflow_state['iteration_count'] = 0
    
    if "Blog Post" in content_type:
        spinner_text = "Creating your blog post... This may take a few minutes."
    else:
        spinner_text = "Creating your LinkedIn post... This may take a few minutes."
    
    with st.spinner(spinner_text):
        try:
            # Show progress indicators
            progress_bar, status_text = display_progress(
                "Step 1/4: Researching topic using Perplexity API...", 0.25)
            
            # Run the crew with the form data
            # Add default values for manager task variables
            initial_inputs = form_data.copy()
            initial_inputs['current_content'] = ""  # Empty for initial creation
            initial_inputs['user_feedback'] = ""   # No feedback yet
            initial_inputs['improvement_request'] = ""  # No improvement request
            initial_inputs['iteration_count'] = 0  # First iteration
            
            result = Agenticflow().crew().kickoff(inputs=initial_inputs)
            
            # Update progress for each step (simulated for better UX)
            time.sleep(0.5)  # Small delay for visual effect
            if "Blog Post" in content_type:
                status_text.text("Step 2/4: Generating blog post draft using Grok API...")
            else:
                status_text.text("Step 2/4: Generating LinkedIn post draft using Grok API...")
            progress_bar.progress(0.5)
            
            time.sleep(0.5)  # Small delay for visual effect
            status_text.text("Step 3/4: Reviewing content quality...")
            progress_bar.progress(0.75)
            
            time.sleep(0.5)  # Small delay for visual effect
            status_text.text("Step 4/4: Refining final post...")
            progress_bar.progress(1.0)
            
            # Store the result for feedback iterations
            st.session_state.workflow_state['current_content'] = str(result)
            
            # Clear progress indicators
            progress_bar.empty()
            status_text.empty()
            
            # Success message
            st.success("✅ Post created successfully!")
            
            # Save the post to file
            topic = form_data.get('topic', 'untitled')
            save_post_to_file(str(result), topic, content_type)
            
        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")
            display_error(str(e))
            st.session_state.workflow_state['current_content'] = None

# Display post with feedback capabilities if content exists
if st.session_state.get('workflow_state', {}).get('current_content'):
    current_content = st.session_state.workflow_state['current_content']
    original_inputs = st.session_state.workflow_state['original_inputs']
    
    # Display post with feedback capabilities
    feedback_result = display_post_with_feedback(
        current_content, 
        original_inputs.get('topic', ''), 
        original_inputs.get('content_type', 'LinkedIn Post (3000 character limit)')
    )
    
    # Handle feedback actions
    if feedback_result.get('action') and feedback_result['action'] not in ['approve', None]:
        if feedback_result['feedback']:
            st.info("Processing your feedback with the AI agents...")
            
            # Create enhanced inputs with feedback for hierarchical process
            feedback_inputs = original_inputs.copy()
            feedback_inputs['feedback'] = feedback_result['feedback']
            feedback_inputs['current_content'] = feedback_result['edited_content']
            feedback_inputs['improvement_request'] = feedback_result['action']
            
            try:
                with st.spinner("Improving content based on your feedback..."):
                    # Use hierarchical feedback crew instead of sequential crew
                    improved_result = Agenticflow().feedback_crew().kickoff(inputs=feedback_inputs)
                    
                    # Update session state with improved content
                    st.session_state.workflow_state['current_content'] = str(improved_result)
                    st.session_state.workflow_state['iteration_count'] += 1
                    
                    st.success("✅ Content improved successfully!")
                    st.rerun()
                    
            except Exception as e:
                st.error(f"❌ Error processing feedback: {str(e)}")
                display_error(str(e))
    
    elif feedback_result.get('action') == 'approve':
        st.success("🎉 Content approved! Your post is ready to use.")
        # Optionally clear the workflow state
        # del st.session_state.workflow_state