import react from "@vitejs/plugin-react";
import { defineConfig } from "vitest/config";

// Phase 0.5 skeleton: Vite build + Vitest runner in one config. The test
// environment is deliberately "node" - the component test uses React server
// rendering, so no browser-DOM package (jsdom/happy-dom) is required.
export default defineConfig({
  plugins: [react()],
  test: {
    environment: "node",
  },
});
