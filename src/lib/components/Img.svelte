<!-- An image that opens in the lightbox. `src` is a path under static/, e.g. /media/tv/x.webp -->
<script lang="ts">
	import { media } from '#lib/paths.ts';
	import { lightbox } from '#lib/lightbox.svelte.ts';

	let {
		src,
		alt,
		caption = '',
		zoom = true,
		eager = false,
		cls = '',
		width,
		height
	}: {
		src: string;
		alt: string;
		caption?: string;
		zoom?: boolean;
		eager?: boolean;
		cls?: string;
		width?: number;
		height?: number;
	} = $props();

	const url = $derived(media(src));
</script>

{#if zoom}
	<button
		class="zoom {cls}"
		onclick={() => lightbox.show({ src: url, alt, caption: caption || alt })}
	>
		<img
			src={url}
			{alt}
			loading={eager ? 'eager' : 'lazy'}
			fetchpriority={eager ? 'high' : 'auto'}
			decoding="async"
			{width}
			{height}
		/>
		<span class="sr-only">Enlarge image</span>
	</button>
{:else}
	<img
		class={cls}
		src={url}
		{alt}
		loading={eager ? 'eager' : 'lazy'}
		fetchpriority={eager ? 'high' : 'auto'}
		decoding="async"
		{width}
		{height}
	/>
{/if}

<style>
	.zoom {
		display: block;
		padding: 0;
		border: 0;
		background: none;
		cursor: zoom-in;
		width: 100%;
	}
	img {
		display: block;
		width: 100%;
		height: auto;
	}
</style>
