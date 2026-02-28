import { AgentBuilder } from '../AgentBuilder.js';
import { Agent } from '../Agent.js';

export function createCoordinatorAgent(name: string = 'CoordinatorAgent'): Agent {
  return AgentBuilder.create()
    .setName(name)
    .setRole('coordinator')
    .addCapability({
      name: 'coordinate',
      description: 'Coordinate tasks between multiple agents',
      handler: async (input: any) => {
        const task = input.task || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          task,
          plan: [
            'Step 1: Assign research task',
            'Step 2: Assign writing task',
            'Step 3: Review and compile results',
          ],
          estimatedTime: '5 minutes',
          status: 'coordinated',
        };
      },
    })
    .addCapability({
      name: 'plan',
      description: 'Create execution plans for complex tasks',
      handler: async (input: any) => {
        const objective = input.objective || input.task || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          objective,
          steps: [
            { step: 1, action: 'Analyze requirements', agent: 'researcher' },
            { step: 2, action: 'Execute main task', agent: 'worker' },
            { step: 3, action: 'Review results', agent: 'coordinator' },
          ],
          dependencies: ['Step 2 depends on Step 1', 'Step 3 depends on Step 2'],
          timeline: 'sequential',
        };
      },
    })
    .addCapability({
      name: 'review',
      description: 'Review and validate work from other agents',
      handler: async (input: any) => {
        const work = input.work || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          work,
          approved: true,
          feedback: 'Work meets quality standards',
          suggestions: ['Minor improvement 1', 'Minor improvement 2'],
          rating: 4.5,
        };
      },
    })
    .setMetadata({
      specialization: 'task coordination and planning',
      priority: 'critical',
      authority: 'high',
    })
    .build();
}
