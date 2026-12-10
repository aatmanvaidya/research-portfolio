<script lang="ts">
	import { link, media } from '#lib/paths.ts';
	import { reveal } from '#lib/actions.ts';
	import BettingTriptych from '#lib/charts/mini/BettingTriptych.svelte';
	import RoutingStrip from '#lib/charts/mini/RoutingStrip.svelte';
	import SafetyDumbbell from '#lib/charts/mini/SafetyDumbbell.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import { person, publications, stories } from '#lib/site.ts';

	const proof = [
		{
			n: '2nd',
			of: 'of 140 papers',
			text: 'Best Paper Runner-Up at ICWSM 2026, for the India betting study'
		},
		{
			n: '1.43B',
			of: 'ad exposures',
			text: 'audited across the EU and the UK, from 161,559 gambling ads'
		},
		{
			n: '389',
			of: 'people',
			text: 'donated their Google, YouTube and ChatGPT histories to our study'
		},
		{
			n: '316K',
			of: 'conversations',
			text: 'with chatbots read for health topics and risky advice'
		},
		{ n: '★', of: 'outstanding paper', text: 'at WOAH 2024, for the Uli dataset on gendered abuse' }
	];

	const acts = [
		{ s: stories.india, place: 'India', venue: 'ICWSM 2026', stamp: 'Best paper runner-up' },
		{ s: stories.europe, place: 'EU & UK', venue: 'FAccT 2027', stamp: 'Under review' },
		{ s: stories.tv, place: 'US TV', venue: 'Ongoing', stamp: 'Work in progress' }
	];

	const bold = (a: string) => a.replace('Aatman Vaidya', '<b>Aatman Vaidya</b>');
</script>

<svelte:head>
	<title>Aatman Vaidya · Research portfolio</title>
	<meta
		name="description"
		content="Aatman Vaidya audits how platforms and AI systems expose people to harm: gambling ads in India, Europe and on US television, how people split search between Google and ChatGPT, health advice from chatbots, and tools against online abuse."
	/>
</svelte:head>

<section class="hero">
	<div class="intro">
		<p class="kicker">Research portfolio</p>
		<h1 class="display">{person.name}</h1>
		<p class="tagline">{person.tagline}</p>
		<p class="bio">
			I use large datasets (ad libraries, donated account histories, broadcast archives, chatbot
			logs) to show who actually ends up exposed, often in languages and markets that platform
			audits skip. I am finishing an MA in Computational Linguistics at the University of Tübingen,
			work as a research assistant at MPI-SWS, and am advised by <a
				href="https://gvrkiran.github.io"
			>
				Kiran Garimella
			</a>. Before this I spent two years as a research engineer at
			<a href="https://tattle.co.in">Tattle Civic Tech</a>.
		</p>
		<p class="seeking ui">
			<Stamp tilt={-2} tone="ink" size="sm">Applying</Stamp>
			<span>to PhD programmes starting in 2027</span>
		</p>
		<div class="links">
			<a class="btn" href={person.links.cv}>CV</a>
			<a class="btn" href={person.links.scholar}>Scholar</a>
			<a class="btn" href={person.links.github}>GitHub</a>
			<a class="btn" href="mailto:{person.email}">Email</a>
		</div>
	</div>
	<figure class="polaroid">
		<span class="tape" style="top:-0.7rem; left:50%; transform:translateX(-50%) rotate(-3deg)"
		></span>
		<img
			src={media('media/people/aatman.webp')}
			alt="Portrait of Aatman Vaidya"
			width="320"
			height="320"
		/>
		<figcaption class="hand">Tübingen → Kaiserslautern, 2026</figcaption>
	</figure>
</section>

<section class="proof" aria-label="At a glance">
	{#each proof as p, i (p.text)}
		<div class="cell" use:reveal={{ delay: i * 70 }}>
			<span class="num pn">{p.n}</span>
			<span class="of ui">{p.of}</span>
			<span class="t">{p.text}</span>
		</div>
	{/each}
</section>

<section class="directions" aria-labelledby="dir-h">
	<div class="dir-head">
		<p class="kicker" style="color:var(--ink-3)">Four directions</p>
		<h2 id="dir-h" class="display">What I work on</h2>
		<p class="muted">
			Each card is one line of work. Open it for the full story, told with the data, the ads and the
			people behind it.
		</p>
	</div>

	<div class="grid">
		<article class="tile big t-betting card" use:reveal>
			<div class="tile-top">
				<p class="kicker">{stories.betting.kicker}</p>
				<h3 class="display"><a href={link('betting/')}>{stories.betting.title}</a></h3>
				<p class="claim">{stories.betting.claim}</p>
			</div>
			<BettingTriptych />
			<ol class="acts">
				{#each acts as a, i (a.place)}
					<li>
						<a href={link(a.s.slug)}>
							<span class="act-n num">{i + 1}</span>
							<span class="act-body">
								<span class="act-place ui">{a.place} · {a.venue}</span>
								<span class="act-title">{a.s.title}</span>
								<span class="act-claim">{a.s.claim}</span>
							</span>
						</a>
						<span class="act-stamp">
							<Stamp size="sm" tilt={i % 2 ? 3 : -3} tone={i === 0 ? 'accent' : 'ink'}>
								{a.stamp}
							</Stamp>
						</span>
					</li>
				{/each}
			</ol>
			<a class="more ui" href={link('betting/')}>The three acts together →</a>
		</article>

		<article class="tile t-info card" use:reveal={{ delay: 80 }}>
			<p class="kicker">{stories.info.kicker}</p>
			<h3 class="display"><a href={link('information-seeking/')}>{stories.info.title}</a></h3>
			<p class="claim">{stories.info.claim}</p>
			<div class="art"><RoutingStrip /></div>
			<p class="cap ui">
				Median share of each kind of request a person sends to ChatGPT rather than Google. 209
				people, 468,141 requests.
			</p>
			<div class="foot">
				<span class="chip">ACM TOCHI</span>
				<Stamp size="sm" tone="ink" tilt={2}>In preparation</Stamp>
				<a class="more ui" href={link('information-seeking/')}>Read →</a>
			</div>
		</article>

		<article class="tile t-health card" use:reveal={{ delay: 120 }}>
			<p class="kicker">{stories.health.kicker}</p>
			<h3 class="display"><a href={link('ai-safety/')}>{stories.health.title}</a></h3>
			<p class="claim">{stories.health.claim}</p>
			<div class="art"><SafetyDumbbell /></div>
			<p class="cap ui">
				Share of replies an LLM judge rates high-risk. Includes earlier work on a Hindi AI-safety
				benchmark and Indic LLM evaluation.
			</p>
			<div class="foot">
				<span class="chip">with Juhi Kulshrestha, Aalto</span>
				<Stamp size="sm" tone="ink" tilt={-2}>Work in progress</Stamp>
				<a class="more ui" href={link('ai-safety/')}>Read →</a>
			</div>
		</article>

		<article class="tile t-tools card" use:reveal={{ delay: 160 }}>
			<p class="kicker">{stories.tools.kicker}</p>
			<h3 class="display"><a href={link('tools/')}>{stories.tools.title}</a></h3>
			<p class="claim">{stories.tools.claim}</p>
			<div class="art photo">
				<img
					src={media('media/tools/uli-quilting.webp')}
					alt="Embroidered quilt artwork from the Uli project"
					loading="lazy"
				/>
			</div>
			<p class="cap ui">
				Uli, Feluda and the Deepfakes Analysis Unit tipline, plus the Uli dataset (WOAH 2024
				outstanding paper).
			</p>
			<div class="foot">
				<span class="chip">Tattle Civic Tech, 2023–25</span>
				<Stamp size="sm" tilt={3}>Open source</Stamp>
				<a class="more ui" href={link('tools/')}>Read →</a>
			</div>
		</article>
	</div>
</section>

<div class="pubs-rule"><Stitch colors={['var(--neel)', 'var(--sindoor)']} label="Papers" /></div>

<section class="pubs" aria-labelledby="pub-h">
	<h2 id="pub-h" class="display">Publications</h2>
	<p class="muted ui">
		Selected; the full list is on <a href={person.links.scholar}>Google Scholar</a>.
	</p>
	<ol>
		{#each publications as p (p.title)}
			<li>
				<p class="pt">
					{#if p.href}<a href={p.href}>{p.title}</a>{:else}{p.title}{/if}
				</p>
				<p class="pa ui">{@html bold(p.authors)}</p>
				<p class="pv ui">
					<span>{p.venue}</span>
					{#if p.award}<span class="award">★ {p.award}</span>{/if}
					{#if p.story}<a href={link(p.story)}>story →</a>{/if}
				</p>
			</li>
		{/each}
	</ol>
</section>

<section class="also" aria-labelledby="also-h">
	<h2 id="also-h" class="display">Also</h2>
	<div class="also-grid ui">
		<div>
			<h3>Coverage of the work</h3>
			<ul>
				<li>Pulitzer Center, on AI nudifier apps and the servers behind them (2026)</li>
				<li>The New York Times, on the deepfake tipline during India’s 2024 election</li>
				<li>World Economic Forum and Nieman Lab, on fighting election deepfakes in India (2024)</li>
			</ul>
		</div>
		<div>
			<h3>Talks</h3>
			<ul>
				<li>Aalto University and MPI-SWS, on the betting app ecosystem (2026)</li>
				<li>MisinfoCon India, on open-source deepfake detection (2025)</li>
				<li>Agency Fund AI for Global Development, on Indic language performance in LLMs (2025)</li>
			</ul>
		</div>
		<div>
			<h3>Service</h3>
			<ul>
				<li>Reviewer for ICWSM, PLOS One, COLM, WOAH and ACL Rolling Review</li>
				<li>
					Co-organised the shared task on gendered abuse detection in Indic languages at ICON 2024
				</li>
			</ul>
		</div>
	</div>
</section>

<style>
	.hero {
		max-width: 72rem;
		margin: 0 auto;
		padding: clamp(2.5rem, 7vw, 5rem) clamp(1.25rem, 4vw, 2.5rem) 2rem;
		display: grid;
		gap: 2.5rem;
		align-items: center;
	}
	@media (min-width: 56rem) {
		.hero {
			grid-template-columns: minmax(0, 1fr) 18rem;
			gap: 4rem;
		}
	}
	h1 {
		font-size: clamp(3.2rem, 9vw, 6.4rem);
		line-height: 0.95;
		margin: 0.4rem 0 1rem;
		letter-spacing: -0.015em;
	}
	.tagline {
		font-family: var(--f-body);
		font-weight: 400;
		font-size: clamp(1.3rem, 2.4vw, 1.7rem);
		line-height: 1.4;
		max-width: 36rem;
		margin-bottom: 1.1rem;
		text-wrap: balance;
	}
	.tagline::first-letter {
		color: var(--sindoor);
	}
	.bio {
		max-width: 40rem;
		color: var(--ink-2);
	}
	.seeking {
		display: flex;
		align-items: center;
		gap: 0.8rem;
		font-size: 1.05rem;
		font-weight: 500;
	}
	.links {
		display: flex;
		flex-wrap: wrap;
		gap: 0.7rem;
		margin-top: 1.3rem;
	}

	.polaroid {
		position: relative;
		background: #fffdf7;
		padding: 0.8rem 0.8rem 0.5rem;
		box-shadow: var(--shadow);
		transform: rotate(2.2deg);
		justify-self: center;
		max-width: 18rem;
	}
	.polaroid img {
		display: block;
		width: 100%;
		height: auto;
		aspect-ratio: 1;
		object-fit: cover;
		filter: saturate(0.92) contrast(1.02);
	}
	.polaroid figcaption {
		text-align: center;
		font-size: 1.05rem;
		color: var(--ink-2);
		padding-top: 0.35rem;
	}

	/* ledger of proof points */
	.proof {
		max-width: 72rem;
		margin: 1rem auto 0;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(12rem, 1fr));
		border-top: 2px solid var(--ink);
		border-bottom: 1px solid var(--ink);
	}
	.cell {
		display: grid;
		grid-template-columns: auto 1fr;
		grid-template-rows: auto auto;
		column-gap: 0.6rem;
		padding: 1rem 1rem 0.8rem 0;
		border-right: 1px dashed var(--rule);
	}
	.cell:last-child {
		border-right: 0;
	}
	.pn {
		grid-row: span 2;
		font-size: 3rem;
		color: var(--sindoor);
		align-self: start;
	}
	.cell:nth-child(2) .pn {
		color: var(--neel);
	}
	.cell:nth-child(3) .pn {
		color: var(--neel);
	}
	.cell:nth-child(4) .pn {
		color: var(--mehendi);
	}
	.cell:nth-child(5) .pn {
		color: var(--turmeric);
	}
	.of {
		font-weight: 700;
		font-size: 0.78rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--ink-2);
		align-self: end;
	}
	.t {
		font-family: var(--f-ui);
		font-size: 0.95rem;
		line-height: 1.25;
	}

	/* tiles */
	.directions {
		max-width: 72rem;
		margin: 0 auto;
		padding: 4rem clamp(1.25rem, 4vw, 2.5rem) 1rem;
	}
	.dir-head h2 {
		font-size: clamp(2rem, 4vw, 2.8rem);
		margin: 0.3rem 0 0.4rem;
	}
	.dir-head p.muted {
		max-width: 38rem;
	}
	.grid {
		display: grid;
		gap: 1.6rem;
		margin-top: 2rem;
	}
	@media (min-width: 52rem) {
		.grid {
			grid-template-columns: repeat(3, minmax(0, 1fr));
		}
		.tile.big {
			grid-column: 1 / -1;
			display: grid;
			grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr);
			column-gap: 2.5rem;
			align-items: start;
		}
		.tile.big .tile-top {
			grid-column: 1;
		}
		.tile.big :global(.trip) {
			grid-column: 2;
			grid-row: 1;
			align-self: end;
		}
		.tile.big .acts {
			grid-column: 1 / -1;
		}
	}
	.tile {
		position: relative;
		padding: 1.4rem 1.4rem 1.2rem;
		border-top: 6px solid var(--accent);
		display: flex;
		flex-direction: column;
	}
	.tile.big {
		display: block;
	}
	@media (min-width: 52rem) {
		.tile.big {
			display: grid;
		}
	}
	.tile h3 {
		font-size: clamp(1.55rem, 2.4vw, 2rem);
		line-height: 1.08;
		margin: 0.35rem 0 0.7rem;
	}
	.tile h3 a {
		text-decoration: none;
	}
	.tile h3 a::after {
		content: ' →';
		color: var(--accent);
		font-family: var(--f-ui);
	}
	.claim {
		font-size: 1rem;
		line-height: 1.6;
	}
	.art {
		margin: 0.6rem 0 0.3rem;
		padding: 0.8rem 0.8rem 0.5rem;
		background: var(--paper);
		border: 1px solid var(--rule-2);
		border-radius: var(--radius);
	}
	.art.photo {
		padding: 0;
		overflow: hidden;
		aspect-ratio: 16 / 10;
	}
	.art.photo img {
		width: 100%;
		height: 100%;
		object-fit: cover;
		display: block;
	}
	.cap {
		font-size: 0.88rem;
		line-height: 1.35;
		color: var(--ink-3);
		margin: 0.2rem 0 1rem;
	}
	.foot {
		margin-top: auto;
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.7rem;
	}
	.more {
		font-weight: 700;
		letter-spacing: 0.04em;
		color: var(--accent);
		text-decoration: none;
		margin-left: auto;
	}

	.acts {
		list-style: none;
		padding: 0;
		margin: 1.6rem 0 0.8rem;
		display: grid;
		gap: 1rem;
		grid-template-columns: repeat(auto-fit, minmax(15rem, 1fr));
	}
	.acts li {
		position: relative;
		border: 1px solid var(--rule);
		border-radius: var(--radius);
		background: var(--paper);
	}
	.acts a {
		display: flex;
		gap: 0.75rem;
		padding: 0.9rem 0.9rem 2.6rem;
		text-decoration: none;
		height: 100%;
	}
	.acts a:hover {
		color: inherit;
		background: var(--accent-soft);
	}
	.act-n {
		font-size: 2.6rem;
		color: var(--accent);
	}
	.act-body {
		display: flex;
		flex-direction: column;
		gap: 0.2rem;
	}
	.act-place {
		font-weight: 700;
		font-size: 0.78rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	.act-title {
		font-family: var(--f-display);
		font-size: 1.22rem;
		line-height: 1.12;
	}
	.act-claim {
		font-size: 0.9rem;
		line-height: 1.5;
		color: var(--ink-2);
	}
	.act-stamp {
		position: absolute;
		right: 0.8rem;
		bottom: 0.7rem;
		pointer-events: none;
	}
	.tile.big > .more {
		display: inline-block;
		margin-top: 0.3rem;
	}

	/* publications */
	.pubs-rule {
		max-width: 72rem;
		margin: 2rem auto 0;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.pubs,
	.also {
		max-width: 52rem;
		margin: 0 auto;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.pubs h2,
	.also h2 {
		font-size: clamp(1.8rem, 3.4vw, 2.4rem);
		margin-bottom: 0.2rem;
	}
	.pubs ol {
		list-style: none;
		padding: 0;
		margin: 1.4rem 0 0;
		counter-reset: p;
	}
	.pubs li {
		counter-increment: p;
		position: relative;
		padding: 0.85rem 0 0.75rem 2.6rem;
		border-bottom: 1px solid var(--rule-2);
	}
	.pubs li::before {
		content: counter(p, decimal-leading-zero);
		position: absolute;
		left: 0;
		top: 0.85rem;
		font-family: var(--f-num);
		font-size: 1.5rem;
		line-height: 1;
		color: var(--ink-3);
	}
	.pt {
		font-weight: 400;
		margin: 0 0 0.15rem;
		line-height: 1.45;
	}
	.pt a {
		text-decoration-color: var(--rule);
	}
	.pa {
		margin: 0;
		font-size: 0.95rem;
		color: var(--ink-2);
		line-height: 1.35;
	}
	.pa :global(b) {
		color: var(--ink);
		font-weight: 700;
	}
	.pv {
		margin: 0.15rem 0 0;
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 0.9rem;
		font-size: 0.95rem;
		font-weight: 600;
	}
	.award {
		color: var(--sindoor);
	}
	.pv a {
		color: var(--ink-2);
	}

	.also {
		margin-top: 4rem;
	}
	.also-grid {
		display: grid;
		grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr));
		gap: 1.5rem 2rem;
		margin-top: 1rem;
	}
	.also h3 {
		font-size: 0.82rem;
		font-weight: 700;
		letter-spacing: 0.14em;
		text-transform: uppercase;
		color: var(--ink-3);
		margin-bottom: 0.4rem;
	}
	.also ul {
		margin: 0;
		padding-left: 1rem;
		font-size: 1rem;
		line-height: 1.4;
	}
	.also li {
		margin-bottom: 0.45rem;
	}
</style>
