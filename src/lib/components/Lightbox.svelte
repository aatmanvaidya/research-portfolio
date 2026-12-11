<script lang="ts">
	import { lightbox } from '#lib/lightbox.svelte.ts';

	let dialog: HTMLDialogElement;

	$effect(() => {
		if (lightbox.item && !dialog.open) dialog.showModal();
		if (!lightbox.item && dialog.open) dialog.close();
	});
</script>

<dialog
	bind:this={dialog}
	onclose={() => lightbox.close()}
	onclick={(e) => {
		if (e.target === dialog) lightbox.close();
	}}
	aria-label={lightbox.item?.alt ?? 'Image'}
>
	{#if lightbox.item}
		<figure>
			{#if lightbox.item.video}
				<!-- svelte-ignore a11y_media_has_caption -->
				<video src={lightbox.item.video} poster={lightbox.item.src} controls autoplay playsinline
				></video>
			{:else}
				<img src={lightbox.item.src} alt={lightbox.item.alt} />
			{/if}
			{#if lightbox.item.caption}<figcaption>{lightbox.item.caption}</figcaption>{/if}
		</figure>
		<button class="close" onclick={() => lightbox.close()} aria-label="Close">×</button>
	{/if}
</dialog>

<style>
	dialog {
		border: 0;
		padding: 0;
		background: transparent;
		max-width: min(92vw, 960px);
		max-height: 92vh;
		overflow: visible;
	}
	dialog::backdrop {
		background: rgb(15 18 22 / 0.85);
	}
	figure {
		margin: 0;
		background: var(--card);
		padding: 0.6rem 0.6rem 0.4rem;
		border-radius: 10px;
	}
	img,
	video {
		display: block;
		max-width: 100%;
		max-height: 78vh;
		width: auto;
		margin: 0 auto;
	}
	figcaption {
		font-family: var(--f-ui);
		font-size: 0.95rem;
		color: var(--ink-2);
		padding: 0.5rem 0.2rem 0.1rem;
		max-width: 60ch;
	}
	.close {
		position: absolute;
		top: -0.9rem;
		right: -0.9rem;
		width: 2.2rem;
		height: 2.2rem;
		border-radius: 50%;
		border: 0;
		background: var(--card);
		box-shadow: var(--shadow);
		font-size: 1.4rem;
		line-height: 1;
		cursor: pointer;
	}
</style>
