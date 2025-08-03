# File handling utilities for the Social Media Post Creator app
import os
import base64
import json
from datetime import datetime

def save_post_to_file(content, filename=None, directory="saved_posts"):
    """
    Save a generated post to a file in the specified directory.
    
    Args:
        content (str): The post content to save
        filename (str, optional): Custom filename. If None, generates a timestamp-based name
        directory (str): Directory to save the file in
        
    Returns:
        str: Path to the saved file
    """
    # Create directory if it doesn't exist
    os.makedirs(directory, exist_ok=True)
    
    # Generate filename if not provided
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"post_{timestamp}.md"
    
    # Ensure filename has .md extension
    if not filename.endswith(".md"):
        filename += ".md"
    
    # Full path to save the file
    filepath = os.path.join(directory, filename)
    
    # Write content to file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    
    return filepath


def get_download_link(content, filename="social_media_post.md", button_text="Download as Markdown", button_class="download-button"):
    """
    Generate an HTML download link for the content.
    
    Args:
        content (str): The content to be downloaded
        filename (str): Name of the file to be downloaded
        button_text (str): Text to display on the button
        button_class (str): CSS class for styling the button
        
    Returns:
        str: HTML string containing the download link
    """
    # Encode the content as base64
    b64 = base64.b64encode(content.encode()).decode()
    
    # Create the HTML link
    href = f'<a href="data:file/markdown;base64,{b64}" download="{filename}" class="{button_class}">{button_text}</a>'
    
    return href


def load_post_history(history_file="post_history.json"):
    """
    Load the history of previously generated posts.
    
    Args:
        history_file (str): Path to the history JSON file
        
    Returns:
        list: List of post history entries
    """
    if not os.path.exists(history_file):
        return []
    
    try:
        with open(history_file, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_to_post_history(topic, content, history_file="post_history.json"):
    """
    Save a generated post to the history file.
    
    Args:
        topic (str): The topic of the post
        content (str): The content of the post
        history_file (str): Path to the history JSON file
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Load existing history
    history = load_post_history(history_file)
    
    # Create new entry
    entry = {
        "id": len(history) + 1,
        "topic": topic,
        "content": content,
        "timestamp": datetime.now().isoformat(),
    }
    
    # Add to history
    history.append(entry)
    
    # Save updated history
    try:
        with open(history_file, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=2)
        return True
    except Exception:
        return False