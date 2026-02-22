import { BrowserRouter, Routes, Route } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import Nav from "./components/Nav";
import Suggestions from "./pages/Suggestions";
import Wishlist from "./pages/Wishlist";
import Profile from "./pages/Profile";

const queryClient = new QueryClient();

export default function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <div className="min-h-screen bg-gray-900">
          <Nav />
          <Routes>
            <Route path="/"         element={<Suggestions />} />
            <Route path="/wishlist" element={<Wishlist />} />
            <Route path="/profile"  element={<Profile />} />
          </Routes>
        </div>
      </BrowserRouter>
    </QueryClientProvider>
  );
}
