import { NavLink } from "react-router-dom";

const links = [
  { to: "/",            label: "✈️  Suggestions" },
  { to: "/wishlist",    label: "📋 Wishlist" },
  { to: "/profile",     label: "⚙️  Profile" },
];

export default function Nav() {
  return (
    <nav className="bg-gray-900 border-b border-gray-800 px-6 py-3 flex items-center gap-6">
      <span className="text-white font-bold text-lg mr-4">🗺️ Trip Planner</span>
      {links.map((l) => (
        <NavLink
          key={l.to}
          to={l.to}
          end={l.to === "/"}
          className={({ isActive }) =>
            `text-sm font-medium transition-colors ${
              isActive ? "text-white" : "text-gray-400 hover:text-white"
            }`
          }
        >
          {l.label}
        </NavLink>
      ))}
    </nav>
  );
}
