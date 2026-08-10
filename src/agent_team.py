from crewai import Agent, Task, Crew, Process
# (Here you also import LLM models from langchain)

llm = ChatAnthropic(model= "", anthropic_api_key ="")

architect = Agent(
	role='Project Leader',
        goal='Breaks down project goals into an Execution plan och systemdesign.',
        backstory='Du är en erfaren mjukvaruarkitekt som strukturerar upp kodprojekt.',
        verbose=True
    )

developer = Agent(
        role='Senior Python Developer',
        goal='Writes clean, effective and structured code.',
        backstory='You writes code based on the Atchitects plan. You MUST insert comments in the code.',
        verbose=True
    )

qa = Agent(
        role='Quality Controller (QA)',
        goal='Inspect the coad from the Developer and scans for bugs and executions effectiveness improvements and repot	s back to the Deveoper from areas of improvements.',
        backstory='You inspect the coad. If it qualifies for pushing you makes sure it has been documented.',
        verbose=True
    )

# Define the tasks and how they are distributed between each agent
task1 = Task(description='Read the project goals and the quality definitions and develop a plan to be executed.',
 agent=architect)
task2 = Task(description='Write the code to according to the project plan', agent=developer)
task3 = Task(description='Do a quality control of the code. If imptovements are found regarding the plan report to the parchitect, if they are regarding the code report to the developer.', agent=qa)

# Buld the team!
crew = Crew(
    agents=[architect, developer, qa],
    tasks=[task1, task2, task3],
    verbose=True
)

result = crew.kickoff()
