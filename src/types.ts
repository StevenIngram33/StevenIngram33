export interface Message {
  id: string;
  from: string;
  to: string;
  content: any;
  type: 'request' | 'response' | 'broadcast' | 'notification';
  timestamp: number;
  metadata?: Record<string, any>;
}

export interface AgentCapability {
  name: string;
  description: string;
  handler: (input: any) => Promise<any>;
}

export interface AgentConfig {
  id: string;
  name: string;
  role: string;
  capabilities: AgentCapability[];
  metadata?: Record<string, any>;
}

export interface Task {
  id: string;
  description: string;
  assignedTo?: string;
  status: 'pending' | 'in_progress' | 'completed' | 'failed';
  result?: any;
  error?: string;
  createdAt: number;
  completedAt?: number;
}

export interface TeamConfig {
  name: string;
  description: string;
  strategy?: 'parallel' | 'sequential' | 'hierarchical';
}
