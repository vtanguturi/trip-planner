import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import api from "../api/client";
import TripCard from "../components/TripCard";

const STATUS_TABS = [
  { key: "pending",  label: "New" },
  { key: "reviewed", label: "Reviewed" },
  { key: null,       label: "All" },
];

export default function Suggestions() {
  const queryClient = useQueryClient();
  const [activeTab, setActiveTab] = useState("pending");

  const { data: suggestions = [], isLoading } = useQuery({
    queryKey: ["suggestions", activeTab],
    queryFn: () =>
      api.get("/suggestions", { params: activeTab ? { status: activeTab } : {} })
         .then((r) => r.data),
  });

  const generateMutation = useMutation({
    mutationFn: () => api.post("/suggestions/generate"),
    onSuccess: () => {
      queryClient.invalidateQueries(["suggestions"]);
    },
  });

  return (
    <div className="max-w-2xl mx-auto p-8 space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-white">Trip Suggestions</h1>
        <button
          onClick={() => generateMutation.mutate()}
          disabled={generateMutation.isPending}
          className="bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white text-sm font-semibold px-4 py-2 rounded-lg transition-colors"
        >
          {generateMutation.isPending ? "Generating..." : "✨ Generate"}
        </button>
      </div>

      {generateMutation.isError && (
        <p className="text-red-400 text-sm">
          {generateMutation.error?.response?.data?.detail ?? "Generation failed."}
        </p>
      )}

      {/* Tabs */}
      <div className="flex gap-1 bg-gray-800 p-1 rounded-lg w-fit">
        {STATUS_TABS.map((tab) => (
          <button
            key={String(tab.key)}
            onClick={() => setActiveTab(tab.key)}
            className={`px-4 py-1.5 rounded-md text-sm font-medium transition-colors ${
              activeTab === tab.key
                ? "bg-gray-600 text-white"
                : "text-gray-400 hover:text-white"
            }`}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* Cards */}
      {isLoading && <p className="text-gray-400">Loading suggestions...</p>}

      {!isLoading && suggestions.length === 0 && (
        <div className="text-center py-16 space-y-3">
          <p className="text-gray-500">No suggestions yet.</p>
          <p className="text-gray-600 text-sm">
            Add items to your wishlist, then hit Generate.
          </p>
        </div>
      )}

      <div className="space-y-4">
        {suggestions.map((s) => (
          <TripCard key={s.id} suggestion={s} />
        ))}
      </div>
    </div>
  );
}
