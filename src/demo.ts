import { AgentTeam } from './AgentTeam.js';
import {
  createResearchAgent,
  createWriterAgent,
  createCoordinatorAgent,
  createDataAgent,
} from './agents/index.js';

async function main() {
  console.log('🤖 Multi-Agent System Demo\n');
  console.log('='.repeat(60));

  // Create a team
  const team = new AgentTeam({
    name: 'Content Creation Team',
    description: 'A team specialized in research, writing, and coordination',
    strategy: 'parallel',
  });

  console.log(`\n📋 Team: ${team.name}`);
  console.log(`   ${team.description}\n`);

  // Build the team with specialized agents
  console.log('👥 Building the team...\n');

  const coordinator = createCoordinatorAgent('Alice');
  const researcher = createResearchAgent('Bob');
  const writer = createWriterAgent('Carol');
  const dataAgent = createDataAgent('Dave');

  team.addAgent(coordinator);
  team.addAgent(researcher);
  team.addAgent(writer);
  team.addAgent(dataAgent);

  console.log('✅ Team assembled!\n');
  
  const summary = team.getTeamSummary();
  summary.agents.forEach(agent => {
    console.log(`   • ${agent.name} (${agent.role})`);
    console.log(`     Capabilities: ${agent.capabilities.join(', ')}`);
  });

  console.log('\n' + '='.repeat(60));
  console.log('\n🎯 Demo 1: Parallel Task Execution\n');

  const parallelTasks = [
    { description: 'Research AI trends', capability: 'research' },
    { description: 'Write article about technology', capability: 'write' },
    { description: 'Process user data', capability: 'process' },
  ];

  console.log('Executing tasks in parallel...\n');
  const parallelResults = await team.executeWorkflow(parallelTasks);

  parallelResults.forEach((task, index) => {
    console.log(`Task ${index + 1}: ${task.description}`);
    console.log(`   Status: ${task.status}`);
    console.log(`   Assigned to: ${task.assignedTo}`);
    if (task.result) {
      console.log(`   Result: ${JSON.stringify(task.result, null, 2).substring(0, 200)}...`);
    }
    console.log('');
  });

  console.log('='.repeat(60));
  console.log('\n🎯 Demo 2: Sequential Task Execution\n');

  team.clearTasks();
  const sequentialTeam = new AgentTeam({
    name: 'Sequential Team',
    description: 'Executes tasks one after another',
    strategy: 'sequential',
  });

  sequentialTeam.addAgent(coordinator);
  sequentialTeam.addAgent(researcher);
  sequentialTeam.addAgent(writer);

  const sequentialTasks = [
    { description: 'Plan content strategy', capability: 'plan' },
    { description: 'Research market trends', capability: 'research' },
    { description: 'Write marketing copy', capability: 'write' },
  ];

  console.log('Executing tasks sequentially...\n');
  const sequentialResults = await sequentialTeam.executeWorkflow(sequentialTasks);

  sequentialResults.forEach((task, index) => {
    console.log(`Step ${index + 1}: ${task.description}`);
    console.log(`   Status: ${task.status}`);
    console.log(`   Duration: ${task.completedAt ? task.completedAt - task.createdAt : 'N/A'}ms`);
    console.log('');
  });

  console.log('='.repeat(60));
  console.log('\n🎯 Demo 3: Finding Agents by Capability\n');

  const researchCapableAgents = team.findAllAgentsWithCapability('research');
  console.log(`Agents with 'research' capability: ${researchCapableAgents.length}`);
  researchCapableAgents.forEach(agent => {
    console.log(`   • ${agent.name} (${agent.role})`);
  });

  const writeCapableAgent = team.findAgentWithCapability('write');
  console.log(`\nFirst agent with 'write' capability: ${writeCapableAgent?.name}\n`);

  console.log('='.repeat(60));
  console.log('\n🎯 Demo 4: Direct Agent Capability Execution\n');

  console.log('Executing research capability directly...\n');
  const researchResult = await researcher.executeCapability('research', {
    topic: 'Quantum Computing',
  });

  console.log('Research Result:');
  console.log(JSON.stringify(researchResult, null, 2));

  console.log('\n' + '='.repeat(60));
  console.log('\n🎯 Demo 5: Agent Communication\n');

  console.log('Setting up inter-agent communication...\n');

  // Coordinator sends a message to researcher
  const message = await coordinator.sendMessage(
    researcher.id,
    {
      capability: 'analyze',
      input: { data: { users: 100, revenue: 50000 } },
    },
    'request'
  );

  console.log(`Message sent from ${coordinator.name} to ${researcher.name}`);
  console.log(`Message ID: ${message.id}`);
  console.log(`Content: ${JSON.stringify(message.content, null, 2)}\n`);

  // Wait a bit for processing
  await new Promise(resolve => setTimeout(resolve, 200));

  const researcherMessages = researcher.getMessageHistory();
  console.log(`${researcher.name} received ${researcherMessages.length} message(s)`);

  console.log('\n' + '='.repeat(60));
  console.log('\n📊 Final Team Summary\n');

  const finalSummary = team.getTeamSummary();
  console.log(`Team: ${finalSummary.name}`);
  console.log(`Total Agents: ${finalSummary.agentCount}`);
  console.log(`Total Tasks: ${finalSummary.taskCount}`);
  console.log(`Completed Tasks: ${finalSummary.completedTasks}`);
  console.log(`Failed Tasks: ${finalSummary.failedTasks}`);
  console.log(`Success Rate: ${((finalSummary.completedTasks / finalSummary.taskCount) * 100).toFixed(1)}%`);

  console.log('\n' + '='.repeat(60));
  console.log('\n✨ Demo completed successfully!\n');
}

main().catch(console.error);
