import { expect, test } from "@playwright/test";

test("loads the Books page", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "Books" })).toBeVisible();
});
