<script lang="ts">
	import type { Component } from 'svelte';
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import Bot from '@lucide/svelte/icons/bot';
	import FileText from '@lucide/svelte/icons/file-text';
	import Radar from '@lucide/svelte/icons/radar';
	import Wrench from '@lucide/svelte/icons/wrench';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import { link, media } from '#lib/paths.ts';
	import { coverage, directions, person, publications } from '#lib/site.ts';
	import HomeArt from './HomeArt.svelte';
	import Thumb, { type Art } from './Thumb.svelte';

	const dirIcons: Record<string, Component> = { harm: Radar, safety: Bot, tools: Wrench };
	const sub: Record<string, string> = {
		india: 'Act 1 · India',
		europe: 'Act 2 · EU & UK',
		tv: 'Act 3 · US TV'
	};

	/** A picture from the project, or a drawn tile (Thumb.svelte) where there is none. */
	const thumbs: Record<string, string | Art> = {
		betting: 'overview',
		india: 'betting/india/assets/ads/aviator_97.webp',
		europe: 'media/europe/1086090937061311.webp',
		tv: 'media/tv/CNNW_20261016_130000_CNN_News_Central_002820.webp',
		uliDataset: 'media/tools/uli-quilt.webp',
		health: 'health',
		info: 'info',
		benchmark: 'media/tools/mlcommons-casestudy.webp',
		indic: 'indic',
		uli: 'media/tools/uli-machine.webp',
		feluda: 'feluda',
		tipline: 'media/tools/dau-illustration.webp'
	};
	const isArt = (t: string): t is Art => !t.includes('/');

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
				My research focuses on harms in <span class="highlight t-europe">online platforms</span> and
				<!-- prettier-ignore -->
				<span class="highlight t-info">AI chatbots</span>, combining
				<span class="tone">large-scale</span> empirical audits, analysis of
				<span class="tone">real-world</span> user interactions, and
				<span class="tone">community-informed</span> research. Through this work, I seek to
				understand how harms perpetuate, how people experience and navigate them, and how these
				insights can inform the <span class="highlight t-tools">design</span> of safer and more accountable
				systems.
			</p>
			<p class="how">
				This portfolio presents a selection of my work. Each project opens into a data story with
				its findings, figures, examples, and methods.
			</p>
			<p class="links ui">
				<a href={person.links.cv}><FileText class="icon" aria-hidden="true" />CV</a>
				<a href={person.links.scholar}><BrandIcon name="scholar" />Google Scholar</a>
				<a href={person.links.github}><BrandIcon name="github" />GitHub</a>
			</p>
		</div>
		<div class="art"><HomeArt /></div>
	</section>

	<section class="matrix" aria-label="Research directions">
		{#each directions as d, i (d.id)}
			{@const DIcon = dirIcons[d.id]}
			<article class="dir {d.theme}" id={d.id}>
				<header>
					<span class="n ui"><DIcon class="icon" aria-hidden="true" />0{i + 1}</span>
					<h2>{d.title}</h2>
				</header>
				<ul>
					{#each d.entries as e (e.key)}
						{@const t = thumbs[e.key]}
						<li class={e.theme} class:sub={e.sub}>
							<a href={link(e.href)}>
								<span class="thumb">
									{#if t && isArt(t)}
										<Thumb kind={t} />
									{:else if t}
										<img src={media(t)} alt="" width="120" height="120" decoding="async" />
									{/if}
								</span>
								<span class="body">
									{#if e.sub}<span class="place ui">{sub[e.key]}</span>{/if}
									<span class="t">{e.title}</span>
									<span class="meta ui">
										<span class="venue">{e.venue}</span>
										{#if e.scale}<span class="scale">· {e.scale}</span>{/if}
										{#if e.award}<Stamp tone="award" size="sm">{e.award}</Stamp>{/if}
									</span>
								</span>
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
		<ol class="pubs">
			{#each publications as p (p.title)}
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
		<p class="more ui">
			The full list is on <a href={person.links.scholar}>Google Scholar</a>.
		</p>
	</section>
</div>

<style>
	/* One content width and side margin for every block, shared with the header (global.css). */
	.intro,
	.matrix,
	.band {
		max-width: var(--site-max);
		width: calc(100% - 2 * var(--site-gutter));
		margin-inline: auto;
	}
	.intro {
		padding: clamp(1.25rem, 4vw, 3rem) 0 1.75rem;
		display: grid;
		grid-template-columns: minmax(0, 1fr) minmax(0, 24rem);
		gap: 2.5rem;
		align-items: center;
	}
	.art {
		width: 100%;
	}
	@media (max-width: 56rem) {
		.intro {
			grid-template-columns: minmax(0, 1fr);
			gap: 1.25rem;
		}
		.art {
			max-width: 23rem;
			justify-self: center;
		}
	}
	h1 {
		font-size: clamp(2.2rem, 5vw, 3.4rem);
		font-weight: 800;
		letter-spacing: -0.03em;
		margin-bottom: 0.8rem;
	}
	.aim {
		font-family: var(--f-head);
		font-size: clamp(1.25rem, 2.3vw, 1.6rem);
		font-weight: 650;
		line-height: 1.3;
		letter-spacing: -0.01em;
		max-width: 40rem;
		margin-bottom: 0.9rem;
		text-wrap: balance;
	}
	.lead {
		font-size: 1.1rem;
		line-height: 1.6;
		color: var(--ink-2);
		max-width: 42rem;
		margin-bottom: 0;
	}
	/* The three ways of working, in bold dark brown so they stand out from the grey prose; kept whole
	   rather than broken at the hyphen. */
	.tone {
		color: #5a2e1b;
		font-weight: 700;
		white-space: nowrap;
	}
	.how {
		font-size: 1.1rem;
		line-height: 1.6;
		color: var(--ink-2);
		max-width: 42rem;
		margin: 0.8rem 0 0;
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
		background: var(--card);
		border: 1px solid var(--rule);
		border-radius: 999px;
	}
	.links a:hover {
		border-color: var(--ink);
		color: var(--ink);
	}

	.matrix {
		margin-top: 1rem;
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	@media (max-width: 60rem) {
		.matrix {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.dir {
		background: var(--card);
		border-radius: 14px;
		padding: 1.2rem 1.1rem 0.8rem;
		border-top: 5px solid var(--accent);
		box-shadow: 0 1px 2px rgb(16 24 40 / 0.05);
		scroll-margin-top: 1.25rem;
	}
	.dir header {
		padding-bottom: 0.8rem;
		margin-bottom: 0.3rem;
		border-bottom: 1px solid var(--rule-2);
	}
	.n {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
		font-weight: 800;
		font-size: 0.85rem;
		color: var(--accent-text);
		letter-spacing: 0.04em;
	}
	.dir h2 {
		font-size: 1.3rem;
		font-weight: 800;
		margin: 0.35rem 0 0;
	}
	ul,
	ol {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.dir li a {
		display: grid;
		grid-template-columns: 3.5rem minmax(0, 1fr) auto;
		gap: 0.75rem;
		align-items: center;
		padding: 0.55rem 0.5rem;
		margin: 0 -0.5rem;
		border-radius: 10px;
		text-decoration: none;
	}
	.dir li a:hover {
		background: var(--accent-soft);
		color: inherit;
	}
	.dir li.sub a {
		grid-template-columns: 2.5rem minmax(0, 1fr) auto;
		margin-left: 0.85rem;
		padding-top: 0.35rem;
		padding-bottom: 0.35rem;
	}
	.dir li.sub {
		position: relative;
	}
	.dir li.sub::before {
		content: '';
		position: absolute;
		left: 0.25rem;
		top: 0;
		bottom: 0;
		border-left: 2px solid var(--rule);
	}
	.thumb {
		display: block;
		aspect-ratio: 1;
		border-radius: 8px;
		overflow: hidden;
		background: var(--ink-paper);
		box-shadow: inset 0 0 0 1px rgb(0 0 0 / 0.06);
	}
	.thumb img {
		width: 100%;
		height: 100%;
		object-fit: cover;
		display: block;
	}
	.body {
		display: flex;
		flex-direction: column;
		gap: 0.2rem;
		min-width: 0;
	}
	.t {
		font-family: var(--f-head);
		font-weight: 700;
		font-size: 0.96rem;
		line-height: 1.28;
		text-wrap: pretty;
	}
	.sub .t {
		font-size: 0.89rem;
	}
	.place {
		font-size: 0.65rem;
		font-weight: 800;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--accent-text);
	}
	.meta {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.25rem 0.4rem;
		font-size: 0.76rem;
		font-weight: 600;
		color: var(--ink-3);
	}
	.scale {
		color: var(--ink-2);
		font-weight: 650;
	}
	.dir li a :global(.go) {
		color: var(--accent);
		opacity: 0;
		transition: opacity 0.15s;
	}
	.dir li a:hover :global(.go),
	.dir li a:focus-visible :global(.go) {
		opacity: 1;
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
