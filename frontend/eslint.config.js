import eslint from "@eslint/js";
import tseslint from "typescript-eslint";

export default tseslint.config(
  {
    ignores: ["dist/**", "playwright-report/**", "test-results/**", "src/api/generated/**"],
  },
  eslint.configs.recommended,
  tseslint.configs.recommended,
);
