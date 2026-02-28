# 🤖 Multi-Agent System

A flexible and extensible multi-agent system that allows you to build teams of specialized agents that can collaborate, communicate, and execute complex workflows.

## ✨ Features

- **Agent Builder**: Fluent API for creating custom agents with specific capabilities
- **Team Management**: Organize agents into teams with different execution strategies
- **Inter-Agent Communication**: Built-in message passing and coordination
- **Task Delegation**: Automatically assign tasks to agents based on their capabilities
- **Multiple Execution Strategies**: Parallel, sequential, and hierarchical workflows
- **Extensible Architecture**: Easy to add new agent types and capabilities

## 🚀 Quick Start

### Installation

```bash
npm install
```

### Build

```bash
npm run build
```

### Run Demo

```bash
npm run dev
```

## 📖 Usage

### Creating a Simple Agent

```typescript
import { AgentBuilder } from './AgentBuilder.js';

const agent = AgentBuilder.create()
  .setName('MyAgent')
  .setRole('worker')
  .addCapability({
    name: 'greet',
    description: 'Greet someone',
    handler: async (input) => {
      return `Hello, ${input.name}!`;
    },
  })
  .build();

// Execute capability
const result = await agent.executeCapability('greet', { name: 'World' });
console.log(result); // "Hello, World!"
```

### Building a Team

```typescript
import { AgentTeam } from './AgentTeam.js';
import { createResearchAgent, createWriterAgent } from './agents/index.js';

// Create a team
const team = new AgentTeam({
  name: 'Content Team',
  description: 'Research and writing team',
  strategy: 'parallel', // or 'sequential' or 'hierarchical'
});

// Add agents
team.addAgent(createResearchAgent('Researcher'));
team.addAgent(createWriterAgent('Writer'));

// Execute workflow
const results = await team.executeWorkflow([
  { description: 'Research AI trends', capability: 'research' },
  { description: 'Write article', capability: 'write' },
]);

console.log(results);
```

### Creating Custom Agents

```typescript
import { AgentBuilder } from './AgentBuilder.js';

export function createCustomAgent(name: string) {
  return AgentBuilder.create()
    .setName(name)
    .setRole('custom-role')
    .addCapability({
      name: 'customTask',
      description: 'Perform a custom task',
      handler: async (input) => {
        // Your custom logic here
        return { success: true, data: input };
      },
    })
    .setMetadata({
      specialization: 'custom tasks',
      priority: 'high',
    })
    .build();
}
```

### Agent Communication

```typescript
// Agents can send messages to each other
const message = await agent1.sendMessage(
  agent2.id,
  {
    capability: 'process',
    input: { data: 'some data' },
  },
  'request'
);

// Broadcast to all agents in team
await team.broadcast(agent1.id, {
  announcement: 'Task completed!',
});
```

### Finding Agents by Capability

```typescript
// Find first agent with a specific capability
const agent = team.findAgentWithCapability('research');

// Find all agents with a specific capability
const agents = team.findAllAgentsWithCapability('write');

// Get agent by role
const coordinator = team.getAgentByRole('coordinator');
```

## 🏗️ Architecture

### Core Components

1. **Agent**: Individual agent with capabilities and communication abilities
2. **AgentTeam**: Manages multiple agents and coordinates their work
3. **AgentBuilder**: Fluent API for constructing agents
4. **Message**: Communication protocol between agents
5. **Task**: Work items that can be assigned and tracked

### Execution Strategies

- **Parallel**: Execute all tasks simultaneously
- **Sequential**: Execute tasks one after another
- **Hierarchical**: Coordinator agent manages worker agents

### Built-in Agent Types

1. **ResearchAgent**: Research and analysis capabilities
   - `research`: Conduct research on topics
   - `analyze`: Analyze data and information

2. **WriterAgent**: Content creation capabilities
   - `write`: Create written content
   - `edit`: Edit and improve content
   - `summarize`: Summarize long-form content

3. **CoordinatorAgent**: Team coordination capabilities
   - `coordinate`: Coordinate multi-agent tasks
   - `plan`: Create execution plans
   - `review`: Review and validate work

4. **DataAgent**: Data processing capabilities
   - `process`: Transform and process data
   - `validate`: Validate data quality
   - `aggregate`: Aggregate and summarize data

## 📊 API Reference

### Agent

```typescript
class Agent {
  executeCapability(name: string, input: any): Promise<any>
  sendMessage(to: string, content: any, type: MessageType): Promise<Message>
  receiveMessage(message: Message): void
  getCapabilities(): AgentCapability[]
  hasCapability(name: string): boolean
  getInfo(): AgentInfo
}
```

### AgentTeam

```typescript
class AgentTeam {
  addAgent(agent: Agent): void
  removeAgent(agentId: string): boolean
  getAgent(agentId: string): Agent | undefined
  findAgentWithCapability(capability: string): Agent | undefined
  delegateTask(description: string, capability?: string): Promise<Task>
  executeWorkflow(tasks: TaskDefinition[]): Promise<Task[]>
  broadcast(fromAgentId: string, content: any): Promise<void>
  getTeamSummary(): TeamSummary
}
```

### AgentBuilder

```typescript
class AgentBuilder {
  setName(name: string): this
  setRole(role: string): this
  addCapability(capability: AgentCapability): this
  setMetadata(metadata: Record<string, any>): this
  build(): Agent
}
```

## 🎯 Examples

Check out the `src/demo.ts` file for comprehensive examples including:

- Parallel task execution
- Sequential workflows
- Agent communication
- Capability-based task delegation
- Team coordination patterns

## 🛠️ Development

### Project Structure

```
src/
├── Agent.ts              # Core agent implementation
├── AgentTeam.ts          # Team management
├── AgentBuilder.ts       # Agent construction
├── types.ts              # TypeScript interfaces
├── agents/               # Pre-built agent types
│   ├── ResearchAgent.ts
│   ├── WriterAgent.ts
│   ├── CoordinatorAgent.ts
│   └── DataAgent.ts
├── demo.ts               # Demo script
└── index.ts              # Main exports
```

### Adding New Agent Types

1. Create a new file in `src/agents/`
2. Use `AgentBuilder` to define capabilities
3. Export the factory function
4. Add to `src/agents/index.ts`

### Running Tests

```bash
npm test
```

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Add new agent types
- Improve existing capabilities
- Add new execution strategies
- Enhance documentation
- Report bugs or suggest features

## 📝 License

MIT

## 🌟 Use Cases

- **Content Creation**: Research + Writing + Editing teams
- **Data Processing**: Collection + Validation + Analysis pipelines
- **Project Management**: Planning + Execution + Review workflows
- **Customer Service**: Routing + Resolution + Follow-up systems
- **DevOps**: Monitoring + Alerting + Remediation automation

---

Built with ❤️ using TypeScript and Node.js
