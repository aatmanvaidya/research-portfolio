<!-- Opening of a story page: kicker, headline, dek, byline and badges, with optional art. -->
<script lang="ts">
	import type { Snippet } from 'svelte';
	import Users from '@lucide/svelte/icons/users';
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
		stamps?: { text: string; tone?: 'accent' | 'ink' | 'neel' | 'mehendi' | 'award' }[];
		art?: Snippet;
	} = $props();
</script>

<header class="story-head" class:has-art={!!art}>
	<div class="words">
		<p class="kicker">{kicker}</p>
		<h1>{title}</h1>
		<p class="dek">{dek}</p>
		<p class="byline ui"><Users class="icon" aria-hidden="true" />{byline}</p>
		{#if stamps.length}
			<div class="stamps">
				{#each stamps as s (s.text)}
					<Stamp tone={s.tone}>{s.text}</Stamp>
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
		padding: clamp(1.75rem, 5vw, 3.75rem) clamp(1.25rem, 4vw, 2.5rem) 1.5rem;
		display: grid;
		gap: 2rem;
		align-items: center;
	}
	@media (min-width: 62rem) {
		.has-art {
			grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr);
		}
	}
	h1 {
		font-size: clamp(2.1rem, 4.8vw, 3.5rem);
		font-weight: 800;
		line-height: 1.05;
		letter-spacing: -0.025em;
		margin: 0.5rem 0 1rem;
	}
	.dek {
		font-size: clamp(1.1rem, 1.6vw, 1.25rem);
		line-height: 1.55;
		color: var(--ink-2);
		max-width: 38rem;
	}
	.byline {
		display: flex;
		align-items: center;
		gap: 0.5em;
		font-size: 0.92rem;
		font-weight: 550;
		color: var(--ink-2);
		max-width: 38rem;
		margin-bottom: 0.4rem;
	}
	.stamps {
		display: flex;
		flex-wrap: wrap;
		gap: 0.5rem;
		margin-top: 0.8rem;
	}
</style>
