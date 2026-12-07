import { describe, expect, it } from 'vitest';
import {
  acceptsHtml,
  asBool,
  defaultSettings,
  getCookie,
  isAllowedPath,
  isTokenValid,
  redirectTarget,
  type RoadblockRequest,
} from './roadblock';

const HTML = 'text/html,application/xhtml+xml,*/*;q=0.8';

/** Return an unsigned JSON Web Token expiring at `exp` (in seconds). */
function token(exp?: number): string {
  const payload = btoa(JSON.stringify(exp === undefined ? {} : { exp }))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/, '');
  return `header.${payload}.signature`;
}

function request(overrides: Partial<RoadblockRequest> = {}): RoadblockRequest {
  return {
    method: 'GET',
    path: '/a-page',
    url: '/a-page',
    baseUrl: '',
    headers: { accept: HTML },
    ...overrides,
  };
}

describe('asBool', () => {
  it.each([
    [undefined, false],
    ['', false],
    ['false', false],
    ['0', false],
    ['true', true],
    [' Yes ', true],
    ['on', true],
    ['1', true],
  ])('%s is %s', (value, expected) => {
    expect(asBool(value)).toBe(expected);
  });
});

describe('isAllowedPath', () => {
  const allowed = defaultSettings.allowedSegments;

  it.each(['/login', '/en/login', '/logout', '/passwordreset/a-token'])(
    'allows %s',
    (path) => {
      expect(isAllowedPath(path, allowed)).toBe(true);
    },
  );

  it.each(['/', '/a-page', '/login-help', '/news/logins'])(
    'blocks %s',
    (path) => {
      expect(isAllowedPath(path, allowed)).toBe(false);
    },
  );
});

describe('getCookie', () => {
  it('reads a cookie', () => {
    expect(getCookie('a=1; auth_token=xyz; b=2', 'auth_token')).toBe('xyz');
  });

  it('returns undefined without the cookie', () => {
    expect(getCookie('a=1; b=2', 'auth_token')).toBeUndefined();
    expect(getCookie(undefined, 'auth_token')).toBeUndefined();
  });
});

describe('isTokenValid', () => {
  const now = 1_000_000_000_000;

  it('accepts a token that has not expired', () => {
    expect(isTokenValid(token(now / 1000 + 60), now)).toBe(true);
  });

  it('accepts a token without an expiry', () => {
    expect(isTokenValid(token(), now)).toBe(true);
  });

  it('refuses an expired token', () => {
    expect(isTokenValid(token(now / 1000 - 60), now)).toBe(false);
  });

  it.each([undefined, '', 'garbage', 'a.!!!.c'])('refuses %s', (value) => {
    expect(isTokenValid(value, now)).toBe(false);
  });
});

describe('acceptsHtml', () => {
  it('is true for a browser navigation', () => {
    expect(acceptsHtml(HTML)).toBe(true);
  });

  it.each([undefined, '*/*', 'image/avif,image/webp,*/*', 'application/json'])(
    'is false for %s',
    (accept) => {
      expect(acceptsHtml(accept)).toBe(false);
    },
  );
});

describe('redirectTarget', () => {
  it('sends an anonymous visitor to the login form, and back', () => {
    expect(redirectTarget(request(), defaultSettings)).toBe(
      '/login?return_url=%2Fa-page',
    );
  });

  it('keeps the query string in the return URL', () => {
    const req = request({ url: '/search?SearchableText=plone' });
    expect(redirectTarget(req, defaultSettings)).toBe(
      '/login?return_url=%2Fsearch%3FSearchableText%3Dplone',
    );
  });

  it('sends a visitor of the site root to the login form', () => {
    const req = request({ path: '/', url: '/' });
    expect(redirectTarget(req, defaultSettings)).toBe('/login');
  });

  it('keeps the subpath prefix', () => {
    const req = request({ baseUrl: '/site' });
    expect(redirectTarget(req, defaultSettings)).toBe(
      '/site/login?return_url=%2Fa-page',
    );
  });

  it('lets the login form through', () => {
    const req = request({ path: '/login', url: '/login' });
    expect(redirectTarget(req, defaultSettings)).toBeUndefined();
  });

  it('lets requests that are not for a page through', () => {
    const req = request({ headers: { accept: 'image/webp,*/*' } });
    expect(redirectTarget(req, defaultSettings)).toBeUndefined();
  });

  it('lets a POST through', () => {
    const req = request({ method: 'POST' });
    expect(redirectTarget(req, defaultSettings)).toBeUndefined();
  });

  it('lets a logged-in visitor through', () => {
    const cookie = `auth_token=${token(Date.now() / 1000 + 60)}`;
    const req = request({ headers: { accept: HTML, cookie } });
    expect(redirectTarget(req, defaultSettings)).toBeUndefined();
  });

  it('sends a visitor with an expired token to the login form', () => {
    const cookie = `auth_token=${token(Date.now() / 1000 - 60)}`;
    const req = request({ headers: { accept: HTML, cookie } });
    expect(redirectTarget(req, defaultSettings)).toBe(
      '/login?return_url=%2Fa-page',
    );
  });
});
