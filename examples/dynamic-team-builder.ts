import { AgentTeam } from '../src/AgentTeam.js';
import { AgentBuilder } from '../src/AgentBuilder.js';
import { Agent } from '../src/Agent.js';

// Example: Dynamically building teams based on requirements

interface TeamRequirement {
  projectName: string;
  requiredCapabilities: string[];
  teamSize?: number;
  strategy?: 'parallel' | 'sequential' | 'hierarchical';
}

class DynamicTeamBuilder {
  private availableAgentFactories: Map<string, () => Agent> = new Map();

  constructor() {
    this.registerDefaultAgents();
  }

  private registerDefaultAgents() {
    // Register various agent types
    this.registerAgentFactory('researcher', () =>
      AgentBuilder.create()
        .setName(`Researcher-${Date.now()}`)
        .setRole('researcher')
        .addCapability({
          name: 'research',
          description: 'Research topics',
          handler: async (input) => ({ findings: `Research on ${input}` }),
        })
        .build()
    );

    this.registerAgentFactory('writer', () =>
      AgentBuilder.create()
        .setName(`Writer-${Date.now()}`)
        .setRole('writer')
        .addCapability({
          name: 'write',
          description: 'Write content',
          handler: async (input) => ({ content: `Article about ${input}` }),
        })
        .build()
    );

    this.registerAgentFactory('developer', () =>
      AgentBuilder.create()
        .setName(`Developer-${Date.now()}`)
        .setRole('developer')
        .addCapability({
          name: 'code',
          description: 'Write code',
          handler: async (input) => ({ code: `// Code for ${input}` }),
        })
        .addCapability({
          name: 'debug',
          description: 'Debug issues',
          handler: async (input) => ({ fixed: true, issue: input }),
        })
        .build()
    );

    this.registerAgentFactory('designer', () =>
      AgentBuilder.create()
        .setName(`Designer-${Date.now()}`)
        .setRole('designer')
        .addCapability({
          name: 'design',
          description: 'Create designs',
          handler: async (input) => ({ design: `Design for ${input}` }),
        })
        .build()
    );

    this.registerAgentFactory('tester', () =>
      AgentBuilder.create()
        .setName(`Tester-${Date.now()}`)
        .setRole('tester')
        .addCapability({
          name: 'test',
          description: 'Test functionality',
          handler: async (input) => ({ passed: true, tests: 10 }),
        })
        .build()
    );

    this.registerAgentFactory('coordinator', () =>
      AgentBuilder.create()
        .setName(`Coordinator-${Date.now()}`)
        .setRole('coordinator')
        .addCapability({
          name: 'coordinate',
          description: 'Coordinate team',
          handler: async (input) => ({ plan: `Plan for ${input}` }),
        })
        .build()
    );
  }

  registerAgentFactory(role: string, factory: () => Agent) {
    this.availableAgentFactories.set(role, factory);
  }

  buildTeam(requirements: TeamRequirement): AgentTeam {
    const team = new AgentTeam({
      name: requirements.projectName,
      description: `Team for ${requirements.projectName}`,
      strategy: requirements.strategy || 'parallel',
    });

    // Map capabilities to agent roles
    const capabilityToRole: Record<string, string> = {
      research: 'researcher',
      write: 'writer',
      code: 'developer',
      debug: 'developer',
      design: 'designer',
      test: 'tester',
      coordinate: 'coordinator',
    };

    const requiredRoles = new Set<string>();
    
    // Determine required roles based on capabilities
    requirements.requiredCapabilities.forEach(capability => {
      const role = capabilityToRole[capability];
      if (role) {
        requiredRoles.add(role);
      }
    });

    // Always add a coordinator for hierarchical teams
    if (requirements.strategy === 'hierarchical') {
      requiredRoles.add('coordinator');
    }

    // Create agents for each required role
    requiredRoles.forEach(role => {
      const factory = this.availableAgentFactories.get(role);
      if (factory) {
        const agent = factory();
        team.addAgent(agent);
      }
    });

    return team;
  }

  getAvailableRoles(): string[] {
    return Array.from(this.availableAgentFactories.keys());
  }
}

// Example usage

async function main() {
  console.log('🏗️  Dynamic Team Builder Example\n');
  console.log('='.repeat(60));

  const builder = new DynamicTeamBuilder();

  console.log('\n📋 Available Agent Roles:');
  builder.getAvailableRoles().forEach(role => {
    console.log(`   • ${role}`);
  });

  console.log('\n' + '='.repeat(60));
  console.log('\n🎯 Scenario 1: Building a Content Creation Team\n');

  const contentTeam = builder.buildTeam({
    projectName: 'Blog Content Creation',
    requiredCapabilities: ['research', 'write'],
    strategy: 'sequential',
  });

  console.log(`Team: ${contentTeam.name}`);
  console.log(`Strategy: sequential`);
  console.log('Members:');
  contentTeam.getAllAgents().forEach(agent => {
    const info = agent.getInfo();
    console.log(`   • ${info.name} (${info.role}) - ${info.capabilities.join(', ')}`);
  });

  const contentTasks = [
    { description: 'Research trending topics', capability: 'research' },
    { description: 'Write blog post', capability: 'write' },
  ];

  console.log('\nExecuting workflow...');
  const contentResults = await contentTeam.executeWorkflow(contentTasks);
  console.log(`Completed ${contentResults.filter(t => t.status === 'completed').length}/${contentResults.length} tasks\n`);

  console.log('='.repeat(60));
  console.log('\n🎯 Scenario 2: Building a Software Development Team\n');

  const devTeam = builder.buildTeam({
    projectName: 'Web App Development',
    requiredCapabilities: ['design', 'code', 'test', 'debug'],
    strategy: 'parallel',
  });

  console.log(`Team: ${devTeam.name}`);
  console.log(`Strategy: parallel`);
  console.log('Members:');
  devTeam.getAllAgents().forEach(agent => {
    const info = agent.getInfo();
    console.log(`   • ${info.name} (${info.role}) - ${info.capabilities.join(', ')}`);
  });

  const devTasks = [
    { description: 'Design UI mockups', capability: 'design' },
    { description: 'Implement features', capability: 'code' },
    { description: 'Run test suite', capability: 'test' },
  ];

  console.log('\nExecuting workflow...');
  const devResults = await devTeam.executeWorkflow(devTasks);
  console.log(`Completed ${devResults.filter(t => t.status === 'completed').length}/${devResults.length} tasks\n`);

  console.log('='.repeat(60));
  console.log('\n🎯 Scenario 3: Building a Hierarchical Project Team\n');

  const projectTeam = builder.buildTeam({
    projectName: 'Full Stack Project',
    requiredCapabilities: ['coordinate', 'research', 'code', 'test'],
    strategy: 'hierarchical',
  });

  console.log(`Team: ${projectTeam.name}`);
  console.log(`Strategy: hierarchical`);
  console.log('Members:');
  projectTeam.getAllAgents().forEach(agent => {
    const info = agent.getInfo();
    console.log(`   • ${info.name} (${info.role}) - ${info.capabilities.join(', ')}`);
  });

  const projectTasks = [
    { description: 'Coordinate project plan', capability: 'coordinate' },
    { description: 'Research requirements', capability: 'research' },
    { description: 'Develop solution', capability: 'code' },
    { description: 'Test implementation', capability: 'test' },
  ];

  console.log('\nExecuting workflow...');
  const projectResults = await projectTeam.executeWorkflow(projectTasks);
  console.log(`Completed ${projectResults.filter(t => t.status === 'completed').length}/${projectResults.length} tasks\n`);

  console.log('='.repeat(60));
  console.log('\n📊 Summary\n');

  const teams = [
    { name: 'Content Team', team: contentTeam },
    { name: 'Dev Team', team: devTeam },
    { name: 'Project Team', team: projectTeam },
  ];

  teams.forEach(({ name, team }) => {
    const summary = team.getTeamSummary();
    console.log(`${name}:`);
    console.log(`   Agents: ${summary.agentCount}`);
    console.log(`   Tasks: ${summary.taskCount} (${summary.completedTasks} completed)`);
    console.log('');
  });

  console.log('✨ Dynamic team building completed!\n');
}

main().catch(console.error);
