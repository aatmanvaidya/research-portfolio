<!--
	A grid of ads from the corpus. Pictures and clips open in the lightbox.
	Each card carries a short tag, the advertiser, where it ran, and an English line where the ad isn't.
-->
<script lang="ts" module>
	export type GalleryItem = {
		src: string;
		video?: string;
		alt: string;
		tag?: string;
		tagTone?: 'hot' | 'ink';
		who: string;
		meta: string;
		english?: string;
	};
</script>

<script lang="ts">
	import Play from '@lucide/svelte/icons/play';
	import Languages from '@lucide/svelte/icons/languages';
	import { lightbox } from '#lib/lightbox.svelte.ts';
	import { media } from '#lib/paths.ts';

	let { items, cols = 4 }: { items: GalleryItem[]; cols?: number } = $props();

	const open = (it: GalleryItem) =>
		lightbox.show({
			src: media(it.src),
			video: it.video ? media(it.video) : undefined,
			alt: it.alt,
			caption: [it.who, it.meta, it.english].filter(Boolean).join(' · ')
		});
</script>

<ul class="gallery" style:--cols={cols}>
	{#each items as it (it.src)}
		<li>
			<button class="pic" onclick={() => open(it)} aria-label="Enlarge: {it.alt}">
				<img src={media(it.src)} alt={it.alt} loading="lazy" decoding="async" />
				{#if it.video}<span class="play"><Play class="icon" aria-hidden="true" /></span>{/if}
			</button>
			<div class="head-line">
				{#if it.tag}<span class="tag ui {it.tagTone ?? 'hot'}">{it.tag}</span>{/if}
				<p class="who ui">{it.who}</p>
			</div>
			<p class="meta ui">{it.meta}</p>
			{#if it.english}
				<p class="en"><Languages class="icon" aria-hidden="true" />{it.english}</p>
			{/if}
		</li>
	{/each}
</ul>

<style>
	.gallery {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(var(--cols), minmax(0, 1fr));
		gap: 1.5rem 1rem;
	}
	@media (max-width: 52rem) {
		.gallery {
			grid-template-columns: repeat(2, minmax(0, 1fr));
		}
	}
	.pic {
		position: relative;
		display: block;
		width: 100%;
		padding: 0;
		border: 1px solid var(--rule);
		background: #16191e;
		border-radius: var(--radius);
		overflow: hidden;
		cursor: zoom-in;
		box-shadow: var(--shadow);
	}
	.pic img {
		display: block;
		width: 100%;
		aspect-ratio: 4 / 5;
		object-fit: contain;
		transition: transform 0.25s;
	}
	.pic:hover img {
		transform: scale(1.02);
	}
	.play {
		position: absolute;
		inset: 50% auto auto 50%;
		transform: translate(-50%, -50%);
		display: grid;
		place-items: center;
		width: 3rem;
		height: 3rem;
		border-radius: 50%;
		background: rgb(15 18 22 / 0.72);
		color: white;
		font-size: 1.3rem;
	}
	.head-line {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.35rem 0.45rem;
		margin: 0.55rem 0 0.15rem;
	}
	.tag {
		font-size: 0.68rem;
		font-weight: 800;
		letter-spacing: 0.04em;
		padding: 0.22em 0.55em;
		border-radius: 999px;
		color: white;
		line-height: 1.2;
	}
	.tag.hot {
		background: var(--hot);
	}
	.tag.ink {
		background: var(--ink);
	}
	.who {
		font-weight: 750;
		font-size: 0.9rem;
		margin: 0;
	}
	.meta {
		font-size: 0.8rem;
		color: var(--ink-3);
		margin: 0;
		line-height: 1.4;
	}
	.en {
		display: flex;
		gap: 0.4em;
		align-items: baseline;
		font-size: 0.85rem;
		line-height: 1.45;
		color: var(--ink-2);
		margin: 0.35rem 0 0;
	}
	.en :global(.icon) {
		flex: 0 0 auto;
		color: var(--ink-3);
		transform: translateY(0.12em);
	}
</style>
