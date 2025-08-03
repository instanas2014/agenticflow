# Social Media Post Creator UI

A Streamlit-based user interface for the Agenticflow social media post creation system.

## Features

- Clean, intuitive user interface
- Input area for post topics
- Display area for generated posts
- "Generate Post" button to initiate the workflow
- "Post to LinkedIn" button (placeholder functionality)
- "Download as Markdown" button for saving posts

## Installation

1. Make sure you have installed all the main project dependencies first
2. Install the UI-specific dependencies:

```bash
cd src/ui
pip install -r requirements.txt
```

## Running the UI

From the project root directory:

```bash
cd src/ui
streamlit run app.py
```

Or from anywhere, specifying the full path:

```bash
streamlit run /path/to/agenticflow/src/ui/app.py
```

## API Keys

Ensure you have set up all required API keys in your `.env` file at the project root:

- `PERPLEXITY_API_KEY` - For the Post Research Agent
- `GROK_API_KEY` - For the Post Generation Agent
- `ANTHROPIC_API_KEY` - For the Post Review Agent
- `OPENAI_API_KEY` - For the Post Refine Agent

## Folder Structure

```
src/ui/
├── app.py                  # Main Streamlit application
├── style.css               # Custom CSS styles
├── requirements.txt        # UI-specific dependencies
├── components/             # UI components
│   ├── input_form.py       # Topic input form
│   └── post_display.py     # Post display component
└── utils/                  # Utility functions
    ├── file_utils.py       # File operations
    └── linkedin.py         # LinkedIn integration
```