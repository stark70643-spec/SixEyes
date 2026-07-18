import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import App from "./App";

// Genuine component test with NO browser-DOM dependency: React server rendering
// produces real markup from the real component in Vitest's node environment.
describe("App", () => {
  it("renders the skeleton heading and the no-trading statement", () => {
    const html = renderToStaticMarkup(<App />);
    expect(html).toContain("SixEyes terminal - Phase 0.5 skeleton");
    expect(html).toContain("No market data, no execution, no trading capability.");
  });
});
