import { expect, test } from "../../apps/web/node_modules/@playwright/test";

test("home page renders and the 3D canvas mounts", async ({ page }) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1 })).toContainText("AI-coordinated work");
  await expect(page.locator("canvas")).toBeVisible();
  expect(errors).toEqual([]);
});
