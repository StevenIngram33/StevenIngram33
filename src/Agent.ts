import { randomUUID } from 'crypto';
import { Message, AgentCapability, AgentConfig } from './types.js';

export class Agent {
  public readonly id: string;
  public readonly name: string;
  public readonly role: string;
  private capabilities: Map<string, AgentCapability>;
  private messageQueue: Message[] = [];
  private messageHandlers: Map<string, (message: Message) => void> = new Map();
  public metadata: Record<string, any>;
  private isActive: boolean = true;

  constructor(config: AgentConfig) {
    this.id = config.id;
    this.name = config.name;
    this.role = config.role;
    this.capabilities = new Map(
      config.capabilities.map(cap => [cap.name, cap])
    );
    this.metadata = config.metadata || {};
  }

  public getCapabilities(): AgentCapability[] {
    return Array.from(this.capabilities.values());
  }

  public hasCapability(capabilityName: string): boolean {
    return this.capabilities.has(capabilityName);
  }

  public async executeCapability(capabilityName: string, input: any): Promise<any> {
    const capability = this.capabilities.get(capabilityName);
    if (!capability) {
      throw new Error(`Agent ${this.name} does not have capability: ${capabilityName}`);
    }

    try {
      const result = await capability.handler(input);
      return result;
    } catch (error) {
      throw new Error(`Failed to execute capability ${capabilityName}: ${error}`);
    }
  }

  public async sendMessage(to: string, content: any, type: Message['type'] = 'request'): Promise<Message> {
    const message: Message = {
      id: randomUUID(),
      from: this.id,
      to,
      content,
      type,
      timestamp: Date.now(),
    };

    const handler = this.messageHandlers.get(to);
    if (handler) {
      handler(message);
    }

    return message;
  }

  public receiveMessage(message: Message): void {
    if (!this.isActive) {
      return;
    }

    this.messageQueue.push(message);
    this.processMessage(message);
  }

  private async processMessage(message: Message): Promise<void> {
    if (message.type === 'request' && message.content.capability) {
      try {
        const result = await this.executeCapability(
          message.content.capability,
          message.content.input
        );

        const response: Message = {
          id: randomUUID(),
          from: this.id,
          to: message.from,
          content: { result, requestId: message.id },
          type: 'response',
          timestamp: Date.now(),
        };

        const handler = this.messageHandlers.get(message.from);
        if (handler) {
          handler(response);
        }
      } catch (error) {
        const errorResponse: Message = {
          id: randomUUID(),
          from: this.id,
          to: message.from,
          content: { error: (error as Error).message, requestId: message.id },
          type: 'response',
          timestamp: Date.now(),
        };

        const handler = this.messageHandlers.get(message.from);
        if (handler) {
          handler(errorResponse);
        }
      }
    }
  }

  public registerMessageHandler(targetId: string, handler: (message: Message) => void): void {
    this.messageHandlers.set(targetId, handler);
  }

  public getMessageHistory(): Message[] {
    return [...this.messageQueue];
  }

  public activate(): void {
    this.isActive = true;
  }

  public deactivate(): void {
    this.isActive = false;
  }

  public isAgentActive(): boolean {
    return this.isActive;
  }

  public getInfo(): { id: string; name: string; role: string; capabilities: string[] } {
    return {
      id: this.id,
      name: this.name,
      role: this.role,
      capabilities: Array.from(this.capabilities.keys()),
    };
  }
}
