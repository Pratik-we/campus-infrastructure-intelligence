import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { CheckCircle2, Database, Shield, Users } from "lucide-react";
import { authService } from "@/services/authService";
import { useAuth } from "@/store/authStore";
import type { DbHealthResponse } from "@/types/auth";

const PHASES = [
  { phase: "Phase 1", title: "Foundation (Web, FastAPI, PostgreSQL, Auth & RBAC)", status: "Active" },
  { phase: "Phase 2", title: "Core Application (Campuses, Rooms, Assets, QR & Reports)", status: "Next" },
  { phase: "Phase 3", title: "Operations (Work Orders, Assignment, Verification, Notifications)", status: "Planned" },
  { phase: "Phase 4", title: "AI Intelligence (Classification, Deduplication, Priority)", status: "Planned" },
  { phase: "Phase 5", title: "Advanced Analytics (Recurring Faults, MTTR, Preventive)", status: "Planned" },
  { phase: "Phase 6", title: "Mobile & Deployment (Expo App, E2E Tests, Cloud Deploy)", status: "Planned" },
];

export function DashboardPage(): React.ReactElement {
  const { user, hasAnyRole } = useAuth();
  const [dbHealth, setDbHealth] = useState<DbHealthResponse | null>(null);
  const [healthError, setHealthError] = useState(false);

  useEffect(() => {
    let active = true;
    authService
      .getDbHealth()
      .then((res) => {
        if (active) setDbHealth(res);
      })
      .catch(() => {
        if (active) setHealthError(true);
      });
    return () => {
      active = false;
    };
  }, []);

  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "1.25rem" }}>
      <div>
        <h1 style={{ margin: "0 0 0.25rem", fontSize: "1.5rem" }}>
          Welcome back, {user?.full_name}
        </h1>
        <p style={{ margin: 0, color: "var(--text-muted)" }}>
          Phase 1 Foundation is active. Manage authentication, user roles, and backend connectivity.
        </p>
      </div>

      <div className="grid-3">
        <div className="card">
          <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.5rem" }}>
            <Shield size={18} color="#2563eb" />
            <strong>Your Access Role</strong>
          </div>
          <div style={{ fontSize: "1.25rem", fontWeight: 700, textTransform: "capitalize" }}>
            {user?.role}
          </div>
          <div style={{ fontSize: "0.85rem", color: "var(--text-muted)", marginTop: "0.25rem" }}>
            Department: {user?.department || "Not specified"}
          </div>
        </div>

        <div className="card">
          <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.5rem" }}>
            <Database size={18} color="#15803d" />
            <strong>PostgreSQL Connection</strong>
          </div>
          {healthError ? (
            <span className="badge badge-red">API Unreachable</span>
          ) : dbHealth ? (
            <span className={`badge ${dbHealth.database_connected ? "badge-green" : "badge-amber"}`}>
              {dbHealth.database_connected ? "Connected" : "Database Offline"}
            </span>
          ) : (
            <span className="badge badge-blue">Checking...</span>
          )}
          <div style={{ fontSize: "0.85rem", color: "var(--text-muted)", marginTop: "0.45rem" }}>
            Endpoint: <code>/api/v1/health/db</code>
          </div>
        </div>

        <div className="card">
          <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "0.5rem" }}>
            <Users size={18} color="#2563eb" />
            <strong>Role Administration</strong>
          </div>
          {hasAnyRole(["admin", "supervisor"]) ? (
            <>
              <div style={{ fontSize: "0.9rem", color: "var(--text-muted)", marginBottom: "0.75rem" }}>
                Review campus accounts and assign technician or supervisor roles.
              </div>
              <Link to="/users" className="btn btn-primary">
                Open Users & Roles
              </Link>
            </>
          ) : (
            <div style={{ fontSize: "0.9rem", color: "var(--text-muted)" }}>
              Standard portal access active. Contact an Admin to request staff permissions.
            </div>
          )}
        </div>
      </div>

      <div className="card">
        <div style={{ display: "flex", alignItems: "center", gap: "0.5rem", marginBottom: "1rem" }}>
          <CheckCircle2 size={18} color="#2563eb" />
          <strong>Platform Build Roadmap</strong>
        </div>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Phase</th>
                <th>Scope</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {PHASES.map((item) => (
                <tr key={item.phase}>
                  <td style={{ fontWeight: 600 }}>{item.phase}</td>
                  <td>{item.title}</td>
                  <td>
                    <span
                      className={`badge ${
                        item.status === "Active"
                          ? "badge-green"
                          : item.status === "Next"
                          ? "badge-blue"
                          : "badge-amber"
                      }`}
                    >
                      {item.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
