from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators

@CrewBase
class Agenticflow():
    """Agenticflow crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended
    
    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def post_research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['post_research_agent'], # type: ignore[index]
            verbose=True
        )

    @agent
    def post_generation_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['post_generation_agent'], # type: ignore[index]
            verbose=True
        )

    @agent
    def post_review_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['post_review_agent'], # type: ignore[index]
            verbose=True
        )

    @agent
    def post_refine_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['post_refine_agent'], # type: ignore[index]
            verbose=True
        )

    @agent
    def manager_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['manager_agent'], # type: ignore[index]
            verbose=True
        )

    # To learn more about structured task outputs,
    # task dependencies, and task callbacks, check out the documentation:
    # https://docs.crewai.com/concepts/tasks#overview-of-a-task
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
        )

    @task
    def post_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['post_generation_task'], # type: ignore[index]
        )

    @task
    def post_review_task(self) -> Task:
        return Task(
            config=self.tasks_config['post_review_task'], # type: ignore[index]
        )

    @task
    def post_refine_task(self) -> Task:
        return Task(
            config=self.tasks_config['post_refine_task'], # type: ignore[index]
            output_file='final_post.md'
        )

    @task
    def manager_coordination_task(self) -> Task:
        return Task(
            config=self.tasks_config['manager_coordination_task'], # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the initial sequential crew for content creation"""
        return Crew(
            agents=self.agents,
            tasks=[
                self.research_task(),
                self.post_generation_task(),
                self.post_review_task(),
                self.post_refine_task()
            ],
            process=Process.sequential,
            verbose=True,
            memory = True
        )
    
    def feedback_crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=[self.manager_coordination_task()],
            process=Process.hierarchical,
            manager_llm="gpt-4o",
            memory = True,
            max_iter=3,  # Prevent infinite loops
            verbose=True,
        )

    # Remove this entire method - no longer needed!
    # def create_single_agent_crew(self, agent_name: str, task: Task) -> Crew:
    #     """Create a crew with a single agent for feedback-driven tasks"""
    #     agent = getattr(self, agent_name)()
    #     return Crew(
    #         agents=[agent],
    #         tasks=[task],
    #         process=Process.sequential,  # Single agent, so sequential is fine
    #         verbose=True
    #     )
