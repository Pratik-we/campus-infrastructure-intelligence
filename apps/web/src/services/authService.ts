import { apiRequest } from "./api";
import type {
  DbHealthResponse,
  LoginPayload,
  RegisterPayload,
  TokenResponse,
  User,
} from "@/types/auth";

export const authService = {
  login: (payload: LoginPayload): Promise<TokenResponse> =>
    apiRequest<TokenResponse>("/auth/login", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  register: (payload: RegisterPayload): Promise<TokenResponse> =>
    apiRequest<TokenResponse>("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    }),

  logout: (): Promise<void> =>
    apiRequest<void>("/auth/logout", { method: "POST" }),

  getMe: (): Promise<User> => apiRequest<User>("/auth/me"),

  getDbHealth: (): Promise<DbHealthResponse> =>
    apiRequest<DbHealthResponse>("/health/db"),
};
