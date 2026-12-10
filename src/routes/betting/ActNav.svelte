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
			href: 'betting/india/'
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
		gap: 0.5rem 1.5rem;
		max-width: 72rem;
		margin: 0 auto;
		padding: 0.9rem clamp(1.25rem, 4vw, 2.5rem) 0;
	}
	.all {
		font-weight: 700;
		font-size: 0.8rem;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--accent);
		text-decoration: none;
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
		gap: 0.45rem;
		text-decoration: none;
		padding: 0.25rem 0.7rem 0.15rem 0.5rem;
		border: 1px solid var(--rule);
		border-radius: 2px;
		background: var(--card);
	}
	li a[aria-current='page'] {
		border-color: var(--accent);
		background: var(--accent);
		color: var(--card);
	}
	li a[aria-current='page'] small {
		color: color-mix(in oklab, var(--card) 80%, transparent);
	}
	.n {
		font-size: 1.5rem;
	}
	.l {
		display: flex;
		flex-direction: column;
		font-weight: 600;
		font-size: 0.95rem;
		line-height: 1.05;
	}
	small {
		font-weight: 400;
		font-size: 0.75rem;
		color: var(--ink-3);
	}
</style>
