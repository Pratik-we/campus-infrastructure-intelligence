import { apiRequest } from "./api";
import type { User, UserRole } from "@/types/auth";

export interface ListUsersParams {
  role?: UserRole | "";
  search?: string;
}

export const usersService = {
  list: (params: ListUsersParams = {}): Promise<User[]> => {
    const query = new URLSearchParams();
    if (params.role) query.set("role", params.role);
    if (params.search) query.set("search", params.search);
    const qs = query.toString();
    return apiRequest<User[]>(`/users${qs ? `?${qs}` : ""}`);
  },

  updateRole: (userId: string, role: UserRole): Promise<User> =>
    apiRequest<User>(`/users/${userId}/role`, {
      method: "PATCH",
      body: JSON.stringify({ role }),
    }),

  updateStatus: (userId: string, is_active: boolean): Promise<User> =>
    apiRequest<User>(`/users/${userId}/status`, {
      method: "PATCH",
      body: JSON.stringify({ is_active }),
    }),
};
