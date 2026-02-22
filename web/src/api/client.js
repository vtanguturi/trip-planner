/**
 * API Client
 * ==========
 * Single axios instance. Base URL reads from env so local and cloud work identically.
 * Local:  Vite proxies /api → localhost:8000
 * Cloud:  set VITE_API_BASE_URL=https://your-api-gateway-url
 */
import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "/api",
  headers: { "Content-Type": "application/json" },
});

export default api;
