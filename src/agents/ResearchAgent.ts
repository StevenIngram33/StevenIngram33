import { AgentBuilder } from '../AgentBuilder.js';
import { Agent } from '../Agent.js';

export function createResearchAgent(name: string = 'ResearchAgent'): Agent {
  return AgentBuilder.create()
    .setName(name)
    .setRole('researcher')
    .addCapability({
      name: 'research',
      description: 'Conduct research on a given topic',
      handler: async (input: any) => {
        const topic = input.task || input.topic || input;
        
        // Simulate research process
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          topic,
          findings: [
            `Key insight 1 about ${topic}`,
            `Key insight 2 about ${topic}`,
            `Key insight 3 about ${topic}`,
          ],
          sources: ['Source A', 'Source B', 'Source C'],
          summary: `Research completed on ${topic}. Found 3 key insights from 3 sources.`,
        };
      },
    })
    .addCapability({
      name: 'analyze',
      description: 'Analyze data or information',
      handler: async (input: any) => {
        const data = input.data || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          analysis: `Analyzed ${JSON.stringify(data).length} bytes of data`,
          patterns: ['Pattern 1', 'Pattern 2'],
          recommendations: ['Recommendation 1', 'Recommendation 2'],
        };
      },
    })
    .setMetadata({
      specialization: 'information gathering and analysis',
      priority: 'high',
    })
    .build();
}
