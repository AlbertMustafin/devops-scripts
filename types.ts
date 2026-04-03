/**
 * Typescript definitions for devops-scripts
 */

export interface Environment {
  env: string;
  name: string;
  port: number;
}

export interface DockerOptions {
  readonly image: string;
  readonly containerName: string;
  readonly port: number;
  readonly env: Environment[];
  readonly volumes: string[];
  readonly command?: string;
}