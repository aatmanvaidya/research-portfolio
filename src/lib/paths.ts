// SvelteKit 3 types asset() and resolve() against the files and routes that exist. These wrappers
// take plain strings ("media/tv/x.webp", "betting/india/") for paths built at runtime.
import { asset, resolve } from '$app/paths';

const strip = (p: string) => p.replace(/^\//, '');

/** URL of a file in static/, e.g. media('media/tv/frame.webp'). */
export const media = (p: string): string => (asset as (p: string) => string)(strip(p));

/** URL of a page, e.g. link('betting/india/') or link('tools/#uli'). */
export const link = (p: string): string =>
	p === '/' || p === '' ? resolve('/') : (resolve as (p: string) => string)(strip(p));
