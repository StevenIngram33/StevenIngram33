import { randomUUID } from 'crypto';
import { Agent } from './Agent.js';
import { Message, Task, TeamConfig } from './types.js';

export class AgentTeam {
  public readonly name: string;
  public readonly description: string;
  private agents: Map<string, Agent> = new Map();
  private tasks: Map<string, Task> = new Map();
  private strategy: 'parallel' | 'sequential' | 'hierarchical';
  private messageLog: Message[] = [];

  constructor(config: TeamConfig) {
    this.name = config.name;
    this.description = config.description;
    this.strategy = config.strategy || 'parallel';
  }

  public addAgent(agent: Agent): void {
    this.agents.set(agent.id, agent);
    
    // Register message handlers for inter-agent communication
    this.agents.forEach((otherAgent) => {
      if (otherAgent.id !== agent.id) {
        agent.registerMessageHandler(otherAgent.id, (message) => {
          this.routeMessage(message);
        });
        otherAgent.registerMessageHandler(agent.id, (message) => {
          this.routeMessage(message);
        });
      }
    });
  }

  public removeAgent(agentId: string): boolean {
    return this.agents.delete(agentId);
  }

  public getAgent(agentId: string): Agent | undefined {
    return this.agents.get(agentId);
  }

  public getAgentByRole(role: string): Agent | undefined {
    return Array.from(this.agents.values()).find(agent => agent.role === role);
  }

  public getAllAgents(): Agent[] {
    return Array.from(this.agents.values());
  }

  public findAgentWithCapability(capabilityName: string): Agent | undefined {
    return Array.from(this.agents.values()).find(agent => 
      agent.hasCapability(capabilityName)
    );
  }

  public findAllAgentsWithCapability(capabilityName: string): Agent[] {
    return Array.from(this.agents.values()).filter(agent => 
      agent.hasCapability(capabilityName)
    );
  }

  private routeMessage(message: Message): void {
    this.messageLog.push(message);
    
    if (message.to === 'broadcast') {
      this.agents.forEach(agent => {
        if (agent.id !== message.from) {
          agent.receiveMessage(message);
        }
      });
    } else {
      const targetAgent = this.agents.get(message.to);
      if (targetAgent) {
        targetAgent.receiveMessage(message);
      }
    }
  }

  public async broadcast(fromAgentId: string, content: any): Promise<void> {
    const fromAgent = this.agents.get(fromAgentId);
    if (!fromAgent) {
      throw new Error(`Agent ${fromAgentId} not found in team`);
    }

    const message: Message = {
      id: randomUUID(),
      from: fromAgentId,
      to: 'broadcast',
      content,
      type: 'broadcast',
      timestamp: Date.now(),
    };

    this.routeMessage(message);
  }

  public async delegateTask(taskDescription: string, capabilityRequired?: string): Promise<Task> {
    const task: Task = {
      id: randomUUID(),
      description: taskDescription,
      status: 'pending',
      createdAt: Date.now(),
    };

    this.tasks.set(task.id, task);

    let agent: Agent | undefined;

    if (capabilityRequired) {
      agent = this.findAgentWithCapability(capabilityRequired);
    } else {
      // Assign to first available agent
      agent = Array.from(this.agents.values())[0];
    }

    if (!agent) {
      task.status = 'failed';
      task.error = capabilityRequired 
        ? `No agent found with capability: ${capabilityRequired}`
        : 'No agents available';
      return task;
    }

    task.assignedTo = agent.id;
    task.status = 'in_progress';

    try {
      let result;
      if (capabilityRequired) {
        result = await agent.executeCapability(capabilityRequired, { task: taskDescription });
      }

      task.status = 'completed';
      task.result = result;
      task.completedAt = Date.now();
    } catch (error) {
      task.status = 'failed';
      task.error = (error as Error).message;
    }

    return task;
  }

  public async executeWorkflow(tasks: Array<{ description: string; capability?: string }>): Promise<Task[]> {
    const results: Task[] = [];

    if (this.strategy === 'sequential') {
      for (const taskDef of tasks) {
        const task = await this.delegateTask(taskDef.description, taskDef.capability);
        results.push(task);
        
        if (task.status === 'failed') {
          break;
        }
      }
    } else if (this.strategy === 'parallel') {
      const taskPromises = tasks.map(taskDef => 
        this.delegateTask(taskDef.description, taskDef.capability)
      );
      const completedTasks = await Promise.all(taskPromises);
      results.push(...completedTasks);
    } else if (this.strategy === 'hierarchical') {
      // In hierarchical mode, first task coordinates others
      const [coordinatorTask, ...workerTasks] = tasks;
      const coordTask = await this.delegateTask(coordinatorTask.description, coordinatorTask.capability);
      results.push(coordTask);

      if (coordTask.status === 'completed') {
        const workerPromises = workerTasks.map(taskDef => 
          this.delegateTask(taskDef.description, taskDef.capability)
        );
        const completedWorkerTasks = await Promise.all(workerPromises);
        results.push(...completedWorkerTasks);
      }
    }

    return results;
  }

  public getTaskStatus(taskId: string): Task | undefined {
    return this.tasks.get(taskId);
  }

  public getAllTasks(): Task[] {
    return Array.from(this.tasks.values());
  }

  public getMessageLog(): Message[] {
    return [...this.messageLog];
  }

  public getTeamSummary(): {
    name: string;
    description: string;
    agentCount: number;
    agents: Array<{ id: string; name: string; role: string; capabilities: string[] }>;
    taskCount: number;
    completedTasks: number;
    failedTasks: number;
  } {
    const tasks = Array.from(this.tasks.values());
    
    return {
      name: this.name,
      description: this.description,
      agentCount: this.agents.size,
      agents: Array.from(this.agents.values()).map(agent => agent.getInfo()),
      taskCount: tasks.length,
      completedTasks: tasks.filter(t => t.status === 'completed').length,
      failedTasks: tasks.filter(t => t.status === 'failed').length,
    };
  }

  public clearTasks(): void {
    this.tasks.clear();
  }

  public clearMessageLog(): void {
    this.messageLog = [];
  }
}
