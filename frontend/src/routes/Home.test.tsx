import { renderToStaticMarkup } from "react-dom/server";
import { expect, test } from "vitest";
import { Home } from "./Home";

test("renders the Books heading", () => {
  expect(renderToStaticMarkup(<Home />)).toMatch(/<h1[^>]*>Books<\/h1>/);
});
