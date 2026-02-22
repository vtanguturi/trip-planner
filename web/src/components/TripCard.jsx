import api from "../api/client";
import { useMutation, useQueryClient } from "@tanstack/react-query";

const TRIP_TYPE_EMOJI = {
  sporting_event: "🏆",
  vacation: "🌴",
  day_trip: "🗺️",
};

export default function TripCard({ suggestion }) {
  const queryClient = useQueryClient();

  const feedbackMutation = useMutation({
    mutationFn: ({ status, note }) =>
      api.post(`/suggestions/${suggestion.id}/feedback`, { status, note }),
    onSuccess: () => queryClient.invalidateQueries(["suggestions"]),
  });

  const isReviewed = suggestion.status === "reviewed";

  return (
    <div className={`bg-gray-800 border rounded-xl p-5 space-y-3 transition-opacity ${isReviewed ? "opacity-50" : "border-gray-700"}`}>
      {/* Header */}
      <div className="flex items-start justify-between gap-2">
        <div>
          <div className="flex items-center gap-2">
            <span className="text-lg">{TRIP_TYPE_EMOJI[suggestion.trip_type] ?? "✈️"}</span>
            <h3 className="text-white font-semibold text-lg leading-tight">{suggestion.title}</h3>
          </div>
          <p className="text-gray-400 text-sm mt-0.5">
            {suggestion.suggested_outbound} → {suggestion.suggested_return}
          </p>
        </div>
        <div className="text-right flex-shrink-0">
          <p className="text-green-400 font-bold text-lg">${suggestion.estimated_total_usd.toLocaleString()}</p>
          <p className="text-gray-500 text-xs">est. total</p>
        </div>
      </div>

      {/* Summary */}
      <p className="text-gray-300 text-sm leading-relaxed">{suggestion.summary}</p>

      {/* Highlights */}
      {suggestion.highlights?.length > 0 && (
        <ul className="space-y-1">
          {suggestion.highlights.map((h, i) => (
            <li key={i} className="text-sm text-blue-300 flex items-start gap-1.5">
              <span className="mt-0.5">→</span>
              <span>{h}</span>
            </li>
          ))}
        </ul>
      )}

      {/* Flight */}
      {suggestion.recommended_flight && (
        <div className="bg-gray-700 rounded-lg px-3 py-2 text-sm flex items-center justify-between">
          <span className="text-gray-300">
            ✈️ {suggestion.recommended_flight.airline} · {suggestion.recommended_flight.stops === 0 ? "Nonstop" : `${suggestion.recommended_flight.stops} stop`}
          </span>
          <span className="text-green-400 font-medium">
            ${suggestion.recommended_flight.price_usd.toLocaleString()}
          </span>
        </div>
      )}

      {/* Event */}
      {suggestion.event && (
        <div className="bg-gray-700 rounded-lg px-3 py-2 text-sm">
          <span className="text-yellow-300">🎟️ {suggestion.event.event_name}</span>
          {suggestion.event.estimated_ticket_price_usd && (
            <span className="text-gray-400 ml-2">~${suggestion.event.estimated_ticket_price_usd}</span>
          )}
        </div>
      )}

      {/* Weather */}
      {suggestion.weather_note && (
        <p className="text-gray-400 text-xs">🌤️ {suggestion.weather_note}</p>
      )}

      {/* Feedback buttons */}
      {!isReviewed && (
        <div className="flex gap-2 pt-1">
          <button
            onClick={() => feedbackMutation.mutate({ status: "interested" })}
            disabled={feedbackMutation.isPending}
            className="flex-1 bg-green-700 hover:bg-green-600 text-white text-sm font-medium py-2 rounded-lg transition-colors"
          >
            👍 Interested
          </button>
          <button
            onClick={() => feedbackMutation.mutate({ status: "save_for_later" })}
            disabled={feedbackMutation.isPending}
            className="flex-1 bg-gray-600 hover:bg-gray-500 text-white text-sm font-medium py-2 rounded-lg transition-colors"
          >
            🔖 Save
          </button>
          <button
            onClick={() => feedbackMutation.mutate({ status: "not_for_me" })}
            disabled={feedbackMutation.isPending}
            className="flex-1 bg-red-900 hover:bg-red-800 text-white text-sm font-medium py-2 rounded-lg transition-colors"
          >
            👎 Pass
          </button>
        </div>
      )}

      {isReviewed && suggestion.feedback && (
        <p className="text-gray-500 text-xs text-center pt-1">
          Marked as: <span className="text-gray-400">{suggestion.feedback.status.replace(/_/g, " ")}</span>
        </p>
      )}
    </div>
  );
}
