from base_agent import Agent
from team_orchestration import TeamOrchestrator


class OrchestratorAgent(Agent):
    """
    Specialized agent that can create and manage other agents in a team.
    """
    
    def __init__(self, name="Orchestrator", description="Manages and coordinates team of agents"):
        super().__init__(name, "Orchestrator", description)
        self.known_agent_types = {}  # Known agent classes that can be instantiated
        self.register_agent_type("research", "ResearchAgent")  # Placeholder for now
        self.register_agent_type("writer", "WriterAgent")
        self.register_agent_type("coder", "CoderAgent")
        self.register_agent_type("analyst", "AnalystAgent")
        
    def register_agent_type(self, role, class_name):
        """
        Register a new agent type that the orchestrator can create
        
        :param role: Role of the agent (e.g. 'research', 'writer')
        :param class_name: Class name of the agent
        """
        self.known_agent_types[role] = class_name
        print(f"Registered agent type: {role} -> {class_name}")
    
    def execute_task(self, task_description, context=None):
        """
        Execute a task by coordinating with other agents.
        
        :param task_description: Description of the task to execute
        :param context: Additional context (typically a TeamOrchestrator instance)
        :return: Result of the task execution
        """
        print(f"Orchestrator {self.name} is coordinating the task: {task_description}")
        
        # In a real scenario, the orchestrator would break down the task
        # and distribute it among the team members
        if context and isinstance(context, TeamOrchestrator):
            return self.coordinated_execution(task_description, context)
        else:
            return f"Orchestrator can only execute tasks with a team. Current team context: {type(context).__name__}"
    
    def coordinated_execution(self, task_description, team_context):
        """
        Execute a complex task that may require coordination between multiple agents.
        
        :param task_description: Description of the task to execute
        :param team_context: TeamOrchestrator instance managing the team
        :return: Result of the coordinated task execution
        """
        # Analyze the task and determine which agents are needed
        agent_requirements = self.analyze_task_requirements(task_description)
        
        # Ensure required agents are available in the team
        for agent_info in agent_requirements:
            if not self._agent_exists_with_role(team_context, agent_info['role']):
                print(f"Required {agent_info['role']} agent not found, creating: {agent_info['name']}")
                new_agent = self.create_agent(agent_info['role'], agent_info['name'], agent_info.get('description', ''))
                team_context.add_agent(new_agent)
        
        # Coordinate the agents to perform the task
        result = f"All agents in team worked on: '{task_description}'"
        print(f"Coordinated execution completed. Result: {result}")
        return result
    
    def analyze_task_requirements(self, task_description):
        """
        Analyze a task to determine which agents are needed to complete it.
        
        :param task_description: Description of the task to analyze
        :return: List of dictionaries containing required agent information
        """
        # Simple keyword-based analysis to determine required agent roles
        # A real implementation would have more sophisticated NLP analysis
        lower_desc = task_description.lower()
        requirements = []
        
        if any(keyword in lower_desc for keyword in ['research', 'analyze', 'study', 'data', 'info']):
            requirements.append({
                'role': 'research',
                'name': 'ResearchAgent',
                'description': 'Research information for the task'
            })
        
        if any(keyword in lower_desc for keyword in ['write', 'document', 'report', 'article', 'essay']):
            requirements.append({
                'role': 'writer', 
                'name': 'WriterAgent',
                'description': 'Write documents for the task'
            })
            
        if any(keyword in lower_desc for keyword in ['code', 'program', 'implement', 'develop', 'create']):
            requirements.append({
                'role': 'coder',
                'name': 'CoderAgent', 
                'description': 'Code development for the task'
            })
            
        if any(keyword in lower_desc for keyword in ['analyze', 'evaluate', 'review', 'assess']):
            requirements.append({
                'role': 'analyst',
                'name': 'AnalystAgent',
                'description': 'Analyze aspects of the task'
            })
        
        # Default to just having an orchestrator if no specific role is identified
        if not requirements:
            requirements.append({
                'role': 'orchestrator',
                'name': 'PrimaryOrchestrator',
                'description': 'Coordinate the team for the general task'
            })
        
        return requirements
    
    def _agent_exists_with_role(self, team_context, role):
        """
        Check if an agent with a specific role exists in the team.
        
        :param team_context: TeamOrchestrator instance managing the team
        :param role: Role to check for
        :return: True if exists, False otherwise
        """
        agents_with_role = team_context.get_agents_by_role(role)
        return len(agents_with_role) > 0
    
    def create_agent(self, role, name, description=""):
        """
        Create a new agent of the specified role.
        
        :param role: Role of the agent to create
        :param name: Name of the agent
        :param description: Description of the agent
        :return: Newly created agent instance or None if role is not known
        """
        if role.lower() not in self.known_agent_types:
            print(f"Unknown agent role: {role}")
            return None
        
        # Import all required agent types
        from specialized_agents import ResearchAgent, WriterAgent, CoderAgent, AnalystAgent, PlaceholderAgent
        
        # Create agent based on role (in a real implementation, this would instantiate actual classes)
        if role.lower() == "research":
            agent = ResearchAgent(name, description)
        elif role.lower() == "writer":
            agent = WriterAgent(name, description)
        elif role.lower() == "coder":
            agent = CoderAgent(name, description)
        elif role.lower() == "analyst":
            agent = AnalystAgent(name, description)
        elif role.lower() == "orchestrator":
            # Don't want infinite recursion, so just create a simple placeholder
            agent = PlaceholderAgent(name, role, description)
        else:
            agent = PlaceholderAgent(name, role, description)
        
        print(f"Created agent: {agent.name} with role: {agent.role}")
        return agent