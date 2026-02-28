from base_agent import Agent


class TeamOrchestrator:
    """
    Team orchetrator that manages a collection of agents and coordinates their activities.
    """
    
    def __init__(self, team_name="Default Team"):
        """
        Initialize the team orchestrator
        
        :param team_name: Name of the team being orchestrated
        """
        self.team_name = team_name
        self.agents = {}  # Dictionary of agents indexed by ID
        self.agent_names = set()  # Keep track of agent names to avoid duplicates
    
    def add_agent(self, agent):
        """
        Add an agent to the team
        
        :param agent: Agent instance to add to the team
        :return: True if agent was added successfully, False otherwise
        """
        if agent.name in self.agent_names:
            print(f"Error: An agent with name '{agent.name}' already exists in the team.")
            return False
        
        self.agents[agent.id] = agent
        self.agent_names.add(agent.name)
        print(f"Added agent {agent.name} ({agent.role}) to team {self.team_name}")
        return True
    
    def remove_agent_by_id(self, agent_id):
        """
        Remove an agent from the team by ID
        
        :param agent_id: ID of the agent to remove
        :return: True if agent was removed, False if agent wasn't found
        """
        if agent_id in self.agents:
            agent = self.agents[agent_id]
            del self.agents[agent_id]
            self.agent_names.discard(agent.name)
            print(f"Removed agent {agent.name} from team {self.team_name}")
            return True
        else:
            print(f"Agent with ID {agent_id} not found in team")
            return False
    
    def get_agent_by_name(self, name):
        """
        Get an agent by their name
        
        :param name: Name of the agent to retrieve
        :return: Agent instance or None if not found
        """
        for agent in self.agents.values():
            if agent.name == name:
                return agent
        return None
    
    def get_agents_by_role(self, role):
        """
        Get all agents with a specific role
        
        :param role: Role to filter agents by
        :return: List of agents with the specified role
        """
        return [agent for agent in self.agents.values() if agent.role.lower() == role.lower()]
    
    def list_agents(self):
        """
        List all agents in the team
        
        :return: List of agent representations
        """
        return [str(agent) for agent in self.agents.values()]
    
    def execute_task(self, task_description, assigned_agent_name=None):
        """
        Execute a task with the team
        
        :param task_description: Description of the task to execute
        :param assigned_agent_name: Name of a specific agent to assign the task (optional)
        :return: Result of the task execution
        """
        if assigned_agent_name:
            # Assign to a specific agent
            agent = self.get_agent_by_name(assigned_agent_name)
            if agent:
                return agent.execute_task(task_description, context=self)
            else:
                print(f"No agent found with name {assigned_agent_name}")
                return None
        else:
            # Find the most appropriate agent based on role
            # For simplicity, just get an agent that might be suited for the task
            for agent in self.agents.values():
                try:
                    return agent.execute_task(task_description, context=self)
                except NotImplementedError:
                    continue
            
            print("No suitable agent found to execute the task")
            return None
    
    def broadcast_message(self, message, sender=None):
        """
        Broadcast a message to all agents in the team
        
        :param message: Message to broadcast
        :param sender: Agent sending the message (for reference)
        """
        for agent in self.agents.values():
            if sender != agent:
                agent.receive_message(sender.name if sender else "System", message)
    
    def __len__(self):
        """Return the number of agents in the team"""
        return len(self.agents)
    
    def __str__(self):
        return f"TeamOrchestrator(team_name={self.team_name}, members={len(self.agents)})"