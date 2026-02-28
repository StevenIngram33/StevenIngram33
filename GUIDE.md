# Multi-Agent System - Complete Guide

## Table of Contents

1. [Introduction](#introduction)
2. [Core Concepts](#core-concepts)
3. [Getting Started](#getting-started)
4. [Building Agents](#building-agents)
5. [Creating Teams](#creating-teams)
6. [Execution Strategies](#execution-strategies)
7. [Advanced Patterns](#advanced-patterns)
8. [Best Practices](#best-practices)
9. [Examples](#examples)

## Introduction

The Multi-Agent System is a flexible framework for building collaborative AI agents that can work together to solve complex problems. Each agent has specific capabilities and can communicate with other agents to coordinate work.

### Key Benefits

- **Modularity**: Each agent is independent and focused on specific tasks
- **Scalability**: Easily add new agents or capabilities as needs grow
- **Flexibility**: Support for different execution strategies (parallel, sequential, hierarchical)
- **Extensibility**: Simple API for creating custom agents and capabilities

## Core Concepts

### Agent

An **Agent** is an autonomous entity with:
- **Identity**: Unique ID and name
- **Role**: Defines the agent's purpose (e.g., "researcher", "writer")
- **Capabilities**: Specific tasks the agent can perform
- **Communication**: Ability to send/receive messages

### Capability

A **Capability** is a specific skill or function an agent can execute:
- Has a unique name
- Includes a description
- Implements a handler function that performs the work

### Team

An **AgentTeam** manages multiple agents:
- Coordinates agent communication
- Delegates tasks based on capabilities
- Executes workflows with different strategies
- Tracks task completion and results

### Message

**Messages** enable inter-agent communication:
- Request/response patterns
- Broadcast to all agents
- Notifications and updates

## Getting Started

### Installation

```bash
npm install
```

### Build the Project

```bash
npm run build
```

### Run the Demo

```bash
npm run dev
```

## Building Agents

### Using AgentBuilder

The `AgentBuilder` provides a fluent API for creating agents:

```typescript
import { AgentBuilder } from './AgentBuilder.js';

const agent = AgentBuilder.create()
  .setName('MyAgent')
  .setRole('worker')
  .addCapability({
    name: 'processData',
    description: 'Process incoming data',
    handler: async (input) => {
      // Your processing logic
      return { processed: true, data: input };
    },
  })
  .setMetadata({
    priority: 'high',
    version: '1.0',
  })
  .build();
```

### Creating Reusable Agent Factories

```typescript
export function createCustomAgent(name: string) {
  return AgentBuilder.create()
    .setName(name)
    .setRole('custom')
    .addCapabilities([
      {
        name: 'capability1',
        description: 'First capability',
        handler: async (input) => { /* ... */ },
      },
      {
        name: 'capability2',
        description: 'Second capability',
        handler: async (input) => { /* ... */ },
      },
    ])
    .build();
}
```

### Executing Agent Capabilities

```typescript
// Direct execution
const result = await agent.executeCapability('processData', {
  data: [1, 2, 3, 4, 5],
});

// Check if agent has capability
if (agent.hasCapability('processData')) {
  const result = await agent.executeCapability('processData', input);
}

// Get all capabilities
const capabilities = agent.getCapabilities();
console.log(capabilities.map(c => c.name));
```

## Creating Teams

### Basic Team Setup

```typescript
import { AgentTeam } from './AgentTeam.js';

const team = new AgentTeam({
  name: 'My Team',
  description: 'A team of specialized agents',
  strategy: 'parallel', // or 'sequential' or 'hierarchical'
});

// Add agents
team.addAgent(agent1);
team.addAgent(agent2);
team.addAgent(agent3);
```

### Finding Agents

```typescript
// Find by capability
const agent = team.findAgentWithCapability('research');
const agents = team.findAllAgentsWithCapability('write');

// Find by role
const coordinator = team.getAgentByRole('coordinator');

// Get specific agent
const agent = team.getAgent(agentId);

// Get all agents
const allAgents = team.getAllAgents();
```

### Task Delegation

```typescript
// Delegate a single task
const task = await team.delegateTask(
  'Research market trends',
  'research' // capability required
);

console.log(task.status); // 'completed', 'failed', etc.
console.log(task.result);

// Execute a workflow
const tasks = [
  { description: 'Task 1', capability: 'research' },
  { description: 'Task 2', capability: 'write' },
  { description: 'Task 3', capability: 'review' },
];

const results = await team.executeWorkflow(tasks);
```

## Execution Strategies

### Parallel Execution

All tasks execute simultaneously:

```typescript
const team = new AgentTeam({
  name: 'Parallel Team',
  strategy: 'parallel',
});

// All tasks run at the same time
const results = await team.executeWorkflow([
  { description: 'Task 1', capability: 'cap1' },
  { description: 'Task 2', capability: 'cap2' },
  { description: 'Task 3', capability: 'cap3' },
]);
```

**Best for**: Independent tasks that don't depend on each other

### Sequential Execution

Tasks execute one after another:

```typescript
const team = new AgentTeam({
  name: 'Sequential Team',
  strategy: 'sequential',
});

// Tasks run in order, one at a time
const results = await team.executeWorkflow([
  { description: 'Step 1', capability: 'cap1' },
  { description: 'Step 2', capability: 'cap2' },
  { description: 'Step 3', capability: 'cap3' },
]);
```

**Best for**: Tasks that depend on previous results, pipelines

### Hierarchical Execution

Coordinator manages worker agents:

```typescript
const team = new AgentTeam({
  name: 'Hierarchical Team',
  strategy: 'hierarchical',
});

// First task is coordinator's plan, then workers execute
const results = await team.executeWorkflow([
  { description: 'Plan project', capability: 'plan' },
  { description: 'Execute task 1', capability: 'work1' },
  { description: 'Execute task 2', capability: 'work2' },
]);
```

**Best for**: Complex projects with oversight and coordination needs

## Advanced Patterns

### Inter-Agent Communication

```typescript
// Agent-to-agent messaging
const message = await agent1.sendMessage(
  agent2.id,
  {
    capability: 'process',
    input: { data: 'some data' },
  },
  'request'
);

// Broadcasting to all agents
await team.broadcast(agent1.id, {
  announcement: 'Task completed!',
  results: { /* ... */ },
});

// Check message history
const messages = agent.getMessageHistory();
```

### Dynamic Team Building

```typescript
class TeamBuilder {
  buildTeamForProject(requirements: string[]): AgentTeam {
    const team = new AgentTeam({
      name: 'Dynamic Team',
      strategy: 'parallel',
    });

    if (requirements.includes('research')) {
      team.addAgent(createResearchAgent());
    }
    if (requirements.includes('writing')) {
      team.addAgent(createWriterAgent());
    }
    if (requirements.includes('data')) {
      team.addAgent(createDataAgent());
    }

    return team;
  }
}
```

### Custom Capability Handlers

```typescript
// Async operations
{
  name: 'fetchData',
  handler: async (input) => {
    const response = await fetch(input.url);
    return await response.json();
  },
}

// Error handling
{
  name: 'safeProcess',
  handler: async (input) => {
    try {
      return processData(input);
    } catch (error) {
      return { error: error.message, success: false };
    }
  },
}

// Stateful operations
{
  name: 'accumulate',
  handler: async (input) => {
    this.state = this.state || [];
    this.state.push(input);
    return { total: this.state.length, items: this.state };
  },
}
```

### Team Monitoring

```typescript
// Get team summary
const summary = team.getTeamSummary();
console.log(`Agents: ${summary.agentCount}`);
console.log(`Tasks: ${summary.taskCount}`);
console.log(`Success Rate: ${summary.completedTasks / summary.taskCount}`);

// Track individual tasks
const task = team.getTaskStatus(taskId);
console.log(`Status: ${task.status}`);
console.log(`Duration: ${task.completedAt - task.createdAt}ms`);

// View message log
const messages = team.getMessageLog();
messages.forEach(msg => {
  console.log(`${msg.from} -> ${msg.to}: ${msg.type}`);
});
```

## Best Practices

### 1. Single Responsibility

Each agent should have a clear, focused role:

```typescript
// Good: Focused agent
const researcher = createResearchAgent();

// Avoid: Agent that does everything
const superAgent = createAgentThatDoesEverything();
```

### 2. Capability Naming

Use clear, verb-based names:

```typescript
// Good
'analyze', 'process', 'validate', 'transform'

// Avoid
'doStuff', 'handler', 'main'
```

### 3. Error Handling

Always handle errors in capability handlers:

```typescript
{
  name: 'process',
  handler: async (input) => {
    try {
      return await processData(input);
    } catch (error) {
      throw new Error(`Processing failed: ${error.message}`);
    }
  },
}
```

### 4. Team Strategy Selection

Choose the right strategy for your use case:

- **Parallel**: Independent tasks, maximize speed
- **Sequential**: Dependent tasks, maintain order
- **Hierarchical**: Complex coordination, oversight needed

### 5. Agent Metadata

Use metadata for agent discovery and management:

```typescript
.setMetadata({
  specialization: 'data processing',
  priority: 'high',
  version: '2.0',
  tags: ['analytics', 'reporting'],
})
```

### 6. Capability Reusability

Create reusable capability definitions:

```typescript
const commonCapabilities = {
  validate: {
    name: 'validate',
    description: 'Validate input data',
    handler: async (input) => { /* ... */ },
  },
  log: {
    name: 'log',
    description: 'Log activity',
    handler: async (input) => { /* ... */ },
  },
};

// Reuse across agents
AgentBuilder.create()
  .addCapability(commonCapabilities.validate)
  .addCapability(commonCapabilities.log)
  .build();
```

## Examples

### Example 1: Content Creation Pipeline

```typescript
const team = new AgentTeam({
  name: 'Content Pipeline',
  strategy: 'sequential',
});

team.addAgent(createResearchAgent('Researcher'));
team.addAgent(createWriterAgent('Writer'));
team.addAgent(createEditorAgent('Editor'));

const results = await team.executeWorkflow([
  { description: 'Research topic', capability: 'research' },
  { description: 'Write draft', capability: 'write' },
  { description: 'Edit content', capability: 'edit' },
]);
```

### Example 2: Data Processing Team

```typescript
const team = new AgentTeam({
  name: 'Data Team',
  strategy: 'parallel',
});

team.addAgent(createDataAgent('Processor1'));
team.addAgent(createDataAgent('Processor2'));
team.addAgent(createDataAgent('Processor3'));

const results = await team.executeWorkflow([
  { description: 'Process batch 1', capability: 'process' },
  { description: 'Process batch 2', capability: 'process' },
  { description: 'Process batch 3', capability: 'process' },
]);
```

### Example 3: Project Management

```typescript
const team = new AgentTeam({
  name: 'Project Team',
  strategy: 'hierarchical',
});

team.addAgent(createCoordinatorAgent('PM'));
team.addAgent(createDeveloperAgent('Dev1'));
team.addAgent(createDeveloperAgent('Dev2'));
team.addAgent(createTesterAgent('QA'));

const results = await team.executeWorkflow([
  { description: 'Plan sprint', capability: 'plan' },
  { description: 'Develop feature A', capability: 'code' },
  { description: 'Develop feature B', capability: 'code' },
  { description: 'Test features', capability: 'test' },
]);
```

## Troubleshooting

### Agent Not Found

```typescript
const agent = team.findAgentWithCapability('missing');
if (!agent) {
  console.error('No agent with required capability');
  // Add appropriate agent or handle gracefully
}
```

### Task Failures

```typescript
const results = await team.executeWorkflow(tasks);
const failed = results.filter(t => t.status === 'failed');
if (failed.length > 0) {
  failed.forEach(task => {
    console.error(`Task failed: ${task.description}`);
    console.error(`Error: ${task.error}`);
  });
}
```

### Performance Issues

- Use parallel execution for independent tasks
- Limit team size for complex coordination
- Monitor task duration and optimize slow capabilities
- Consider breaking large workflows into smaller chunks

## Next Steps

1. Explore the examples in the `/examples` directory
2. Create your own custom agents
3. Experiment with different team strategies
4. Build complex multi-agent workflows
5. Contribute new agent types and capabilities

---

For more information, see the [README.md](README.md) and explore the source code in `/src`.
