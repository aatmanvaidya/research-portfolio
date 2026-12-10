import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

// The site is served from https://aatmanvaidya.github.io/research-portfolio/ on GitHub Pages,
// so production builds live under /research-portfolio. `pnpm dev` serves from the root.
// Override with BASE_PATH='' (e.g. for a custom domain) or BASE_PATH=/something-else.
const dev = process.argv.includes('dev');
const base = (process.env.BASE_PATH ?? (dev ? '' : '/research-portfolio')) as '' | `/${string}`;

export default defineConfig({
	plugins: [
		sveltekit({
			compilerOptions: {
				// Force runes mode for the project, except for libraries. Can be removed in svelte 6.
				runes: ({ filename }) =>
					filename.split(/[/\\]/).includes('node_modules') ? undefined : true
			},
			// 404.html is what GitHub Pages serves for unknown paths.
			adapter: adapter({ pages: 'build', assets: 'build', fallback: '404.html', strict: true }),
			paths: { base, relative: true },
			prerender: {
				entries: ['*'],
				handleHttpError: ({ path, message }) => {
					// External PDFs and papers are linked absolutely; anything else missing is a real error.
					if (path.endsWith('.pdf')) return;
					throw new Error(message);
				}
			}
		})
	]
});
