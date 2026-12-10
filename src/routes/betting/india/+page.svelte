<!--
	Act one: the India story. The body is the standalone betting-apps blog, ported as is: its markup
	(story.html), styles scoped under .india (story.css) and chart code (story.js). See AGENTS.md before
	editing; the three files belong together.
-->
<script lang="ts">
	import '@fontsource/kalam/700.css';
	import '@fontsource/teko/600.css';
	import '@fontsource/teko/700.css';
	import './story.css';

	import PaperBox from '#lib/components/PaperBox.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import DER from '#lib/data/india_derived.json';
	import IG from '#lib/data/india_ig.json';
	import MAN from '#lib/data/india_manifest.json';
	import { link, media } from '#lib/paths.ts';
	import { publications, stories } from '#lib/site.ts';
	import { onMount } from 'svelte';
	import ActNav from '../ActNav.svelte';
	import story from './story.html?raw';
	import { mount } from './story.js';

	const pub = publications.find((p) => p.story === 'betting/india/')!;
	const A = media('media/india/');
	const esc = (t: string) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
	const nextActs =
		'<div class="next-acts">' +
		(['europe', 'tv'] as const)
			.map((k) => {
				const s = stories[k];
				return `<a href="${link(s.slug)}"><span class="n">${esc(s.kicker)}</span><b>${esc(s.title)}</b><span>${esc(s.claim)}</span></a>`;
			})
			.join('') +
		'</div>';
	const body = story
		.replaceAll('%A%', A)
		.replaceAll('%PAPER%', pub.href ?? '')
		.replace('%NEXT_ACTS%', nextActs);

	onMount(() => mount({ MAN, IG, DER, A: media('media/india/') }));
</script>

<svelte:head>
	<title>Win guaranteed. Withdrawal pending. · Betting apps in India · Aatman Vaidya</title>
	<meta
		name="description"
		content="How betting apps recruit Indians through Facebook and Instagram ads, and what users report after they sign up. A data story from 10,526 ads, 2,695 Instagram posts and 3.3 lakh one-star reviews."
	/>
</svelte:head>

<div class="t-betting">
	<ActNav current="india" />
</div>

<div class="india">
	<!-- eslint-disable-next-line svelte/no-at-html-tags -- trusted, local markup ported from the blog -->
	{@html body}
</div>

<div class="t-betting end">
	<StoryEnd next={['europe', 'tv', 'info']}>
		<PaperBox
			{pub}
			note="This story is a reading of the paper for a general audience; every figure in it comes from the paper or its replication data."
		/>
	</StoryEnd>
</div>

<style>
	.end {
		margin-top: 2rem;
	}
</style>
