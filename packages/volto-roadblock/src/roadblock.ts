/**
 * Decide whether a request for a page should be sent to the login form.
 *
 * The backend (collective.roadblock) is what keeps anonymous visitors out:
 * it answers 401 to every request but the few the frontend needs to show the
 * login form. This module only spares visitors Volto's "Unauthorized" page by
 * sending them to the login form first, and back to the page once they log in.
 */

export type RoadblockSettings = {
  /**
   * Whether the roadblock is on. Leave it undefined to read the
   * `ENABLE_ROADBLOCK` environment variable of the Volto server at startup.
   */
  enabled?: boolean;
  /** Path of the login form. */
  loginPath: string;
  /**
   * Path segments of the Volto routes that anonymous visitors may reach:
   * the login form and what it links to.
   */
  allowedSegments: string[];
  /** Name of the cookie holding the authentication token. */
  cookieName: string;
};

export const defaultSettings: RoadblockSettings = {
  enabled: undefined,
  loginPath: '/login',
  allowedSegments: ['login', 'logout', 'passwordreset', 'static'],
  cookieName: 'auth_token',
};

const truthy = new Set(['t', 'true', 'y', 'yes', 'on', '1']);

/** Return whether an environment variable holds a true value. */
export function asBool(value: string | undefined): boolean {
  return truthy.has((value ?? '').trim().toLowerCase());
}

/**
 * Return whether a path names one of the allowed Volto routes, such as
 * `/login`, `/en/login` or `/passwordreset/<token>`.
 */
export function isAllowedPath(
  path: string,
  allowedSegments: string[],
): boolean {
  const segments = path.split('/').filter(Boolean);
  return segments.some((segment) => allowedSegments.includes(segment));
}

/** Return the value of a cookie in a `Cookie` header. */
export function getCookie(
  header: string | undefined,
  name: string,
): string | undefined {
  if (!header) return undefined;
  for (const part of header.split(';')) {
    const index = part.indexOf('=');
    if (index === -1) continue;
    if (part.slice(0, index).trim() === name) {
      return decodeURIComponent(part.slice(index + 1).trim());
    }
  }
  return undefined;
}

/**
 * Return whether a JSON Web Token has not expired yet.
 *
 * The signature is not checked: the backend does that on every request. A
 * token that cannot be read counts as expired.
 */
export function isTokenValid(
  token: string | undefined,
  now: number = Date.now(),
): boolean {
  if (!token) return false;
  const payload = token.split('.')[1];
  if (!payload) return false;
  try {
    const base64 = payload.replace(/-/g, '+').replace(/_/g, '/');
    const padded = base64.padEnd(Math.ceil(base64.length / 4) * 4, '=');
    const { exp } = JSON.parse(atob(padded)) as { exp?: number };
    return typeof exp !== 'number' || exp * 1000 > now;
  } catch {
    return false;
  }
}

/** Return whether a request asks for an HTML page, as a browser does. */
export function acceptsHtml(accept: string | undefined): boolean {
  return (accept ?? '').includes('text/html');
}

export type RoadblockRequest = {
  method: string;
  /** Path, under the mount point of the middleware. */
  path: string;
  /** Path and query string, under the mount point of the middleware. */
  url: string;
  /** Mount point of the middleware: Volto's `subpathPrefix`, if any. */
  baseUrl: string;
  headers: { accept?: string; cookie?: string };
};

/**
 * Return where to send an anonymous request for a page, or `undefined` to let
 * it through.
 */
export function redirectTarget(
  req: RoadblockRequest,
  settings: RoadblockSettings,
): string | undefined {
  if (req.method !== 'GET' && req.method !== 'HEAD') return undefined;
  if (!acceptsHtml(req.headers.accept)) return undefined;
  if (isAllowedPath(req.path, settings.allowedSegments)) return undefined;
  if (isTokenValid(getCookie(req.headers.cookie, settings.cookieName))) {
    return undefined;
  }
  const loginUrl = `${req.baseUrl}${settings.loginPath}`;
  return req.url === '/'
    ? loginUrl
    : `${loginUrl}?return_url=${encodeURIComponent(req.url)}`;
}
