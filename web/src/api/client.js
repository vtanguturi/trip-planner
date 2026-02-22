/**
 * API Client
 * ==========
 * Single axios instance for all API calls.
 * Base URL reads from env so local and cloud work identically.
 *
 * Local:  VITE_API_BASE_URL is not set → defaults to /api (proxied by Vite to localhost:8000)
 * Cloud:  VITE_API_BASE_URL=https://your-api-gateway-url.amazonaws.com
 */
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "/api",
  headers: {
    "Content-Type": "application/json",
  },
});

export default api;
