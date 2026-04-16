/**
 * API client without authentication.
 * Use this instead of raw `fetch` for all API calls.
 */

/**
 * Initialize the API client (no-op since no auth is required)
 */
export function initApiClient(
  getToken?: () => string | null,
  refreshToken?: () => Promise<string | null>,
  onFailure?: () => void
) {
  // No-op - authentication not required
}

/**
 * Simple fetch wrapper without authentication.
 */
export async function apiFetch(
  url: string,
  options: RequestInit = {}
): Promise<Response> {
  const headers = new Headers(options.headers);
  if (!headers.has("Content-Type") && !(options.body instanceof FormData)) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(url, { ...options, headers });
  return response;
}
