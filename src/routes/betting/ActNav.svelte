<!-- The three acts of the betting work, as a strip at the top of each act. -->
<script lang="ts">
	import { link } from '#lib/paths.ts';

	let { current }: { current: 'india' | 'europe' | 'tv' | 'all' } = $props();
	const acts = [
		{
			k: 'india',
			n: 1,
			label: 'India',
			sub: 'ads, Instagram, app reviews',
			href: 'betting/india/index.html'
		},
		{
			k: 'europe',
			n: 2,
			label: 'Europe & UK',
			sub: 'who Meta delivers to',
			href: 'betting/europe/'
		},
		{ k: 'tv', n: 3, label: 'US television', sub: 'odds on the news', href: 'betting/tv/' }
	] as const;
</script>

<nav class="acts no-print" aria-label="Betting and gambling: three acts">
	<a class="all ui" href={link('betting/')} aria-current={current === 'all' ? 'page' : undefined}>
		Betting & gambling
	</a>
	<ol>
		{#each acts as a (a.k)}
			<li>
				<a href={link(a.href)} aria-current={current === a.k ? 'page' : undefined}>
					<span class="num n">{a.n}</span>
					<span class="ui l">{a.label}<small>{a.sub}</small></span>
				</a>
			</li>
		{/each}
	</ol>
</nav>

<style>
	.acts {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.5rem 1.2rem;
		max-width: 72rem;
		margin: 0 auto;
		padding: 0.9rem clamp(1.25rem, 4vw, 2.5rem) 0;
	}
	.all {
		font-weight: 750;
		font-size: 0.75rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--accent-text);
		text-decoration: none;
	}
	.all[aria-current='page'] {
		text-decoration: underline;
		text-underline-offset: 0.3em;
	}
	ol {
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem;
		list-style: none;
		margin: 0;
		padding: 0;
	}
	li a {
		display: flex;
		align-items: center;
		gap: 0.5rem;
		text-decoration: none;
		padding: 0.3rem 0.8rem 0.3rem 0.35rem;
		border: 1px solid var(--rule);
		border-radius: 999px;
		background: var(--card);
		transition: border-color 0.15s;
	}
	li a:hover {
		border-color: var(--accent);
		color: inherit;
	}
	li a[aria-current='page'] {
		border-color: var(--accent);
		background: var(--accent-soft);
	}
	.n {
		display: grid;
		place-items: center;
		width: 1.6rem;
		height: 1.6rem;
		border-radius: 50%;
		background: var(--paper-2);
		font-size: 0.85rem;
		font-weight: 800;
	}
	li a[aria-current='page'] .n {
		background: var(--accent);
		color: white;
	}
	.l {
		display: flex;
		flex-direction: column;
		font-weight: 650;
		font-size: 0.88rem;
		line-height: 1.1;
	}
	small {
		font-weight: 400;
		font-size: 0.72rem;
		color: var(--ink-3);
	}
	@media (max-width: 40rem) {
		small {
			display: none;
		}
	}
</style>
