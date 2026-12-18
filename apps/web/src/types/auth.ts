export type UserRole = "student" | "faculty" | "technician" | "supervisor" | "admin";

export const ALL_ROLES: UserRole[] = [
  "student",
  "faculty",
  "technician",
  "supervisor",
  "admin",
];

export interface User {
  id: string;
  full_name: string;
  email: string;
  role: UserRole;
  department: string | null;
  campus_id: string | null;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
  user: User;
}

export interface LoginPayload {
  email: string;
  password: string;
}

export interface RegisterPayload {
  full_name: string;
  email: string;
  password: string;
  department?: string;
}

export interface DbHealthResponse {
  database_connected: boolean;
  status: string;
}
