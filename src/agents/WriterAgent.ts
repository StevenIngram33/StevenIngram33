import { AgentBuilder } from '../AgentBuilder.js';
import { Agent } from '../Agent.js';

export function createWriterAgent(name: string = 'WriterAgent'): Agent {
  return AgentBuilder.create()
    .setName(name)
    .setRole('writer')
    .addCapability({
      name: 'write',
      description: 'Write content based on given information',
      handler: async (input: any) => {
        const topic = input.task || input.topic || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          title: `Article: ${topic}`,
          content: `This is a well-written article about ${topic}. It covers all the important aspects and provides valuable insights.`,
          wordCount: 150,
          format: 'article',
        };
      },
    })
    .addCapability({
      name: 'edit',
      description: 'Edit and improve existing content',
      handler: async (input: any) => {
        const content = input.content || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          original: content,
          edited: `[EDITED] ${content}`,
          improvements: ['Fixed grammar', 'Improved clarity', 'Enhanced structure'],
          changeCount: 3,
        };
      },
    })
    .addCapability({
      name: 'summarize',
      description: 'Summarize long-form content',
      handler: async (input: any) => {
        const content = input.content || input;
        
        await new Promise(resolve => setTimeout(resolve, 100));
        
        return {
          summary: `Summary of: ${JSON.stringify(content).substring(0, 100)}...`,
          keyPoints: ['Point 1', 'Point 2', 'Point 3'],
          length: 'short',
        };
      },
    })
    .setMetadata({
      specialization: 'content creation and editing',
      priority: 'medium',
    })
    .build();
}
