<script lang="ts">
	import type { Component } from 'svelte';
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import Dices from '@lucide/svelte/icons/dices';
	import EyeOff from '@lucide/svelte/icons/eye-off';
	import FileText from '@lucide/svelte/icons/file-text';
	import HeartPulse from '@lucide/svelte/icons/heart-pulse';
	import Languages from '@lucide/svelte/icons/languages';
	import Megaphone from '@lucide/svelte/icons/megaphone';
	import MessageSquareWarning from '@lucide/svelte/icons/message-square-warning';
	import ScanSearch from '@lucide/svelte/icons/scan-search';
	import Search from '@lucide/svelte/icons/search';
	import ShieldCheck from '@lucide/svelte/icons/shield-check';
	import Smartphone from '@lucide/svelte/icons/smartphone';
	import Tags from '@lucide/svelte/icons/tags';
	import Tv from '@lucide/svelte/icons/tv';
	import Wrench from '@lucide/svelte/icons/wrench';
	import Bot from '@lucide/svelte/icons/bot';
	import Radar from '@lucide/svelte/icons/radar';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import { link, media } from '#lib/paths.ts';
	import { coverage, directions, person } from '#lib/site.ts';

	const icons: Record<string, Component> = {
		betting: Dices,
		india: Smartphone,
		europe: Megaphone,
		tv: Tv,
		uliDataset: Tags,
		health: HeartPulse,
		info: Search,
		benchmark: ShieldCheck,
		uli: EyeOff,
		feluda: ScanSearch,
		tipline: MessageSquareWarning
	};
	const dirIcons: Record<string, Component> = { harm: Radar, safety: Bot, tools: Wrench };
	const sub: Record<string, string> = { india: 'India', europe: 'EU & UK', tv: 'US' };
</script>

<svelte:head>
	<title>Aatman Vaidya · Research portfolio</title>
	<meta
		name="description"
		content="Research by Aatman Vaidya on how online platforms and AI chatbots mediate harm: gambling ads in India, Europe and on US television, gendered abuse, health questions to chatbots, search and AI, and tools against online harms."
	/>
</svelte:head>

<section class="intro">
	<h1>{person.name}</h1>
	<p class="lead">
		I study how online platforms and AI chatbots mediate harm. I combine large-scale data-driven
		methods with human-centred studies to analyse how harms, from online abuse to AI-mediated risks,
		are perpetuated and experienced by people.
	</p>
	<p class="how">
		This portfolio shows that work in detail. Each project below opens into a data story with its
		figures, examples and methods.
	</p>
	<p class="links ui">
		<a href={person.links.cv}><FileText class="icon" aria-hidden="true" />CV</a>
		<a href={person.links.scholar}><BrandIcon name="scholar" />Google Scholar</a>
		<a href={person.links.github}><BrandIcon name="github" />GitHub</a>
	</p>
</section>

<section class="matrix" aria-label="Research directions">
	{#each directions as d, i (d.id)}
		{@const DIcon = dirIcons[d.id]}
		<article class="dir {d.theme}" id={d.id}>
			<header>
				<span class="n ui"><DIcon class="icon" aria-hidden="true" />0{i + 1}</span>
				<h2>{d.title}</h2>
				<p>{d.blurb}</p>
			</header>
			<ul>
				{#each d.entries as e (e.key)}
					{@const EIcon = icons[e.key] ?? Languages}
					<li class:sub={e.sub}>
						<a href={link(e.href)}>
							<span class="t">
								<EIcon class="icon" aria-hidden="true" />
								<span>
									{#if e.sub}<span class="place ui">{sub[e.key]}</span>{/if}{e.title}
								</span>
							</span>
							<span class="c">{e.claim}</span>
							<span class="meta ui">
								<span class="venue">{e.venue}</span>
								{#if e.award}<Stamp tone="award" size="sm">{e.award}</Stamp>{/if}
								<ArrowRight class="icon go" aria-hidden="true" />
							</span>
						</a>
					</li>
				{/each}
			</ul>
		</article>
	{/each}
</section>

<section class="coverage" aria-labelledby="cov-h">
	<div class="inner">
		<h2 id="cov-h" class="ui">Work mentions and media coverage</h2>
		<p>My work has been covered by:</p>
		<ul>
			{#each coverage as c (c.href)}
				<li>
					<a href={c.href} title="{c.outlet}: {c.title} ({c.date})">
						<img src={media(c.logo)} alt={c.outlet} height="28" />
						<span class="ct">{c.title}</span>
						<span class="cd ui">{c.date}</span>
					</a>
				</li>
			{/each}
		</ul>
	</div>
</section>

<style>
	.intro {
		max-width: 76rem;
		margin: 0 auto;
		padding: clamp(1.5rem, 5vw, 3.5rem) clamp(1.25rem, 4vw, 2.5rem) 1.5rem;
	}
	h1 {
		font-size: clamp(2.2rem, 5vw, 3.4rem);
		font-weight: 800;
		letter-spacing: -0.03em;
		margin-bottom: 0.9rem;
	}
	.lead {
		font-size: clamp(1.15rem, 2vw, 1.4rem);
		line-height: 1.5;
		max-width: 46rem;
		margin-bottom: 0.7rem;
	}
	.how {
		color: var(--ink-2);
		max-width: 46rem;
	}
	.links {
		display: flex;
		flex-wrap: wrap;
		gap: 0.6rem;
		margin: 1.2rem 0 0;
	}
	.links a {
		display: inline-flex;
		align-items: center;
		gap: 0.45em;
		font-weight: 650;
		font-size: 0.95rem;
		text-decoration: none;
		padding: 0.45em 0.9em;
		border: 1px solid var(--rule);
		border-radius: 999px;
	}
	.links a:hover {
		border-color: var(--ink);
		color: var(--ink);
	}

	.matrix {
		max-width: 71rem;
		width: calc(100% - 2 * clamp(1.25rem, 4vw, 2.5rem));
		margin: 1rem auto 0;
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		border: 1px solid var(--rule);
		border-radius: 12px;
		background: var(--rule);
		gap: 1px;
		overflow: hidden;
	}
	@media (max-width: 60rem) {
		.matrix {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.dir {
		background: var(--bg);
		padding: 1.4rem 1.3rem 1rem;
		scroll-margin-top: 1rem;
	}
	.dir header {
		border-bottom: 1px solid var(--rule-2);
		padding-bottom: 1rem;
		margin-bottom: 0.4rem;
	}
	.n {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
		font-weight: 800;
		font-size: 0.85rem;
		color: var(--accent);
		letter-spacing: 0.04em;
	}
	.dir h2 {
		font-size: 1.35rem;
		font-weight: 800;
		margin: 0.4rem 0 0.5rem;
	}
	.dir header p {
		font-size: 0.95rem;
		line-height: 1.5;
		color: var(--ink-2);
		margin: 0;
	}
	ul {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	li a {
		display: flex;
		flex-direction: column;
		gap: 0.3rem;
		padding: 0.85rem 0.6rem;
		margin: 0 -0.6rem;
		border-radius: 8px;
		text-decoration: none;
	}
	li a:hover {
		background: var(--accent-soft);
		color: inherit;
	}
	li + li:not(.sub) {
		border-top: 1px solid var(--rule-2);
	}
	li.sub a {
		margin-left: 0.55rem;
		padding-left: 1.1rem;
		border-left: 2px solid color-mix(in oklab, var(--accent) 45%, white);
		border-radius: 0 8px 8px 0;
		padding-top: 0.55rem;
		padding-bottom: 0.55rem;
	}
	.t {
		display: flex;
		gap: 0.5rem;
		align-items: baseline;
		font-family: var(--f-head);
		font-weight: 750;
		font-size: 1.02rem;
		line-height: 1.3;
	}
	.t :global(.icon) {
		color: var(--accent);
		transform: translateY(0.12em);
	}
	.sub .t {
		font-size: 0.95rem;
	}
	.place {
		display: inline-block;
		font-size: 0.68rem;
		font-weight: 800;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--accent-text);
		margin-right: 0.45em;
		transform: translateY(-0.1em);
	}
	.c {
		font-size: 0.9rem;
		line-height: 1.5;
		color: var(--ink-2);
		padding-left: 1.5rem;
	}
	.meta {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.4rem 0.6rem;
		padding-left: 1.5rem;
		font-size: 0.8rem;
		font-weight: 600;
		color: var(--ink-3);
	}
	.meta :global(.go) {
		margin-left: auto;
		color: var(--accent);
		opacity: 0;
		transition: opacity 0.15s;
	}
	li a:hover .meta :global(.go) {
		opacity: 1;
	}

	.coverage {
		margin-top: 3rem;
		background: var(--paper-2);
		border-top: 1px solid var(--rule-2);
		border-bottom: 1px solid var(--rule-2);
	}
	.coverage .inner {
		max-width: 76rem;
		margin: 0 auto;
		padding: 1.8rem clamp(1.25rem, 4vw, 2.5rem) 2rem;
	}
	.coverage h2 {
		font-size: 0.8rem;
		font-weight: 800;
		letter-spacing: 0.1em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin-bottom: 0.4rem;
	}
	.coverage p {
		margin: 0 0 1rem;
		color: var(--ink-2);
	}
	.coverage ul {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	@media (max-width: 48rem) {
		.coverage ul {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.coverage a {
		display: flex;
		flex-direction: column;
		gap: 0.55rem;
		height: 100%;
		padding: 1rem 1.1rem;
		background: var(--bg);
		border: 1px solid var(--rule-2);
		border-radius: 10px;
		text-decoration: none;
	}
	.coverage a:hover {
		border-color: var(--ink-3);
		color: inherit;
	}
	.coverage img {
		height: 28px;
		width: auto;
		max-width: 100%;
		object-fit: contain;
		object-position: left center;
	}
	.ct {
		font-size: 0.9rem;
		line-height: 1.45;
		color: var(--ink-2);
	}
	.cd {
		font-size: 0.78rem;
		font-weight: 650;
		color: var(--ink-3);
		margin-top: auto;
	}
</style>
