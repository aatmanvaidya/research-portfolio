<script lang="ts">
	import FileText from '@lucide/svelte/icons/file-text';
	import { link } from '#lib/paths.ts';
	import { person } from '#lib/site.ts';
	import BrandIcon from './BrandIcon.svelte';

	const nav = [
		{ href: '#harm', label: 'Platforms and harm' },
		{ href: '#safety', label: 'Human–AI safety' },
		{ href: '#tools', label: 'Tools' },
		{ href: '#pubs', label: 'Publications' }
	];
</script>

<header class="site no-print">
	<a class="mark" href={link('/')}>
		<span class="name">{person.name}</span>
		<span class="sub">Research portfolio</span>
	</a>
	<nav aria-label="Site">
		<span class="dirs">
			{#each nav as n (n.href)}
				<a href={link('/') + n.href}>{n.label}</a>
			{/each}
		</span>
		<span class="ext">
			<a href={person.links.cv} title="CV (PDF)"><FileText class="icon" aria-hidden="true" />CV</a>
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
		gap: 0.6rem 2rem;
		flex-wrap: wrap;
		max-width: calc(var(--site-max) + 2 * var(--site-gutter));
		margin: 0 auto;
		padding: 1rem var(--site-gutter);
		font-family: var(--f-ui);
	}
	.mark {
		display: flex;
		align-items: baseline;
		gap: 0.6rem;
		text-decoration: none;
		color: var(--ink);
	}
	.name {
		font-weight: 800;
		font-size: 1.12rem;
		letter-spacing: -0.01em;
	}
	.sub {
		font-size: 0.85rem;
		color: var(--ink-3);
	}
	nav {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.4rem 1.6rem;
		font-size: 0.9rem;
		font-weight: 600;
	}
	nav a {
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
		text-decoration: none;
		color: var(--ink-2);
	}
	nav a:hover {
		color: var(--ink);
	}
	.dirs,
	.ext {
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 1.1rem;
	}
	.ext a {
		color: var(--ink);
	}
	@media (max-width: 52rem) {
		.dirs {
			display: none;
		}
	}
	@media (max-width: 26rem) {
		.lbl,
		.sub {
			display: none;
		}
	}
</style>
