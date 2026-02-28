import { randomUUID } from 'crypto';
import { Agent } from './Agent.js';
import { AgentCapability, AgentConfig } from './types.js';

export class AgentBuilder {
  private config: Partial<AgentConfig> = {
    capabilities: [],
  };

  public setId(id: string): this {
    this.config.id = id;
    return this;
  }

  public setName(name: string): this {
    this.config.name = name;
    return this;
  }

  public setRole(role: string): this {
    this.config.role = role;
    return this;
  }

  public addCapability(capability: AgentCapability): this {
    if (!this.config.capabilities) {
      this.config.capabilities = [];
    }
    this.config.capabilities.push(capability);
    return this;
  }

  public addCapabilities(capabilities: AgentCapability[]): this {
    if (!this.config.capabilities) {
      this.config.capabilities = [];
    }
    this.config.capabilities.push(...capabilities);
    return this;
  }

  public setMetadata(metadata: Record<string, any>): this {
    this.config.metadata = metadata;
    return this;
  }

  public build(): Agent {
    if (!this.config.name) {
      throw new Error('Agent name is required');
    }
    if (!this.config.role) {
      throw new Error('Agent role is required');
    }

    const finalConfig: AgentConfig = {
      id: this.config.id || randomUUID(),
      name: this.config.name,
      role: this.config.role,
      capabilities: this.config.capabilities || [],
      metadata: this.config.metadata,
    };

    return new Agent(finalConfig);
  }

  public static create(): AgentBuilder {
    return new AgentBuilder();
  }
}
