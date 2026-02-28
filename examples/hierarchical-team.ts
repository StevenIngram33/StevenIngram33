import { AgentTeam } from '../src/AgentTeam.js';
import {
  createCoordinatorAgent,
  createResearchAgent,
  createWriterAgent,
  createDataAgent,
} from '../src/agents/index.js';

// Example: Hierarchical team structure with a coordinator managing workers

async function main() {
  console.log('🏢 Hierarchical Team Example\n');
  console.log('='.repeat(60));

  const team = new AgentTeam({
    name: 'Marketing Campaign Team',
    description: 'Hierarchical team with coordinator and specialized workers',
    strategy: 'hierarchical',
  });

  // Create team members
  const coordinator = createCoordinatorAgent('ProjectManager');
  const researcher = createResearchAgent('MarketResearcher');
  const writer = createWriterAgent('ContentWriter');
  const dataAnalyst = createDataAgent('DataAnalyst');

  // Add to team
  team.addAgent(coordinator);
  team.addAgent(researcher);
  team.addAgent(writer);
  team.addAgent(dataAnalyst);

  console.log('\n👥 Team Structure:\n');
  console.log('   Coordinator: ProjectManager');
  console.log('   └── Workers:');
  console.log('       ├── MarketResearcher (research, analyze)');
  console.log('       ├── ContentWriter (write, edit, summarize)');
  console.log('       └── DataAnalyst (process, validate, aggregate)');

  console.log('\n' + '='.repeat(60));
  console.log('\n🎯 Campaign Workflow\n');

  // In hierarchical mode, first task is the coordinator's plan
  const campaignTasks = [
    {
      description: 'Plan marketing campaign strategy',
      capability: 'plan',
    },
    {
      description: 'Research target audience',
      capability: 'research',
    },
    {
      description: 'Analyze customer data',
      capability: 'aggregate',
    },
    {
      description: 'Write campaign content',
      capability: 'write',
    },
  ];

  console.log('Executing hierarchical workflow...\n');
  const results = await team.executeWorkflow(campaignTasks);

  console.log('📊 Results:\n');
  results.forEach((task, index) => {
    console.log(`${index + 1}. ${task.description}`);
    console.log(`   Assigned to: ${task.assignedTo}`);
    console.log(`   Status: ${task.status}`);
    console.log(`   Duration: ${task.completedAt ? task.completedAt - task.createdAt : 'N/A'}ms`);
    
    if (task.result) {
      const resultPreview = JSON.stringify(task.result, null, 2);
      console.log(`   Result Preview: ${resultPreview.substring(0, 150)}...`);
    }
    console.log('');
  });

  console.log('='.repeat(60));
  console.log('\n🔍 Coordinator Review\n');

  // Coordinator reviews the work
  const reviewResult = await coordinator.executeCapability('review', {
    work: results.map(r => r.result),
  });

  console.log('Review Result:');
  console.log(JSON.stringify(reviewResult, null, 2));

  console.log('\n' + '='.repeat(60));
  console.log('\n📈 Team Performance\n');

  const summary = team.getTeamSummary();
  console.log(`Total Tasks: ${summary.taskCount}`);
  console.log(`Completed: ${summary.completedTasks}`);
  console.log(`Failed: ${summary.failedTasks}`);
  console.log(`Success Rate: ${((summary.completedTasks / summary.taskCount) * 100).toFixed(1)}%`);

  console.log('\n✨ Campaign workflow completed!\n');
}

main().catch(console.error);
