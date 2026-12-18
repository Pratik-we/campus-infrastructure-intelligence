import React from "react";
import { NavLink, Outlet, useNavigate } from "react-router-dom";
import {
  Activity,
  Building2,
  ClipboardList,
  Cpu,
  LayoutDashboard,
  LogOut,
  QrCode,
  ShieldCheck,
  Users,
  Wrench,
} from "lucide-react";
import { useAuth } from "@/store/authStore";

export function AppShell(): React.ReactElement {
  const { user, logout, hasAnyRole } = useAuth();
  const navigate = useNavigate();

  async function handleLogout() {
    await logout();
    navigate("/login");
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div>
          <div className="brand">
            <ShieldCheck size={22} color="#60a5fa" />
            <span>Campus Intel</span>
          </div>

          <nav className="nav-list">
            <NavLink
              to="/dashboard"
              className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}
            >
              <LayoutDashboard size={18} />
              <span>Dashboard</span>
            </NavLink>

            {hasAnyRole(["admin", "supervisor"]) && (
              <NavLink
                to="/users"
                className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}
              >
                <Users size={18} />
                <span>Users & Roles</span>
              </NavLink>
            )}

            <div className="nav-section-label">Upcoming Phases</div>
            <span className="nav-link disabled" title="Phase 2">
              <Building2 size={18} />
              <span>Locations (Phase 2)</span>
            </span>
            <span className="nav-link disabled" title="Phase 2">
              <QrCode size={18} />
              <span>Assets & QR (Phase 2)</span>
            </span>
            <span className="nav-link disabled" title="Phase 2">
              <ClipboardList size={18} />
              <span>Reports (Phase 2)</span>
            </span>
            <span className="nav-link disabled" title="Phase 3">
              <Wrench size={18} />
              <span>Work Orders (Phase 3)</span>
            </span>
            <span className="nav-link disabled" title="Phase 4">
              <Cpu size={18} />
              <span>AI Triage (Phase 4)</span>
            </span>
            <span className="nav-link disabled" title="Phase 5">
              <Activity size={18} />
              <span>Analytics (Phase 5)</span>
            </span>
          </nav>
        </div>

        <button type="button" className="btn btn-secondary" onClick={handleLogout}>
          <LogOut size={16} />
          <span>Sign out</span>
        </button>
      </aside>

      <div className="main-area">
        <header className="topbar">
          <div>
            <strong>Campus Infrastructure Intelligence Platform</strong>
          </div>
          {user && (
            <div style={{ display: "flex", alignItems: "center", gap: "0.75rem" }}>
              <div style={{ textAlign: "right" }}>
                <div style={{ fontWeight: 600, fontSize: "0.92rem" }}>{user.full_name}</div>
                <div style={{ fontSize: "0.78rem", color: "var(--text-muted)" }}>{user.email}</div>
              </div>
              <span className="badge badge-blue">{user.role}</span>
            </div>
          )}
        </header>

        <main className="page-content">
          <Outlet />
        </main>
      </div>
    </div>
  );
}
