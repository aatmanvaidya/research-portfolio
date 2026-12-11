<!-- End of a story: paper link and citation, then pointers to related stories. -->
<script lang="ts">
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import { link } from '#lib/paths.ts';
	import { stories, type Story, type StoryKey } from '#lib/site.ts';
	import type { Snippet } from 'svelte';
	import Stitch from './Stitch.svelte';

	let { next = [], children }: { next?: StoryKey[]; children?: Snippet } = $props();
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
					<span class="t">{s.title}</span>
					<span class="c">{s.claim}</span>
					<span class="go ui">Read <ArrowRight class="icon" aria-hidden="true" /></span>
				</a>
			{/each}
		</div>
	{/if}
</section>

<style>
	.story-end {
		max-width: 64rem;
		margin: 3rem auto 0;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.paper {
		max-width: 40rem;
		margin: 0 auto;
		display: grid;
		gap: 1rem;
	}
	.next {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr));
		gap: 1rem;
	}
	.next a {
		display: flex;
		flex-direction: column;
		gap: 0.4rem;
		padding: 1rem 1.1rem;
		text-decoration: none;
		border-top: 4px solid var(--accent);
		transition: transform 0.15s;
	}
	.next a:hover {
		transform: translateY(-2px);
		color: inherit;
	}
	.t {
		font-family: var(--f-head);
		font-weight: 750;
		font-size: 1.15rem;
		line-height: 1.2;
	}
	.c {
		font-size: 0.92rem;
		line-height: 1.5;
		color: var(--ink-2);
	}
	.go {
		margin-top: auto;
		display: inline-flex;
		align-items: center;
		gap: 0.3em;
		font-size: 0.85rem;
		font-weight: 700;
		color: var(--accent-text);
	}
</style>
