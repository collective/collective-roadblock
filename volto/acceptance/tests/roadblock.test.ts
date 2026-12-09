// The acceptance backend and frontend run with the roadblock on
// (ENABLE_ROADBLOCK=true), and the acceptance layer of the demo project creates
// the user picard.
import { expect, test } from './test';

const API_URL = `${
  process.env.API_PATH ||
  `http://${process.env.BACKEND_HOST || '127.0.0.1'}:55001/${process.env.SITE_ID || 'plone'}`
}/++api++`;
const USERNAME = 'picard';
const PASSWORD = 'makeitso';

function basicAuth(username: string, password: string) {
  const token = Buffer.from(`${username}:${password}`, 'utf8').toString(
    'base64',
  );
  return `Basic ${token}`;
}

test.describe('Roadblock', () => {
  test.describe('Backend', () => {
    test('Anonymous requests to the API are refused', async ({ request }) => {
      const response = await request.get(`${API_URL}/`, {
        headers: { Accept: 'application/json' },
      });
      expect(response.status()).toBe(401);
    });

    test('The login endpoint stays open', async ({ request }) => {
      const response = await request.get(`${API_URL}/@site`, {
        headers: { Accept: 'application/json' },
      });
      expect(response.status()).toBe(200);
    });

    test('picard reaches the API', async ({ request }) => {
      const response = await request.get(`${API_URL}/`, {
        headers: {
          Accept: 'application/json',
          Authorization: basicAuth(USERNAME, PASSWORD),
        },
      });
      expect(response.status()).toBe(200);
    });
  });

  test.describe('Frontend', () => {
    test('Anonymous visitors are sent to the login form', async ({ page }) => {
      await page.goto('/');
      await expect(page).toHaveURL((url) => url.pathname === '/login');
      await expect(page.locator('#login-form-submit')).toBeVisible();
    });

    test('The page asked for is kept for after the login', async ({ page }) => {
      await page.goto('/images');
      await expect(page).toHaveURL(
        (url) =>
          url.pathname === '/login' && url.search === '?return_url=%2Fimages',
      );
    });

    test('picard logs in and goes back to the page', async ({ page }) => {
      await page.goto('/images');
      await page.locator('#login').fill(USERNAME);
      await page.locator('#password').fill(PASSWORD);
      await page.locator('#login-form-submit').click();
      await expect(page).toHaveURL((url) => url.pathname === '/images');
      await expect(page.locator('h1.documentFirstHeading')).toContainText(
        'Images',
      );
    });
  });
});
