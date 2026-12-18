// Shared API client entrypoint for web and mobile apps.
export const API_VERSION = "v1";

export interface HealthResponse {
  status: string;
  service: string;
}
