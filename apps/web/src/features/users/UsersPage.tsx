import React, { useCallback, useEffect, useState } from "react";
import { ApiError } from "@/services/api";
import { usersService } from "@/services/usersService";
import { useAuth } from "@/store/authStore";
import { ALL_ROLES, type User, type UserRole } from "@/types/auth";

export function UsersPage(): React.ReactElement {
  const { user: currentUser } = useAuth();
  const isAdmin = currentUser?.role === "admin";

  const [users, setUsers] = useState<User[]>([]);
  const [roleFilter, setRoleFilter] = useState<UserRole | "">("");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [busyUserId, setBusyUserId] = useState<string | null>(null);

  const loadUsers = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await usersService.list({ role: roleFilter, search });
      setUsers(data);
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to load users.");
    } finally {
      setLoading(false);
    }
  }, [roleFilter, search]);

  useEffect(() => {
    loadUsers();
  }, [loadUsers]);

  async function handleRoleChange(userId: string, newRole: UserRole) {
    setBusyUserId(userId);
    setError(null);
    try {
      const updated = await usersService.updateRole(userId, newRole);
      setUsers((prev) => prev.map((u) => (u.id === userId ? updated : u)));
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to update role.");
    } finally {
      setBusyUserId(null);
    }
  }

  async function handleStatusToggle(target: User) {
    setBusyUserId(target.id);
    setError(null);
    try {
      const updated = await usersService.updateStatus(target.id, !target.is_active);
      setUsers((prev) => prev.map((u) => (u.id === target.id ? updated : u)));
    } catch (err) {
      setError(err instanceof ApiError ? err.message : "Failed to update status.");
    } finally {
      setBusyUserId(null);
    }
  }

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "1.25rem" }}>
      <div>
        <h1 style={{ margin: "0 0 0.25rem", fontSize: "1.5rem" }}>Users & Role Management</h1>
        <p style={{ margin: 0, color: "var(--text-muted)" }}>
          {isAdmin
            ? "Assign institutional roles and manage active account access."
            : "View campus user directory and assigned roles (Admin required to edit)."}
        </p>
      </div>

      <div className="card" style={{ display: "flex", gap: "0.85rem", flexWrap: "wrap" }}>
        <input
          type="search"
          className="input"
          style={{ maxWidth: "300px" }}
          placeholder="Search name or email..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <select
          className="select"
          style={{ maxWidth: "200px" }}
          value={roleFilter}
          onChange={(e) => setRoleFilter(e.target.value as UserRole | "")}
        >
          <option value="">All Roles</option>
          {ALL_ROLES.map((r) => (
            <option key={r} value={r}>
              {r}
            </option>
          ))}
        </select>
        <button type="button" className="btn btn-secondary" onClick={loadUsers}>
          Refresh
        </button>
      </div>

      {error && <div className="alert-error">{error}</div>}

      <div className="card table-wrap">
        {loading ? (
          <div>Loading users...</div>
        ) : users.length === 0 ? (
          <div style={{ color: "var(--text-muted)" }}>No users matched your filters.</div>
        ) : (
          <table>
            <thead>
              <tr>
                <th>Name</th>
                <th>Email</th>
                <th>Department</th>
                <th>Role</th>
                <th>Status</th>
                {isAdmin && <th>Actions</th>}
              </tr>
            </thead>
            <tbody>
              {users.map((u) => (
                <tr key={u.id}>
                  <td style={{ fontWeight: 600 }}>{u.full_name}</td>
                  <td>{u.email}</td>
                  <td>{u.department || "—"}</td>
                  <td>
                    {isAdmin ? (
                      <select
                        className="select"
                        style={{ minWidth: "135px", padding: "0.35rem 0.5rem" }}
                        value={u.role}
                        disabled={busyUserId === u.id}
                        onChange={(e) => handleRoleChange(u.id, e.target.value as UserRole)}
                      >
                        {ALL_ROLES.map((r) => (
                          <option key={r} value={r}>
                            {r}
                          </option>
                        ))}
                      </select>
                    ) : (
                      <span className="badge badge-blue">{u.role}</span>
                    )}
                  </td>
                  <td>
                    <span className={`badge ${u.is_active ? "badge-green" : "badge-red"}`}>
                      {u.is_active ? "Active" : "Inactive"}
                    </span>
                  </td>
                  {isAdmin && (
                    <td>
                      <button
                        type="button"
                        className={`btn ${u.is_active ? "btn-danger-soft" : "btn-secondary"}`}
                        style={{ padding: "0.35rem 0.7rem", fontSize: "0.82rem" }}
                        disabled={busyUserId === u.id || u.id === currentUser?.id}
                        onClick={() => handleStatusToggle(u)}
                      >
                        {u.is_active ? "Deactivate" : "Activate"}
                      </button>
                    </td>
                  )}
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </div>
    </div>
  );
}
