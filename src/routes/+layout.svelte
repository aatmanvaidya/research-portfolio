<script lang="ts">
	import '@fontsource/rozha-one/400.css';
	import '@fontsource/martel/300.css';
	import '@fontsource/martel/400.css';
	import '@fontsource/martel/600.css';
	import '@fontsource/khand/400.css';
	import '@fontsource/khand/500.css';
	import '@fontsource/khand/600.css';
	import '@fontsource/khand/700.css';
	import '@fontsource/teko/400.css';
	import '@fontsource/teko/500.css';
	import '@fontsource/kalam/400.css';
	import '#lib/styles/global.css';

	import { media } from '#lib/paths.ts';
	import Lightbox from '#lib/components/Lightbox.svelte';
	import SiteFooter from '#lib/components/SiteFooter.svelte';
	import SiteHeader from '#lib/components/SiteHeader.svelte';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();
</script>

<svelte:head>
	<link rel="icon" href={media('favicon.svg')} type="image/svg+xml" />
	<meta name="theme-color" content="#f3eada" />
	<meta name="author" content="Aatman Vaidya" />
</svelte:head>

<!-- Filters shared by every page: rough stamp ink and a hand-drawn wobble for sketches. -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
	<defs>
		<filter id="stamp-ink" x="-5%" y="-10%" width="110%" height="120%">
			<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4" result="n" />
			<feColorMatrix
				in="n"
				type="matrix"
				values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -3.2 0 0 0 2.45"
				result="holes"
			/>
			<feComposite in="SourceGraphic" in2="holes" operator="in" />
		</filter>
		<filter id="wobble">
			<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="2" />
			<feDisplacementMap in="SourceGraphic" scale="3.2" />
		</filter>
	</defs>
</svg>

<a class="skip ui" href="#main">Skip to content</a>
<SiteHeader />
<main id="main">
	{@render children()}
</main>
<SiteFooter />
<Lightbox />

<style>
	.skip {
		position: absolute;
		left: -999px;
		top: 0.5rem;
		background: var(--ink);
		color: var(--paper);
		padding: 0.4rem 0.8rem;
		z-index: 50;
	}
	.skip:focus {
		left: 0.5rem;
	}
</style>
