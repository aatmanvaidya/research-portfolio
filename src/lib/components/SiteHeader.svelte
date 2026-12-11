<script lang="ts">
	import { page } from '$app/state';
	import ArrowLeft from '@lucide/svelte/icons/arrow-left';
	import FileText from '@lucide/svelte/icons/file-text';
	import { link } from '#lib/paths.ts';
	import { person } from '#lib/site.ts';
	import BrandIcon from './BrandIcon.svelte';

	const nav = [
		{ href: '#harm', label: 'Platforms & harm' },
		{ href: '#safety', label: 'Human–AI safety' },
		{ href: '#tools', label: 'Tools' },
		{ href: '#pubs', label: 'Publications' }
	];

	const homeHref = $derived(link('/'));
	const isHome = $derived(
		page.url.pathname === homeHref ||
			page.url.pathname === homeHref.replace(/\/$/, '') ||
			page.url.pathname === '/'
	);
</script>

<header class="site no-print">
	<a class="mark" href={homeHref}>
		<span class="name">{person.name}</span>
		<span class="sub">Research portfolio</span>
	</a>
	<nav aria-label="Site">
		{#if !isHome}
			<a class="back" href={homeHref} aria-label="All projects">
				<ArrowLeft class="icon" aria-hidden="true" /><span>All projects</span>
			</a>
		{/if}
		<span class="dirs">
			{#each nav as n (n.href)}
				<a href={homeHref + n.href}>{n.label}</a>
			{/each}
		</span>
		<span class="ext">
			<a href={person.links.cv} title="CV (PDF)">
				<FileText class="icon" aria-hidden="true" /><span>CV</span>
			</a>
			<a href={person.links.scholar} title="Google Scholar">
				<BrandIcon name="scholar" /><span class="lbl">Scholar</span>
			</a>
			<a href={person.links.github} title="GitHub">
				<BrandIcon name="github" /><span class="lbl">GitHub</span>
			</a>
		</span>
	</nav>
</header>

<style>
	.site {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 0.5rem 1.25rem;
		flex-wrap: nowrap;
		max-width: calc(var(--site-max) + 2 * var(--site-gutter));
		margin: 0 auto;
		padding: 0.95rem var(--site-gutter);
		font-family: var(--f-ui);
	}
	.mark {
		display: inline-flex;
		align-items: baseline;
		gap: 0.55rem;
		text-decoration: none;
		color: var(--ink);
		white-space: nowrap;
		flex: none;
	}
	.name {
		font-weight: 800;
		font-size: 1.1rem;
		letter-spacing: -0.01em;
	}
	.sub {
		font-size: 0.84rem;
		color: var(--ink-3);
	}
	nav {
		display: flex;
		align-items: center;
		gap: 0.4rem 1.15rem;
		font-size: 0.87rem;
		font-weight: 600;
		min-width: 0;
	}
	nav a {
		display: inline-flex;
		align-items: center;
		gap: 0.32em;
		text-decoration: none;
		color: var(--ink-2);
		white-space: nowrap;
	}
	nav a:hover {
		color: var(--ink);
	}
	.back {
		display: none;
		color: var(--accent-text);
		font-weight: 700;
	}
	.dirs,
	.ext {
		display: flex;
		align-items: center;
		gap: 0.25rem 0.9rem;
	}
	.ext a {
		color: var(--ink);
	}
	@media (max-width: 64rem) {
		.sub {
			display: none;
		}
	}
	@media (max-width: 54rem) {
		.dirs {
			display: none;
		}
		.back {
			display: inline-flex;
		}
	}
	@media (max-width: 34rem) {
		.lbl {
			display: none;
		}
		nav {
			gap: 0.35rem 0.75rem;
		}
		.ext {
			gap: 0.25rem 0.65rem;
		}
	}
	@media (max-width: 23rem) {
		.site {
			gap: 0.3rem;
			padding-inline: 0.9rem;
		}
		.name {
			font-size: 0.95rem;
		}
		.back span {
			display: none;
		}
		nav {
			gap: 0.4rem;
		}
		.ext {
			gap: 0.5rem;
		}
	}
</style>
