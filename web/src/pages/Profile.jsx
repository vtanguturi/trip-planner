import { useState, useEffect } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import api from "../api/client";

const TRIP_TYPES = ["sporting_event", "vacation", "day_trip"];
const FLIGHT_PREFS = ["nonstop_only", "max_one_stop", "any"];
const MONTHS = [
  "Jan", "Feb", "Mar", "Apr", "May", "Jun",
  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
];

export default function Profile() {
  const queryClient = useQueryClient();

  const { data: profile, isLoading } = useQuery({
    queryKey: ["profile"],
    queryFn: () => api.get("/profile").then((r) => r.data),
  });

  const [form, setForm] = useState(null);

  useEffect(() => {
    if (profile) setForm(profile);
  }, [profile]);

  const mutation = useMutation({
    mutationFn: (data) => api.put("/profile", data),
    onSuccess: () => queryClient.invalidateQueries(["profile"]),
  });

  if (isLoading || !form) {
    return <p className="text-gray-400 p-8">Loading profile...</p>;
  }

  const toggle = (field, value) => {
    setForm((prev) => {
      const arr = prev[field];
      return {
        ...prev,
        [field]: arr.includes(value)
          ? arr.filter((v) => v !== value)
          : [...arr, value],
      };
    });
  };

  const handleSubmit = () => mutation.mutate(form);

  return (
    <div className="max-w-xl mx-auto p-8 space-y-6">
      <h1 className="text-2xl font-bold text-white">Your Travel Profile</h1>

      {/* Departure Airport */}
      <div>
        <label className="block text-sm text-gray-400 mb-1">Departure Airport (IATA)</label>
        <input
          className="w-full bg-gray-800 text-white rounded px-3 py-2 border border-gray-600 focus:outline-none focus:border-blue-500"
          value={form.departure_airport}
          onChange={(e) => setForm({ ...form, departure_airport: e.target.value.toUpperCase() })}
          maxLength={3}
          placeholder="e.g. JFK"
        />
      </div>

      {/* Budget */}
      <div>
        <label className="block text-sm text-gray-400 mb-1">
          Max Budget per Trip (USD): <span className="text-white font-semibold">${form.budget_usd.toLocaleString()}</span>
        </label>
        <input
          type="range"
          min={200}
          max={20000}
          step={100}
          value={form.budget_usd}
          onChange={(e) => setForm({ ...form, budget_usd: Number(e.target.value) })}
          className="w-full accent-blue-500"
        />
        <div className="flex justify-between text-xs text-gray-500 mt-1">
          <span>$200</span><span>$20,000</span>
        </div>
      </div>

      {/* Flight Preference */}
      <div>
        <label className="block text-sm text-gray-400 mb-2">Flight Preference</label>
        <div className="flex gap-2">
          {FLIGHT_PREFS.map((p) => (
            <button
              key={p}
              onClick={() => setForm({ ...form, flight_preference: p })}
              className={`px-3 py-1.5 rounded text-sm font-medium transition-colors ${
                form.flight_preference === p
                  ? "bg-blue-600 text-white"
                  : "bg-gray-700 text-gray-300 hover:bg-gray-600"
              }`}
            >
              {p.replace(/_/g, " ")}
            </button>
          ))}
        </div>
      </div>

      {/* Trip Types */}
      <div>
        <label className="block text-sm text-gray-400 mb-2">Trip Types</label>
        <div className="flex gap-2">
          {TRIP_TYPES.map((t) => (
            <button
              key={t}
              onClick={() => toggle("trip_types", t)}
              className={`px-3 py-1.5 rounded text-sm font-medium transition-colors ${
                form.trip_types.includes(t)
                  ? "bg-blue-600 text-white"
                  : "bg-gray-700 text-gray-300 hover:bg-gray-600"
              }`}
            >
              {t.replace(/_/g, " ")}
            </button>
          ))}
        </div>
      </div>

      {/* Trip Length */}
      <div className="flex gap-4">
        <div className="flex-1">
          <label className="block text-sm text-gray-400 mb-1">Min Trip Days</label>
          <input
            type="number"
            min={1}
            max={form.max_trip_days}
            value={form.min_trip_days}
            onChange={(e) => setForm({ ...form, min_trip_days: Number(e.target.value) })}
            className="w-full bg-gray-800 text-white rounded px-3 py-2 border border-gray-600 focus:outline-none focus:border-blue-500"
          />
        </div>
        <div className="flex-1">
          <label className="block text-sm text-gray-400 mb-1">Max Trip Days</label>
          <input
            type="number"
            min={form.min_trip_days}
            max={30}
            value={form.max_trip_days}
            onChange={(e) => setForm({ ...form, max_trip_days: Number(e.target.value) })}
            className="w-full bg-gray-800 text-white rounded px-3 py-2 border border-gray-600 focus:outline-none focus:border-blue-500"
          />
        </div>
      </div>

      {/* Preferred Travel Months */}
      <div>
        <label className="block text-sm text-gray-400 mb-2">
          Preferred Travel Months <span className="text-gray-500">(leave empty = no preference)</span>
        </label>
        <div className="flex flex-wrap gap-2">
          {MONTHS.map((m, i) => (
            <button
              key={m}
              onClick={() => toggle("preferred_travel_months", i + 1)}
              className={`w-10 py-1 rounded text-xs font-medium transition-colors ${
                form.preferred_travel_months.includes(i + 1)
                  ? "bg-blue-600 text-white"
                  : "bg-gray-700 text-gray-300 hover:bg-gray-600"
              }`}
            >
              {m}
            </button>
          ))}
        </div>
      </div>

      {/* Notes */}
      <div>
        <label className="block text-sm text-gray-400 mb-1">
          Additional Preferences <span className="text-gray-500">(freeform)</span>
        </label>
        <textarea
          className="w-full bg-gray-800 text-white rounded px-3 py-2 border border-gray-600 focus:outline-none focus:border-blue-500 h-24 resize-none"
          value={form.notes ?? ""}
          onChange={(e) => setForm({ ...form, notes: e.target.value || null })}
          placeholder="e.g. prefer warm weather, avoid school holidays, love live music..."
        />
      </div>

      {/* Save */}
      <button
        onClick={handleSubmit}
        disabled={mutation.isPending}
        className="w-full bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white font-semibold py-2.5 rounded transition-colors"
      >
        {mutation.isPending ? "Saving..." : "Save Profile"}
      </button>

      {mutation.isSuccess && (
        <p className="text-green-400 text-sm text-center">Profile saved ✓</p>
      )}
    </div>
  );
}
