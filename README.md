# Social Media Post Creation Crew

Created this project to explore [crewAI](https://crewai.com). This project demonstrates an multi-agent AI system that creates polished social media posts through a **two-phase collaborative workflow** using different LLM providers and an intelligent feedback system.

## 🚀 Key Features

- **Two-Phase Workflow**: Sequential creation + Hierarchical feedback processing
- **Interactive Feedback System**: Real-time content improvement based on user input
- **Multi-LLM Architecture**: Leverages Perplexity, OpenAI, and Gemini APIs
- **Streamlit UI**: User-friendly interface with advanced customization options
- **Intelligent Manager Agent**: Routes feedback to appropriate specialists

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```

### Environment Setup

**Add your API keys into the `.env` file:**

```env
OPENAI_API_KEY=your_openai_key_here
PERPLEXITY_API_KEY=your_perplexity_key_here
GOOGLE_API_KEY=your_gemini_key_here
```

### Customizing

- Modify `src/agenticflow/config/agents.yaml` to define your agents
- Modify `src/agenticflow/config/tasks.yaml` to define your tasks
- Modify `src/agenticflow/crew.py` to add your own logic, tools and specific args
- Modify `src/agenticflow/main.py` to add custom inputs for your agents and tasks

## Running the Project

### Streamlit UI (Recommended)

The project includes a comprehensive Streamlit interface for creating and refining social media posts:

```bash
# Navigate to the UI directory
cd src/ui

# Run the Streamlit app
streamlit run app.py
```

**UI Features:**
- 📝 Topic input with content type selection (LinkedIn Post/Blog Post)
- ⚙️ Advanced options: platform, tone, length customization
- 🔄 **Real-time feedback system** with content editing
- 📊 **Interactive improvement workflow**
- 💾 Content history and version management
- 📄 Download as Markdown functionality

### Command Line Interface

To run the basic crew workflow from the command line:

```bash
$ crewai run
```

This creates a `final_post.md` file with the generated content.

## 🏗️ Architecture Overview

### Two-Phase Workflow System

#### **Phase 1: Initial Creation (Sequential)**
1. **Research** → **Generation** → **Review** → **Refine**
2. Uses `Agenticflow().crew().kickoff()` for predictable, ordered execution

#### **Phase 2: Feedback Processing (Hierarchical)**
1. **Manager Agent** analyzes user feedback
2. **Intelligent Routing** to appropriate specialists:
   - "not accurate" → Research Agent
   - "refine wording" → Refine Agent
   - "regenerate" → Generation Agent
   - "review again" → Review Agent
3. Uses `Agenticflow().feedback_crew().kickoff()` for smart coordination

## 🤖 Understanding Your Crew

The Social Media Post Creation Crew consists of **5 specialized AI agents**:

### Core Agents

1. **Post Research Agent** (Perplexity Sonar Pro)
   - Performs in-depth research with real-time web access
   - Gathers key facts, data, and current perspectives
   - Outputs well-structured research summaries

2. **Post Generation Agent** (OpenAI GPT-4o)
   - Creates compelling social media content
   - Adapts tone and style based on platform and requirements
   - Generates engaging, professional posts

3. **Post Review Agent** (Gemini 2.0 Flash)
   - Reviews content for quality, tone, and accuracy
   - Checks grammar, clarity, and alignment with research
   - Provides constructive feedback for improvements

4. **Post Refine Agent** (OpenAI GPT-4o)
   - Produces final, polished content
   - Incorporates feedback while maintaining message integrity
   - Ensures publication-ready quality

### Management Layer

5. **Manager Agent** (OpenAI GPT-4o)
   - **NEW**: Coordinates feedback-driven improvements
   - Analyzes user feedback and routes to appropriate agents
   - Manages complex, multi-agent improvement workflows
   - Ensures efficient task delegation and quality outcomes

## 📁 Project Structure
agenticflow/
├── src/
│   ├── agenticflow/          # Core crew logic
│   │   ├── config/           # Agent and task configurations
│   │   ├── crew.py          # Two-phase crew definitions
│   │   └── tools/           # Custom tools
│   └── ui/                  # Streamlit interface
│       ├── app.py          # Main UI application
│       ├── components/     # UI components
│       └── utils/          # Utility functions
├── knowledge/              # Knowledge base
├── saved_posts/           # Generated content history
└── .env                   # API keys configuration


## 🔄 Feedback System

The enhanced feedback system allows users to:

- **Edit content directly** in the UI
- **Provide specific feedback** ("improve accuracy", "refine tone", etc.)
- **Trigger targeted improvements** via the Manager Agent
- **Iterate multiple times** until satisfied
- **Save and track versions** of content

The Manager Agent intelligently routes feedback to the most appropriate specialist, ensuring efficient and effective improvements.

