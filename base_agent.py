class Agent:
    """
    Base Agent class that provides core functionality for all agents.
    """
    
    def __init__(self, name, role, description=""):
        """
        Initialize the agent
        
        :param name: Name of the agent
        :param role: Role the agent plays in the team
        :param description: Detailed description of the agent's purpose
        """
        self.name = name
        self.role = role
        self.description = description
        self.id = id(self)  # Unique identifier for this agent instance
    
    def execute_task(self, task_description, context=None):
        """
        Main method for executing a task. Must be implemented by subclasses.
        
        :param task_description: Description of the task to execute
        :param context: Additional context or resources for the task
        :return: Result of the task execution
        """
        raise NotImplementedError(f"{self.name} ({self.role}) does not have execute_task method implemented")
    
    def communicate(self, message, recipient=None):
        """
        Send a message to another agent or the team.
        
        :param message: Message to communicate
        :param recipient: Target agent (None means broadcast to team)
        """
        # In a real implementation, this would handle inter-agent communication
        print(f"[{self.name}] -> {recipient or 'Team'}: {message}")
    
    def receive_message(self, sender, message):
        """
        Receive a message from another agent
        
        :param sender: Agent that sent the message
        :param message: Message content
        """
        # Process the received message
        print(f"[{self.name}] <-(from {sender}): {message}")
    
    def __str__(self):
        return f"Agent(name={self.name}, role={self.role})"
    
    def __repr__(self):
        return str(self)