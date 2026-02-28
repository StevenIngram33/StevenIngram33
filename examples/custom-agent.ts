import { AgentBuilder } from '../src/AgentBuilder.js';
import { AgentTeam } from '../src/AgentTeam.js';

// Example: Creating a custom agent for code review

function createCodeReviewAgent(name: string) {
  return AgentBuilder.create()
    .setName(name)
    .setRole('code-reviewer')
    .addCapability({
      name: 'review',
      description: 'Review code for quality and best practices',
      handler: async (input: any) => {
        const code = input.code || input;
        
        // Simulate code review
        await new Promise(resolve => setTimeout(resolve, 150));
        
        return {
          code,
          issues: [
            { severity: 'warning', line: 10, message: 'Consider using const instead of let' },
            { severity: 'info', line: 25, message: 'This function could be simplified' },
          ],
          suggestions: [
            'Add error handling',
            'Improve variable naming',
            'Add unit tests',
          ],
          rating: 8.5,
          approved: true,
        };
      },
    })
    .addCapability({
      name: 'refactor',
      description: 'Suggest refactoring improvements',
      handler: async (input: any) => {
        const code = input.code || input;
        
        await new Promise(resolve => setTimeout(resolve, 150));
        
        return {
          original: code,
          refactored: `// Refactored version\n${code}`,
          improvements: [
            'Extracted common logic into helper function',
            'Reduced cyclomatic complexity',
            'Improved readability',
          ],
          estimatedImpact: 'medium',
        };
      },
    })
    .setMetadata({
      specialization: 'code quality and refactoring',
      languages: ['JavaScript', 'TypeScript', 'Python'],
      priority: 'high',
    })
    .build();
}

// Example: Creating a testing agent

function createTestingAgent(name: string) {
  return AgentBuilder.create()
    .setName(name)
    .setRole('tester')
    .addCapability({
      name: 'generateTests',
      description: 'Generate unit tests for code',
      handler: async (input: any) => {
        const code = input.code || input;
        
        await new Promise(resolve => setTimeout(resolve, 150));
        
        return {
          testSuite: `
describe('Generated Tests', () => {
  it('should handle valid input', () => {
    // Test implementation
  });
  
  it('should handle edge cases', () => {
    // Test implementation
  });
  
  it('should throw on invalid input', () => {
    // Test implementation
  });
});
          `,
          coverage: 85,
          testCount: 3,
        };
      },
    })
    .addCapability({
      name: 'runTests',
      description: 'Execute test suite',
      handler: async (input: any) => {
        const tests = input.tests || input;
        
        await new Promise(resolve => setTimeout(resolve, 200));
        
        return {
          passed: 8,
          failed: 1,
          skipped: 0,
          total: 9,
          duration: 1250,
          failures: [
            { test: 'should handle edge case X', error: 'Expected true but got false' },
          ],
        };
      },
    })
    .setMetadata({
      specialization: 'automated testing',
      frameworks: ['Jest', 'Mocha', 'Pytest'],
    })
    .build();
}

// Example usage: Building a software development team

async function main() {
  console.log('🔧 Custom Agent Example: Software Development Team\n');
  
  const devTeam = new AgentTeam({
    name: 'Dev Team',
    description: 'Code review and testing team',
    strategy: 'sequential',
  });

  const reviewer = createCodeReviewAgent('CodeReviewer');
  const tester = createTestingAgent('TestBot');

  devTeam.addAgent(reviewer);
  devTeam.addAgent(tester);

  console.log('Team assembled:');
  const summary = devTeam.getTeamSummary();
  summary.agents.forEach(agent => {
    console.log(`  • ${agent.name} (${agent.role})`);
    console.log(`    Capabilities: ${agent.capabilities.join(', ')}`);
  });

  console.log('\n📝 Executing development workflow...\n');

  const workflow = [
    {
      description: 'Review submitted code',
      capability: 'review',
    },
    {
      description: 'Generate unit tests',
      capability: 'generateTests',
    },
    {
      description: 'Run test suite',
      capability: 'runTests',
    },
  ];

  const results = await devTeam.executeWorkflow(workflow);

  results.forEach((task, index) => {
    console.log(`Step ${index + 1}: ${task.description}`);
    console.log(`  Status: ${task.status}`);
    if (task.result) {
      console.log(`  Result: ${JSON.stringify(task.result, null, 2).substring(0, 300)}...`);
    }
    console.log('');
  });

  console.log('✅ Workflow completed!\n');
}

main().catch(console.error);
