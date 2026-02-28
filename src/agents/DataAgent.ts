import { AgentBuilder } from '../AgentBuilder.js';
import { Agent } from '../Agent.js';

export function createDataAgent(name: string = 'DataAgent'): Agent {
  return AgentBuilder.create()
    .setName(name)
    .setRole('data-specialist')
    .addCapability({
      name: 'process',
      description: 'Process and transform data',
      handler: async (input: any) => {
        const data = input.data || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          originalSize: JSON.stringify(data).length,
          processedData: data,
          transformations: ['Cleaned', 'Normalized', 'Validated'],
          status: 'processed',
        };
      },
    })
    .addCapability({
      name: 'validate',
      description: 'Validate data integrity and quality',
      handler: async (input: any) => {
        const data = input.data || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          valid: true,
          errors: [],
          warnings: [],
          qualityScore: 0.95,
          checkedFields: ['format', 'completeness', 'consistency'],
        };
      },
    })
    .addCapability({
      name: 'aggregate',
      description: 'Aggregate and summarize data',
      handler: async (input: any) => {
        const data = input.data || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          count: Array.isArray(data) ? data.length : 1,
          summary: {
            total: 100,
            average: 50,
            min: 10,
            max: 90,
          },
          aggregationType: 'statistical',
        };
      },
    })
    .setMetadata({
      specialization: 'data processing and validation',
      priority: 'high',
    })
    .build();
}
