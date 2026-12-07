/**
 * Express middleware of the Volto server that sends anonymous visitors to the
 * login form. It is only loaded on the server.
 */
import config from '@plone/volto/registry';
import {
  asBool,
  defaultSettings,
  redirectTarget,
  type RoadblockRequest,
  type RoadblockSettings,
} from '../roadblock';

type Response = { redirect: (status: number, url: string) => void };
type Next = () => void;
type Middleware = ((
  req: RoadblockRequest,
  res: Response,
  next: Next,
) => void) & {
  id: string;
};

/** Return whether the roadblock is on, from the settings or the environment. */
export function isEnabled(settings: RoadblockSettings): boolean {
  return settings.enabled ?? asBool(process.env.ENABLE_ROADBLOCK);
}

export default function roadblockMiddleware(): Middleware {
  const middleware: Middleware = (req, res, next) => {
    const settings: RoadblockSettings = {
      ...defaultSettings,
      ...(config.settings.roadblock as Partial<RoadblockSettings> | undefined),
    };
    if (!isEnabled(settings)) return next();
    const target = redirectTarget(req, settings);
    if (!target) return next();
    res.redirect(302, target);
  };
  // Lets a project find this middleware in `config.settings.expressMiddleware`.
  middleware.id = 'roadblock';
  return middleware;
}
