# Social Media Post Creation Crew

Welcome to the Social Media Post Creation Crew project, powered by [crewAI](https://crewai.com). This project demonstrates a multi-agent AI system that creates polished social media posts through a collaborative workflow using different LLM providers. The system leverages the powerful and flexible framework provided by crewAI to enable agents to collaborate effectively on creating engaging social media content.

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
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/agenticflow/config/agents.yaml` to define your agents
- Modify `src/agenticflow/config/tasks.yaml` to define your tasks
- Modify `src/agenticflow/crew.py` to add your own logic, tools and specific args
- Modify `src/agenticflow/main.py` to add custom inputs for your agents and tasks

## Running the Project

### Command Line Interface

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the AgenticFlow Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example will create a `final_post.md` file containing a polished social media post about "The Impact of Artificial Intelligence on Modern Healthcare" in the root folder.

### Streamlit UI

The project also includes a user-friendly Streamlit interface for creating social media posts. To run the UI:

```bash
# Navigate to the UI directory
cd src/ui

# Run the Streamlit app
streamlit run app.py
```

The UI provides:
- A text input area for entering your post topic
- Advanced options for platform, tone, and length
- A display area for the generated post
- Buttons to post to LinkedIn (placeholder) and download as Markdown

For more details about the UI, see the [UI README](src/ui/README.md).

## Understanding Your Crew

The Social Media Post Creation Crew is composed of four specialized AI agents, each using a different LLM provider:

1. **Post Research Agent**: Uses the Perplexity API to perform in-depth research on the user-provided topic. This agent's output is a well-structured summary of key facts, data, and relevant perspectives.

2. **Post Generation Agent**: Uses the Grok API to draft a compelling social media post based on the research summary from the previous agent. The draft is engaging, concise, and suitable for a professional audience.

3. **Post Review Agent**: Uses the Anthropic Claude API to review the generated post for tone, clarity, grammar, and alignment with the initial research. It provides constructive feedback or a simple "approved" status.

4. **Post Refine and Iterate Agent**: Uses the OpenAI API to take the feedback from the Review Agent and the original draft to produce a final, refined version of the post. This agent makes the post highly polished and ready for publication.

These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve the objective of creating a high-quality social media post. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the Agenticflow Crew or crewAI.
- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
