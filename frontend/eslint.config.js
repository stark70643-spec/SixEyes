import reactHooks from "eslint-plugin-react-hooks";
import tseslint from "typescript-eslint";

// Flat config (ESLint 10). typescript-eslint's recommended set covers JS+TS;
// the react-hooks rules are wired explicitly so the config does not depend on
// the plugin's own preset shape.
export default tseslint.config(
  { ignores: ["dist/"] },
  ...tseslint.configs.recommended,
  {
    files: ["**/*.{ts,tsx}"],
    plugins: { "react-hooks": reactHooks },
    rules: {
      "react-hooks/rules-of-hooks": "error",
      "react-hooks/exhaustive-deps": "warn",
    },
  },
);
