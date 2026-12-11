<!-- "Read the paper" box with venue, status and a plain citation. -->
<script lang="ts">
	import FileText from '@lucide/svelte/icons/file-text';
	import { statusLabel, type Pub } from '#lib/site.ts';
	import Stamp from './Stamp.svelte';

	let { pub, note = '' }: { pub: Pub; note?: string } = $props();
</script>

<div class="paperbox card">
	<p class="kicker"><FileText class="icon" aria-hidden="true" /> The paper</p>
	<p class="title">{pub.title}</p>
	<p class="ui authors">{pub.authors}</p>
	<p class="ui venue">
		<span>{pub.venue}</span>
		{#if pub.award}<Stamp tone="award">{pub.award}</Stamp>{/if}
		{#if pub.status !== 'published'}<Stamp tone="ink">{statusLabel[pub.status]}</Stamp>{/if}
	</p>
	{#if note}<p class="small muted">{note}</p>{/if}
	{#if pub.href}<a class="btn" href={pub.href}>
			<FileText class="icon" aria-hidden="true" />Read the paper
		</a>{/if}
</div>

<style>
	.paperbox {
		padding: 1.15rem 1.3rem 1.1rem;
		border-left: 4px solid var(--accent);
	}
	.kicker {
		display: flex;
		align-items: center;
		gap: 0.4em;
		margin: 0;
	}
	.title {
		font-family: var(--f-head);
		font-weight: 750;
		font-size: 1.25rem;
		line-height: 1.25;
		margin: 0.45rem 0 0.4rem;
	}
	.authors {
		font-size: 0.92rem;
		color: var(--ink-2);
		margin: 0 0 0.35rem;
	}
	.venue {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.6rem;
		font-weight: 650;
		font-size: 0.95rem;
	}
</style>
