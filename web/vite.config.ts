import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { loadEnv } from "vite";
import { defineConfig } from "vitest/config";

const env = loadEnv("", "..", "");

export default defineConfig({
  plugins: [react(), tailwindcss()],
  test: { environment: "jsdom" },
  server: {
    proxy: { "/v1": { target: "http://localhost:7777", headers: { Authorization: `Bearer ${env.API_KEY}` } } },
  },
});
