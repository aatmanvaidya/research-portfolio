<!-- Opening of a story page: kicker, headline, dek, byline, badges and quick paper/code actions, with optional art. -->
<script lang="ts" module>
	export type StoryLink = {
		label: string;
		href: string;
		kind?: 'paper' | 'arxiv' | 'github' | 'data';
	};
</script>

<script lang="ts">
	import type { Snippet } from 'svelte';
	import Database from '@lucide/svelte/icons/database';
	import FileText from '@lucide/svelte/icons/file-text';
	import Users from '@lucide/svelte/icons/users';
	import BrandIcon from './BrandIcon.svelte';
	import Stamp from './Stamp.svelte';

	let {
		kicker,
		title,
		dek,
		byline,
		stamps = [],
		links = [],
		art
	}: {
		kicker: string;
		title: string;
		dek: string;
		byline: string;
		stamps?: { text: string; tone?: 'accent' | 'ink' | 'neel' | 'mehendi' | 'award' }[];
		links?: StoryLink[];
		art?: Snippet;
	} = $props();
</script>

<header class="story-head" class:has-art={!!art}>
	<div class="words">
		<p class="kicker">{kicker}</p>
		<h1>{title}</h1>
		<p class="dek">{dek}</p>
		<p class="byline ui"><Users class="icon" aria-hidden="true" /><span>{byline}</span></p>
		{#if stamps.length || links.length}
			<div class="meta-bar">
				{#if stamps.length}
					<div class="stamps">
						{#each stamps as s (s.text)}
							<Stamp tone={s.tone}>{s.text}</Stamp>
						{/each}
					</div>
				{/if}
				{#if links.length}
					<div class="actions">
						{#each links as l (l.href + l.label)}
							<a class="act-btn ui" href={l.href}>
								{#if l.kind === 'github'}
									<BrandIcon name="github" />
								{:else if l.kind === 'arxiv'}
									<BrandIcon name="arxiv" />
								{:else if l.kind === 'data'}
									<Database class="icon" aria-hidden="true" />
								{:else}
									<FileText class="icon" aria-hidden="true" />
								{/if}
								<span>{l.label}</span>
							</a>
						{/each}
					</div>
				{/if}
			</div>
		{/if}
	</div>
	{#if art}<div class="art">{@render art()}</div>{/if}
</header>

<style>
	.story-head {
		max-width: 72rem;
		margin: 0 auto;
		padding: clamp(1.75rem, 5vw, 3.5rem) clamp(1.25rem, 4vw, 2.5rem) 1.5rem;
		display: grid;
		gap: 2rem;
		align-items: center;
	}
	@media (min-width: 62rem) {
		.has-art {
			grid-template-columns: minmax(0, 1.12fr) minmax(0, 0.95fr);
		}
	}
	h1 {
		font-size: clamp(2.1rem, 4.7vw, 3.45rem);
		font-weight: 800;
		line-height: 1.06;
		letter-spacing: -0.025em;
		margin: 0.5rem 0 1rem;
	}
	.dek {
		font-size: clamp(1.1rem, 1.6vw, 1.24rem);
		line-height: 1.55;
		color: var(--ink-2);
		max-width: 38rem;
	}
	.byline {
		display: flex;
		align-items: baseline;
		gap: 0.5em;
		font-size: 0.92rem;
		font-weight: 550;
		color: var(--ink-2);
		max-width: 38rem;
		margin-bottom: 0.25rem;
	}
	.byline :global(.icon) {
		transform: translateY(0.15em);
	}
	.meta-bar {
		display: flex;
		flex-direction: column;
		gap: 0.65rem;
		margin-top: 0.75rem;
	}
	.stamps,
	.actions {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.45rem;
	}
	.act-btn {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
		font-weight: 700;
		font-size: 0.84rem;
		line-height: 1;
		text-decoration: none;
		padding: 0.48em 0.88em;
		border: 1.5px solid var(--ink);
		border-radius: 999px;
		background: var(--card);
		color: var(--ink);
		transition:
			background 0.15s,
			color 0.15s,
			transform 0.15s;
	}
	.act-btn:hover {
		background: var(--ink);
		color: var(--bg);
	}
</style>
