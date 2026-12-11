// SvelteKit 3 types asset() and resolve() against the files and routes that exist. These wrappers
// take plain strings ("media/tv/x.webp", "betting/europe/") for paths built at runtime.
import { asset, resolve } from '$app/paths';

const strip = (p: string) => p.replace(/^\//, '');

/** URL of a file in static/, e.g. media('media/tv/frame.webp'). */
export const media = (p: string): string => (asset as (p: string) => string)(strip(p));

/**
 * URL of a page, e.g. link('betting/europe/') or link('tools/#uli'). Static HTML pages in static/
 * (the India act, a copy of the published blog) are files, so they go through asset().
 */
export const link = (p: string): string =>
	p === '/' || p === ''
		? resolve('/')
		: p.endsWith('.html')
			? media(p)
			: (resolve as (p: string) => string)(strip(p));
