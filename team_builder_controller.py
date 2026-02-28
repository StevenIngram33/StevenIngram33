from base_agent import Agent
from team_orchestration import TeamOrchestrator
from orchestrator_agent import OrchestratorAgent


class TeamBuilderController:
    """
    Main controller that can create and manage teams of agents.
    This is the top-level interface for building teams of agents.
    """
    
    def __init__(self):
        self.teams = {}  # Dictionary of teams indexed by name
        self.next_team_id = 1
    
    def create_team(self, team_name=None, orchestrator_name="MainOrchestrator"):
        """
        Create a new team with an orchestrator agent.
        
        :param team_name: Optional name for the team (auto-generated if None)
        :param orchestrator_name: Optional name for the orchestrator agent
        :return: New team instance
        """
        if team_name is None:
            team_name = f"Team-{self.next_team_id}"
            self.next_team_id += 1
        
        # Create a new team orchestrator
        team = TeamOrchestrator(team_name)
        
        # Create the orchestrator agent
        orchestrator = OrchestratorAgent(orchestrator_name)
        
        # Add the orchestrator to the team
        team.add_agent(orchestrator)
        
        # Store the team
        self.teams[team_name] = team
        
        print(f"Created team '{team_name}' with orchestrator '{orchestrator_name}'")
        return team
    
    def add_agent_to_team(self, team_name, role, agent_name, description=""):
        """
        Add a new agent to an existing team.
        
        :param team_name: Name of the team to add to
        :param role: Role of the agent to create
        :param agent_name: Name for the new agent
        :param description: Description of the agent's purpose
        :return: True if successful, False otherwise
        """
        if team_name not in self.teams:
            print(f"Error: Team '{team_name}' does not exist.")
            return False
        
        team = self.teams[team_name]
        
        # Use the orchestrator to create the agent
        orchestrator = None
        for agent in team.agents.values():
            if hasattr(agent, '__class__') and 'Orchestrator' in agent.__class__.__name__:
                orchestrator = agent
                break
        
        if not orchestrator:
            print(f"Error: No orchestrator found in team '{team_name}' to create the new agent.")
            return False
        
        # Have the orchestrator create the agent
        new_agent = orchestrator.create_agent(role, agent_name, description)
        
        if not new_agent:
            print(f"Error: Could not create agent of type '{role}'.")
            return False
        
        # Add the newly created agent to the team
        success = team.add_agent(new_agent)
        if success:
            print(f"Successfully added {role} agent '{agent_name}' to team '{team_name}'")
        else:
            print(f"Failed to add agent '{agent_name}' to team '{team_name}' (may be duplicate name)")
        
        return success
    
    def execute_task_on_team(self, team_name, task_description, assign_agent=None):
        """
        Execute a task using a specific team.
        
        :param team_name: Name of the team to use
        :param task_description: Description of the task to execute
        :param assign_agent: Optional specific agent name to assign to (if None, team decides)
        :return: Result of the task execution
        """
        if team_name not in self.teams:
            print(f"Error: Team '{team_name}' does not exist.")
            return None
        
        team = self.teams[team_name]
        return team.execute_task(task_description, assign_agent)
    
    def list_teams(self):
        """
        List all teams managed by this controller.
        
        :return: List of team names
        """
        return list(self.teams.keys())
    
    def get_team(self, team_name):
        """
        Get a reference to a team by name.
        
        :param team_name: Name of the team to retrieve
        :return: TeamOrchestrator instance or None if not found
        """
        return self.teams.get(team_name)
    
    def inspect_team(self, team_name):
        """
        Print detailed information about a team.
        
        :param team_name: Name of the team to inspect
        """
        if team_name not in self.teams:
            print(f"Error: Team '{team_name}' does not exist.")
            return
        
        team = self.teams[team_name]
        print(f"\n--- Team: {team.team_name} ---")
        print(f"Members: {len(team.agents)}")
        for agent in team.list_agents():
            print(f"  - {agent}")
        print()


def main():
    """
    Demo function showing how to use the TeamBuilderController to build and use a team of agents.
    """
    print("Creating Team Builder Controller...")
    team_builder = TeamBuilderController()
    
    print("\n1. Creating a new team:")
    team = team_builder.create_team("ProductDevelopmentTeam", "ProjectOrchestrator")
    print(f"Team created: {team}")
    
    print("\n2. Adding agents to the team:")
    team_builder.add_agent_to_team("ProductDevelopmentTeam", "research", "MarketResearcher", "Researches market trends")
    team_builder.add_agent_to_team("ProductDevelopmentTeam", "writer", "DocWriter", "Writes documentation")
    team_builder.add_agent_to_team("ProductDevelopmentTeam", "coder", "DevCoder", "Implements solutions")
    team_builder.add_agent_to_team("ProductDevelopmentTeam", "analyst", "DataAnalyst", "Analyzes metrics")
    
    print("\n3. Inspecting the team:")
    team_builder.inspect_team("ProductDevelopmentTeam")
    
    print("\n4. Executing tasks with the team:")
    
    print("\n4a. Coordinating a complex research task:")
    result1 = team_builder.execute_task_on_team(
        "ProductDevelopmentTeam", 
        "Research the latest trends in AI development, analyze their impact on our industry, code a simple prototype, and write a report about it"
    )
    print(f"Result: {result1}")
    
    print("\n4b. Assigning task directly to researcher:")
    result2 = team_builder.execute_task_on_team(
        "ProductDevelopmentTeam",
        "Find statistics on global AI adoption rates",
        assign_agent="MarketResearcher"
    )
    print(f"Result: {result2}")
    
    print("\n5. Listing all teams:")
    all_teams = team_builder.list_teams()
    for t in all_teams:
        print(f"  - {t}")


if __name__ == "__main__":
    main()