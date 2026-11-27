import { defineConfig } from "orval";

export default defineConfig({
  books: {
    input: "../backend/openapi.yaml",
    output: {
      target: "./src/api/generated/books.ts",
      client: "react-query",
      httpClient: "fetch",
      clean: true,
    },
  },
});
