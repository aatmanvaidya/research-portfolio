<!-- End of a story: paper link and citation, then pointers to the other directions. -->
<script lang="ts">
	import { link } from '#lib/paths.ts';
	import { stories, type Story } from '#lib/site.ts';
	import type { Snippet } from 'svelte';
	import Stitch from './Stitch.svelte';

	let { next = [], children }: { next?: (keyof typeof stories)[]; children?: Snippet } = $props();
	const items: Story[] = $derived(next.map((k) => stories[k]));
</script>

<section class="story-end">
	{#if children}
		<div class="paper">{@render children()}</div>
	{/if}
	{#if items.length}
		<Stitch label="Keep reading" />
		<div class="next">
			{#each items as s (s.slug)}
				<a class="card {s.theme}" href={link(s.slug)}>
					<span class="kicker">{s.kicker}</span>
					<span class="display t">{s.title}</span>
					<span class="c">{s.claim}</span>
				</a>
			{/each}
		</div>
	{/if}
</section>

<style>
	.story-end {
		max-width: 64rem;
		margin: 4rem auto 0;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.paper {
		max-width: 40rem;
		margin: 0 auto;
	}
	.next {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr));
		gap: 1.2rem;
	}
	.next a {
		display: flex;
		flex-direction: column;
		gap: 0.4rem;
		padding: 1.1rem 1.2rem 1rem;
		text-decoration: none;
		border-top: 5px solid var(--accent);
		transition: transform 0.15s;
	}
	.next a:hover {
		transform: translateY(-3px);
		color: inherit;
	}
	.t {
		font-size: 1.45rem;
		line-height: 1.1;
	}
	.c {
		font-size: 0.95rem;
		line-height: 1.55;
		color: var(--ink-2);
	}
</style>
