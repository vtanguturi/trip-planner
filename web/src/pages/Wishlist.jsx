import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import api from "../api/client";

const TRIP_TYPE_LABELS = {
  sporting_event: "🏆 Sporting Event",
  vacation: "🌴 Vacation",
  day_trip: "🗺️ Day Trip",
};

export default function Wishlist() {
  const queryClient = useQueryClient();
  const [rawText, setRawText] = useState("");
  const [error, setError] = useState(null);

  const { data: items = [], isLoading } = useQuery({
    queryKey: ["wishlist"],
    queryFn: () => api.get("/wishlist").then((r) => r.data),
  });

  const submitMutation = useMutation({
    mutationFn: (raw_text) => api.post("/wishlist", { raw_text }),
    onSuccess: () => {
      queryClient.invalidateQueries(["wishlist"]);
      setRawText("");
      setError(null);
    },
    onError: (err) => {
      setError(err.response?.data?.detail ?? "Something went wrong.");
    },
  });

  const deleteMutation = useMutation({
    mutationFn: (id) => api.delete(`/wishlist/${id}`),
    onSuccess: () => queryClient.invalidateQueries(["wishlist"]),
  });

  const handleSubmit = () => {
    if (!rawText.trim()) return;
    submitMutation.mutate(rawText);
  };

  return (
    <div className="max-w-2xl mx-auto p-8 space-y-8">
      <h1 className="text-2xl font-bold text-white">Your Wishlist</h1>

      {/* Input */}
      <div className="space-y-3">
        <label className="block text-sm text-gray-400">
          Paste your travel ideas — one per line, bullet points welcome
        </label>
        <textarea
          className="w-full bg-gray-800 text-white rounded px-4 py-3 border border-gray-600 focus:outline-none focus:border-blue-500 h-40 resize-none font-mono text-sm"
          value={rawText}
          onChange={(e) => setRawText(e.target.value)}
          placeholder={"- F1 race in Monaco in May\n- Northern Lights in Iceland\n- Weekend in Lisbon\n- NBA Finals if the Knicks make it"}
        />
        {error && <p className="text-red-400 text-sm">{error}</p>}
        <button
          onClick={handleSubmit}
          disabled={submitMutation.isPending || !rawText.trim()}
          className="w-full bg-blue-600 hover:bg-blue-500 disabled:opacity-50 text-white font-semibold py-2.5 rounded transition-colors"
        >
          {submitMutation.isPending ? "Parsing & Saving..." : "Add to Wishlist"}
        </button>
      </div>

      {/* List */}
      <div className="space-y-3">
        {isLoading && <p className="text-gray-400">Loading wishlist...</p>}

        {!isLoading && items.length === 0 && (
          <p className="text-gray-500 text-sm">No items yet. Add some travel ideas above.</p>
        )}

        {items.map((item) => (
          <div
            key={item.id}
            className="bg-gray-800 border border-gray-700 rounded-lg px-4 py-3 flex items-start justify-between gap-4"
          >
            <div className="space-y-1 flex-1 min-w-0">
              <div className="flex items-center gap-2 flex-wrap">
                <span className="text-white font-medium">{item.destination}</span>
                <span className="text-gray-400 text-sm">{item.country}</span>
                {item.iata_code && (
                  <span className="text-xs bg-gray-700 text-gray-300 px-2 py-0.5 rounded">
                    {item.iata_code}
                  </span>
                )}
                {item.trip_type && (
                  <span className="text-xs bg-blue-900 text-blue-300 px-2 py-0.5 rounded">
                    {TRIP_TYPE_LABELS[item.trip_type] ?? item.trip_type}
                  </span>
                )}
              </div>

              {item.event_name && (
                <p className="text-sm text-gray-300">{item.event_name}</p>
              )}

              <p className="text-xs text-gray-500 truncate">{item.raw_input}</p>
            </div>

            <button
              onClick={() => deleteMutation.mutate(item.id)}
              disabled={deleteMutation.isPending}
              className="text-gray-500 hover:text-red-400 transition-colors text-lg leading-none flex-shrink-0 mt-0.5"
              title="Remove"
            >
              ×
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
