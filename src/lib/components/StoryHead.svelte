<!-- Opening of a story page: kicker, claim headline, dek, byline and status stamps. -->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import Stamp from './Stamp.svelte';

	let {
		kicker,
		title,
		dek,
		byline,
		stamps = [],
		art
	}: {
		kicker: string;
		title: string;
		dek: string;
		byline: string;
		stamps?: { text: string; tone?: 'accent' | 'ink' | 'neel' | 'mehendi' }[];
		art?: Snippet;
	} = $props();
</script>

<header class="story-head" class:has-art={!!art}>
	<div class="words">
		<p class="kicker">{kicker}</p>
		<h1 class="display">{title}</h1>
		<p class="dek">{dek}</p>
		<p class="byline ui">{byline}</p>
		{#if stamps.length}
			<div class="stamps">
				{#each stamps as s, i (s.text)}
					<Stamp tone={s.tone} tilt={i % 2 ? 3 : -4}>{s.text}</Stamp>
				{/each}
			</div>
		{/if}
	</div>
	{#if art}<div class="art">{@render art()}</div>{/if}
</header>

<style>
	.story-head {
		max-width: 72rem;
		margin: 0 auto;
		padding: clamp(2.5rem, 7vw, 5.5rem) clamp(1.25rem, 4vw, 2.5rem) 2.5rem;
		display: grid;
		gap: 2.5rem;
		align-items: center;
	}
	@media (min-width: 62rem) {
		.has-art {
			grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr);
		}
	}
	h1 {
		font-size: clamp(2.6rem, 6.2vw, 4.9rem);
		line-height: 1;
		margin: 0.5rem 0 1.2rem;
		letter-spacing: -0.01em;
	}
	.dek {
		font-size: clamp(1.12rem, 1.8vw, 1.32rem);
		line-height: 1.6;
		color: var(--ink-2);
		max-width: 38rem;
	}
	.byline {
		font-size: 1rem;
		font-weight: 500;
		letter-spacing: 0.03em;
		color: var(--ink-2);
		border-top: 1px solid var(--rule);
		padding-top: 0.7rem;
		max-width: 38rem;
	}
	.stamps {
		display: flex;
		flex-wrap: wrap;
		gap: 1rem;
		margin-top: 1.2rem;
	}
</style>
