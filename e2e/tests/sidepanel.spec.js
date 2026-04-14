// @ts-check
const { test, expect } = require('@playwright/test');

test('should display search input', async ({ page }) => {
  await page.goto('/');
  
  // Check that the search input is visible
  const searchInput = page.locator('input[type="text"]');
  await expect(searchInput).toBeVisible();
});

test('should allow typing in search input', async ({ page }) => {
  await page.goto('/');
  
  const searchInput = page.locator('input[type="text"]');
  await searchInput.fill('test query');
  
  await expect(searchInput).toHaveValue('test query');
});

test('should display results after search', async ({ page }) => {
  await page.goto('/');
  
  const searchInput = page.locator('input[type="text"]');
  await searchInput.fill('test query');
  
  const searchButton = page.locator('button[type="submit"]');
  await searchButton.click();
  
  // Wait for results to appear
  const results = page.locator('.results');
  await expect(results).toBeVisible({ timeout: 10000 });
});