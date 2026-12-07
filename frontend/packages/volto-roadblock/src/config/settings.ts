import type { ConfigType } from '@plone/registry';
import { defaultSettings } from '../roadblock';

declare const __SERVER__: boolean;
declare function require(id: string): {
  default: () => unknown;
};

export default function install(config: ConfigType) {
  // Projects may override any of these after this add-on is loaded.
  config.settings.roadblock = { ...defaultSettings };

  if (__SERVER__) {
    const roadblockMiddleware =
      require('../express-middleware/roadblock').default;
    // The roadblock runs first, before Volto proxies images and files.
    config.settings.expressMiddleware = [
      roadblockMiddleware(),
      ...((config.settings.expressMiddleware as unknown[]) || []),
    ];
  }

  return config;
}
