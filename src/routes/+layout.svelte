<script lang="ts">
	import '@fontsource/atkinson-hyperlegible/400.css';
	import '@fontsource/atkinson-hyperlegible/400-italic.css';
	import '@fontsource/atkinson-hyperlegible/700.css';
	import '@fontsource-variable/noto-sans/wght.css';
	import '#lib/styles/global.css';

	import { afterNavigate } from '$app/navigation';
	import { tick } from 'svelte';
	import { media } from '#lib/paths.ts';
	import InkDefs from '#lib/components/InkDefs.svelte';
	import Lightbox from '#lib/components/Lightbox.svelte';
	import SiteHeader from '#lib/components/SiteHeader.svelte';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();

	function scrollToHash() {
		const hash = window.location.hash;
		if (!hash || hash.length < 2) return;
		const id = decodeURIComponent(hash.slice(1));
		const el = document.getElementById(id);
		if (el) el.scrollIntoView({ block: 'start' });
	}

	afterNavigate(async () => {
		if (!window.location.hash) return;
		await tick();
		scrollToHash();
		requestAnimationFrame(() => setTimeout(scrollToHash, 80));
	});
</script>

<svelte:head>
	<link rel="icon" href={media('favicon.svg')} type="image/svg+xml" />
	<meta name="theme-color" content="#f4f4f4" />
	<meta name="author" content="Aatman Vaidya" />
</svelte:head>

<InkDefs />
<a class="skip ui" href="#main">Skip to content</a>
<SiteHeader />
<main id="main">
	{@render children()}
</main>
<Lightbox />

<style>
	.skip {
		position: absolute;
		left: -999px;
		top: 0.5rem;
		background: var(--ink);
		color: var(--bg);
		padding: 0.4rem 0.8rem;
		z-index: 50;
	}
	.skip:focus {
		left: 0.5rem;
	}
	main {
		padding-bottom: 4rem;
	}
</style>
