<script lang="ts">
	import type { Component } from 'svelte';
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import Bot from '@lucide/svelte/icons/bot';
	import Radar from '@lucide/svelte/icons/radar';
	import Wrench from '@lucide/svelte/icons/wrench';
	import Stamp from '#lib/components/Stamp.svelte';
	import { link, media } from '#lib/paths.ts';
	import { coverage, directions, person, publications } from '#lib/site.ts';
	import HomeArt from './HomeArt.svelte';
	import ProjectPreview from './ProjectPreview.svelte';

	const dirIcons: Record<string, Component> = { harm: Radar, safety: Bot, tools: Wrench };
	const pubGroups = [
		{
			label: 'Peer-reviewed publications',
			items: publications.filter(
				(p) =>
					p.status === 'published' &&
					!p.venue.startsWith('arXiv') &&
					!p.venue.startsWith('MLCommons')
			)
		},
		{
			label: 'Preprints and project reports',
			items: publications.filter(
				(p) =>
					p.status === 'published' &&
					(p.venue.startsWith('arXiv') || p.venue.startsWith('MLCommons'))
			)
		},
		{
			label: 'Manuscripts in progress',
			items: publications.filter((p) => p.status !== 'published')
		}
	];
	/** Authors with this site's author set in bold. */
	const me = 'Aatman Vaidya';
	const authorParts = (a: string) =>
		a.split(me).flatMap((part, i) => (i === 0 ? [part] : [me, part]));
</script>

<svelte:head>
	<title>Aatman Vaidya · Research portfolio</title>
	<meta
		name="description"
		content="Research by Aatman Vaidya on how online platforms and AI chatbots mediate harm: gambling ads in India, Europe and on US television, gendered abuse, health questions to chatbots, search and AI, and tools against online harms."
	/>
</svelte:head>

<div class="home">
	<section class="intro">
		<div class="words">
			<h1>{person.name}</h1>
			<p class="aim">
				I study how algorithmic systems shape people's everyday experiences and how their design
				decisions can produce or amplify harm.
			</p>
			<p class="lead">
				My work combines <strong>large-scale empirical audits</strong>, analysis of real-world user
				interactions, and community-informed research on
				<span class="highlight t-europe">online platforms</span>
				and <span class="highlight t-info">AI chatbots</span> to inform safer, more accountable systems.
			</p>
		</div>
		<div class="art"><HomeArt /></div>
	</section>

	<nav class="mobile-directions ui" aria-label="Browse research directions">
		<a href="#harm">Platforms &amp; harm</a><a href="#safety">Human–AI safety</a><a href="#tools">
			Tools
		</a>
	</nav>

	<section class="matrix" aria-label="Research directions">
		{#each directions as d, i (d.id)}
			{@const DIcon = dirIcons[d.id]}
			<article class="dir {d.theme}" id={d.id}>
				<header>
					<span class="n ui"><DIcon class="icon" aria-hidden="true" />0{i + 1}</span>
					<h2>{d.title}</h2>
					{#if d.id === 'harm'}
						<a class="series ui" href={link('betting/')}>
							Gambling research series <ArrowRight class="icon" aria-hidden="true" />
						</a>
					{/if}
				</header>
				<ul>
					{#each d.entries as e (e.key)}
						<li class={e.theme}>
							<a href={link(e.href)}>
								<ProjectPreview kind={e.key} />
								<div class="body">
									<span class="t">{e.title}</span>
									<span class="meta ui">
										<span class="venue">{e.venue}</span>
										{#if e.scale}<span class="scale">{e.scale}</span>{/if}
										{#if e.award}<Stamp tone="award" size="sm">{e.award}</Stamp>{/if}
									</span>
								</div>
								<ArrowRight class="icon go" aria-hidden="true" />
							</a>
						</li>
					{/each}
				</ul>
			</article>
		{/each}
	</section>

	<section class="band" aria-labelledby="cov-h">
		<h2 id="cov-h" class="label ui">Work mentions and media coverage</h2>
		<ul class="coverage">
			{#each coverage as c (c.href)}
				<li>
					<a href={c.href} title="{c.outlet}: {c.title} ({c.date})">
						{#if c.logo}
							<img src={media(c.logo)} alt={c.outlet} height="28" />
						{:else}
							<span class="wordmark ui">{c.outlet}</span>
						{/if}
						<span class="ct">{c.title}</span>
						<span class="cd ui">{c.date}</span>
					</a>
				</li>
			{/each}
		</ul>
	</section>

	<section class="band" id="pubs" aria-labelledby="pub-h">
		<h2 id="pub-h" class="label ui">Publications</h2>
		{#each pubGroups as group (group.label)}
			<h3 class="pub-group ui">{group.label}</h3>
			<ol class="pubs">
				{#each group.items as p (p.title)}
					<li>
						<p class="pt">
							{#if p.href}<a href={p.href}>{p.title}</a>{:else}{p.title}{/if}
						</p>
						<p class="pa">
							{#each authorParts(p.authors) as part, j (j)}
								{#if part === me}<strong>{part}</strong>{:else}{part}{/if}
							{/each}
						</p>
						<p class="pv ui">
							<span class="venue">{p.venue}</span>
							{#if p.award}<Stamp tone="award" size="sm">{p.award}</Stamp>{/if}
							{#if p.story}
								<a class="story" href={link(p.story)}>
									Data story <ArrowRight class="icon" aria-hidden="true" />
								</a>
							{/if}
						</p>
					</li>
				{/each}
			</ol>
		{/each}
		<p class="more ui">
			The full list is on <a href={person.links.scholar}>Google Scholar</a>.
		</p>
	</section>
</div>

<style>
	.mobile-directions {
		display: none;
	}
	@media (max-width: 54rem) {
		.mobile-directions {
			display: flex;
			flex-wrap: wrap;
			gap: 0.5rem;
			width: calc(100% - 2 * var(--site-gutter));
			margin: 0.2rem auto 0.8rem;
		}
		.mobile-directions a {
			font-size: 0.76rem;
			line-height: 1.1;
			font-weight: 700;
			padding: 0.35rem 0.5rem;
			border: 1px solid var(--rule);
			background: var(--card);
			border-radius: 4px;
			text-decoration: none;
		}
	}

	/* One content width and side margin for every block, shared with the header (global.css). */
	.intro,
	.matrix,
	.band {
		max-width: var(--site-max);
		width: calc(100% - 2 * var(--site-gutter));
		margin-inline: auto;
	}
	.intro {
		padding: 1.15rem 0 1rem;
		display: grid;
		grid-template-columns: minmax(0, 1fr) minmax(0, 20rem);
		gap: 2rem;
		align-items: center;
	}
	.art {
		width: 100%;
	}
	h1 {
		font-size: clamp(2rem, 4vw, 2.8rem);
		font-weight: 800;
		letter-spacing: -0.035em;
		margin: 0 0 0.45rem;
	}
	.aim {
		font-family: var(--f-head);
		font-size: clamp(1.12rem, 2vw, 1.4rem);
		font-weight: 680;
		line-height: 1.35;
		max-width: 43rem;
		margin: 0 0 0.65rem;
	}
	.lead {
		font-size: 1.05rem;
		line-height: 1.5;
		color: var(--ink-2);
		margin: 0;
		max-width: 45rem;
	}
	@media (max-width: 48rem) {
		.intro {
			grid-template-columns: 1fr;
			gap: 0.6rem;
		}
		.art {
			max-width: 17rem;
			justify-self: center;
		}
	}
	@media (max-width: 35rem) {
		.art {
			display: none;
		}
		.intro {
			padding-top: 0.65rem;
		}
		.lead {
			font-size: 1rem;
		}
		.aim {
			font-size: 1.1rem;
		}
	}
	.matrix {
		display: grid;
		gap: 1.6rem;
		margin-top: 0.8rem;
	}
	.dir {
		border-top: 2px solid var(--accent);
		padding-top: 0.6rem;
		scroll-margin-top: 1rem;
	}
	.dir header {
		display: flex;
		flex-wrap: wrap;
		align-items: baseline;
		gap: 0.4rem 0.65rem;
		margin-bottom: 0.65rem;
	}
	.n {
		display: inline-flex;
		align-items: center;
		gap: 0.3rem;
		font-weight: 800;
		font-size: 0.78rem;
		color: var(--accent-text);
	}
	.dir h2 {
		font-size: clamp(1.12rem, 2.1vw, 1.35rem);
		margin: 0;
		font-weight: 750;
	}
	.series {
		margin-left: auto;
		font-size: 0.8rem;
		font-weight: 700;
		color: var(--accent-text);
		text-decoration: none;
		display: inline-flex;
		align-items: center;
		gap: 0.25rem;
	}
	.series:hover {
		text-decoration: underline;
	}
	ul,
	ol {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.dir ul {
		display: grid;
		grid-template-columns: repeat(4, minmax(0, 1fr));
		gap: 0.8rem;
	}
	.dir li {
		min-width: 0;
	}
	.dir li a {
		position: relative;
		display: flex;
		flex-direction: column;
		height: 100%;
		gap: 0.6rem;
		padding: 0.45rem 0.45rem 0.7rem;
		background: var(--card);
		border: 1px solid var(--rule-2);
		border-radius: 7px;
		text-decoration: none;
		transition: border-color 0.15s;
	}
	.dir li a:hover,
	.dir li a:focus-visible {
		border-color: var(--accent);
		color: inherit;
	}
	.body {
		display: flex;
		flex-direction: column;
		gap: 0.35rem;
		min-width: 0;
		padding: 0 0.35rem;
	}
	.t {
		font-family: var(--f-head);
		font-size: 0.95rem;
		font-weight: 720;
		line-height: 1.3;
	}
	.meta {
		display: flex;
		flex-direction: column;
		align-items: flex-start;
		gap: 0.18rem;
		font-size: 0.75rem;
		line-height: 1.35;
		color: var(--ink-3);
	}
	.scale {
		color: var(--ink-2);
	}
	.dir li a :global(.go) {
		align-self: flex-end;
		margin-top: auto;
		margin-right: 0.2rem;
		color: var(--accent-text);
	}
	@media (max-width: 56rem) {
		.dir ul {
			grid-template-columns: repeat(2, minmax(0, 1fr));
		}
		.series {
			margin-left: 0;
		}
	}
	@media (max-width: 26rem) {
		.dir ul {
			gap: 0.45rem;
		}
		.dir li a {
			padding: 0.3rem 0.3rem 0.5rem;
		}
		.t {
			font-size: 0.84rem;
		}
		.meta {
			font-size: 0.7rem;
		}
		.body {
			padding: 0 0.15rem;
		}
	}
	.pub-group {
		margin: 1.2rem 0 0.45rem;
		font-size: 0.95rem;
		color: var(--ink-2);
		font-weight: 700;
	}

	.band {
		margin-top: 3rem;
		scroll-margin-top: 1.25rem;
	}
	.label {
		font-size: 0.8rem;
		font-weight: 800;
		letter-spacing: 0.1em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin-bottom: 0.9rem;
	}
	.coverage {
		display: grid;
		grid-template-columns: repeat(4, minmax(0, 1fr));
		gap: 1rem;
	}
	@media (max-width: 60rem) {
		.coverage {
			grid-template-columns: repeat(2, minmax(0, 1fr));
		}
	}
	@media (max-width: 34rem) {
		.coverage {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.coverage a {
		display: flex;
		flex-direction: column;
		gap: 0.6rem;
		height: 100%;
		padding: 1rem 1.1rem;
		background: var(--card);
		border: 1px solid var(--rule-2);
		border-radius: 12px;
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
	.wordmark {
		display: flex;
		align-items: center;
		min-height: 28px;
		font-weight: 800;
		font-size: 0.92rem;
		line-height: 1.15;
		letter-spacing: -0.01em;
		color: #202c53;
	}
	.ct {
		font-size: 0.92rem;
		line-height: 1.45;
		color: var(--ink-2);
	}
	.cd {
		font-size: 0.78rem;
		font-weight: 650;
		color: var(--ink-3);
		margin-top: auto;
	}

	.pubs {
		background: var(--card);
		border-radius: 14px;
		padding: 0.4rem 1.3rem;
	}
	.pubs li {
		padding: 1rem 0;
	}
	.pubs li + li {
		border-top: 1px solid var(--rule-2);
	}
	.pubs p {
		margin: 0;
	}
	.pt {
		font-family: var(--f-head);
		font-weight: 700;
		font-size: 1.05rem;
		line-height: 1.35;
		margin-bottom: 0.2rem !important;
	}
	.pt a {
		text-decoration-color: var(--rule);
	}
	.pt a:hover {
		text-decoration-color: currentColor;
		color: var(--ink);
	}
	.pa {
		font-size: 0.95rem;
		line-height: 1.5;
		color: var(--ink-2);
	}
	.pa strong {
		color: var(--ink);
	}
	.pv {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.35rem 0.6rem;
		margin-top: 0.4rem !important;
		font-size: 0.85rem;
		font-weight: 600;
		color: var(--ink-3);
	}
	.story {
		display: inline-flex;
		align-items: center;
		gap: 0.3em;
		margin-left: auto;
		font-weight: 700;
		color: var(--ink);
		text-decoration: none;
	}
	.story:hover {
		text-decoration: underline;
	}
	.more {
		margin: 0.8rem 0 0;
		font-size: 0.88rem;
		color: var(--ink-3);
	}
</style>
