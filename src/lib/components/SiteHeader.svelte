<script lang="ts">
	import { link } from '#lib/paths.ts';
	import { page } from '$app/state';
	import { person } from '#lib/site.ts';

	const nav = [
		{ href: '/betting/', label: 'Betting', theme: 't-betting' },
		{ href: '/information-seeking/', label: 'Search & AI', theme: 't-info' },
		{ href: '/ai-safety/', label: 'Health & AI', theme: 't-health' },
		{ href: '/tools/', label: 'Tools', theme: 't-tools' }
	] as const;

	const here = $derived(page.url.pathname);
</script>

<header class="site no-print">
	<a class="mark" href={link('/')} aria-label="{person.name}, home">
		<span class="display">Aatman Vaidya</span>
		<span class="ui sub">research portfolio</span>
	</a>
	<nav aria-label="Research directions">
		{#each nav as n (n.href)}
			<a
				class={n.theme}
				href={link(n.href)}
				aria-current={here.includes(n.href) ? 'page' : undefined}
			>
				{n.label}
			</a>
		{/each}
		<a class="cv" href={person.links.cv}>CV</a>
	</nav>
</header>

<style>
	.site {
		display: flex;
		align-items: center;
		justify-content: space-between;
		gap: 1rem 2rem;
		flex-wrap: wrap;
		padding: 0.9rem clamp(1.25rem, 4vw, 2.5rem) 0.7rem;
		border-bottom: 1px solid var(--rule);
		position: relative;
		z-index: 5;
	}
	.mark {
		display: flex;
		align-items: baseline;
		gap: 0.6rem;
		text-decoration: none;
		color: var(--ink);
	}
	.mark .display {
		font-size: 1.45rem;
		line-height: 1;
	}
	.sub {
		font-size: 0.8rem;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	nav {
		display: flex;
		flex-wrap: wrap;
		gap: 0.2rem 1.3rem;
		font-family: var(--f-ui);
		font-weight: 600;
		font-size: 0.98rem;
		letter-spacing: 0.04em;
	}
	nav a {
		text-decoration: none;
		color: var(--ink-2);
		padding: 0.15rem 0;
		border-bottom: 2.5px solid transparent;
	}
	nav a:hover {
		color: var(--accent);
	}
	nav a[aria-current='page'] {
		color: var(--ink);
		border-bottom-color: var(--accent);
	}
	.cv {
		color: var(--ink);
	}
	@media (max-width: 34rem) {
		.sub {
			display: none;
		}
	}
</style>
