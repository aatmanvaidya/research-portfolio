<!-- Overview of the betting work: one question asked in three markets, with a way into each act. -->
<script lang="ts">
	import Img from '#lib/components/Img.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import europe from '#lib/data/europe.json';
	import tv from '#lib/data/tv.json';
	import { link, media } from '#lib/paths.ts';
	import { publications, statusLabel, stories } from '#lib/site.ts';
	import ActNav from './ActNav.svelte';

	const oct = tv.months.find((m) => m.month === '2026-10')!;
	const pubs = publications.filter((p) => p.story?.startsWith('betting/'));

	const acts = [
		{
			key: 'india',
			n: 'one',
			img: 'media/india/ads/aviator_97.webp',
			alt: 'Ad for the Aviator crash game: 97% of players win every day',
			caption:
				'Meta ad for the Aviator crash game, India, May 2025. Reproduced from the Meta Ad Library.',
			big: '99.4%',
			bigLabel: 'of the paid ads we coded sold easy money',
			body: 'Betting apps recruit Indian users through Facebook and Instagram ads, surrogate “sports” pages and Instagram promoters. We read the ads, the posts and the one-star reviews that follow, and found the same mismatch everywhere: quick, safe wins in the pitch; blocked withdrawals and losses in the complaints.',
			data: ['10,526 Meta ads', '2,695 Instagram posts', '329,501 Play Store reviews'],
			stamps: [{ text: 'ICWSM 2026' }, { text: 'Best Paper Runner-Up', tone: 'ink' as const }]
		},
		{
			key: 'europe',
			n: 'two',
			img: 'media/europe/1086090937061311.webp',
			alt: 'Spanish tipster ad: AI for sports betting',
			caption:
				'BetSimple, Spain. Targeted at every gender and adult age; 97% of the people it reached were men.',
			big: `${Math.round(europe.hist.EU.majority_men * 100)}%`,
			bigLabel: 'of ads open to everyone still reached mostly men',
			body: 'In the EU and the UK, Meta must report who saw every gambling ad. Advertisers mostly leave targeting open, yet delivery skews to men and to the young, steered by what the picture shows. Bans and age floors leak at the edges.',
			data: ['161,559 ads', '1.43 billion exposures', '27 markets'],
			stamps: [{ text: 'Under review' }]
		},
		{
			key: 'tv',
			n: 'three',
			img: 'media/tv/CNNW_20261016_130000_CNN_News_Central_002820.webp',
			alt: 'CNN graphic: prediction market odds for the Georgia governor race, source Kalshi',
			caption: 'CNN News Central, 16 October 2026. CNN via the Internet Archive TV News Archive.',
			big: `1 in ${Math.round(100 / oct.named_pct)}`,
			bigLabel: 'CNN broadcasts named a prediction market on screen, October 2026',
			body: 'Prediction markets turned elections and interest rates into bets. Screening every half-minute of four years of CNN shows their odds moving from the ad breaks into the network’s own news graphics.',
			data: [
				`${(tv.totals.broadcasts / 1000).toFixed(1)}K broadcasts`,
				`${(tv.totals.frames / 1e6).toFixed(1)}M frames`,
				'2023–2026'
			],
			stamps: [{ text: 'Work in progress' }]
		}
	] as const;
</script>

<svelte:head>
	<title>Who gets sold the bet · Betting and gambling research · Aatman Vaidya</title>
	<meta
		name="description"
		content="One question in three markets: how betting and gambling are promoted in India, Europe and on US television, and who that promotion reaches."
	/>
</svelte:head>

<div class="t-betting">
	<ActNav current="all" />

	<StoryHead
		kicker="Betting & gambling · three acts"
		title="Who gets sold the bet"
		dek="Gambling is among the most restricted things a platform can advertise. I study what happens anyway: which channels the promotion takes, whom it reaches, and what people say happens after they sign up. The same question, asked in three markets with three different rulebooks."
		byline="With Kiran Garimella · 2024 to now"
		stamps={[{ text: 'Best Paper Runner-Up' }, { text: '3 markets · 3 data sources', tone: 'ink' }]}
	>
		{#snippet art()}
			<div class="fan" aria-hidden="true">
				{#each acts as a, i (a.key)}
					<div class="pol p{i}">
						<img src={media(a.img)} alt="" />
						<span class="hand">act {a.n}</span>
					</div>
				{/each}
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			A betting ad is a small thing: a phone screen, a multiplier, a promise. Its effects are not
			small, and they are hard to see from outside. Platforms publish some of their ads but not who
			saw them; apps publish their downloads but not their losses; broadcasters do not publish
			anything at all.
		</p>
		<p>
			Each act below takes one of those blind spots and finds a way in: linking ads to the
			complaints that follow in India, using Europe’s transparency rules to see whom the delivery
			algorithm chose, and reading cable news frame by frame in the United States.
		</p>
	</article>

	<section class="acts" aria-label="The three acts">
		{#each acts as a, i (a.key)}
			{@const s = stories[a.key]}
			<article class="act card" class:flip={i % 2 === 1}>
				<div class="pic">
					<span class="tape" style="top:-0.7rem;left:38%;transform:rotate({i % 2 ? 3 : -3}deg)"
					></span>
					<Img src={a.img} alt={a.alt} caption={a.caption} />
				</div>
				<div class="words">
					<p class="kicker">{s.kicker}</p>
					<h2 class="display"><a href={link(s.slug)}>{s.title}</a></h2>
					<p class="big"><span class="num">{a.big}</span> <span class="ui">{a.bigLabel}</span></p>
					<p class="body">{a.body}</p>
					<ul class="data ui" aria-label="Data">
						{#each a.data as d (d)}<li>{d}</li>{/each}
					</ul>
					<div class="foot">
						<span class="stamps">
							{#each a.stamps as st, j (st.text)}
								<Stamp size="sm" tone={'tone' in st ? st.tone : 'accent'} tilt={j ? 2 : -3}>
									{st.text}
								</Stamp>
							{/each}
						</span>
						<a class="btn" href={link(s.slug)}>Read act {a.n} →</a>
					</div>
				</div>
			</article>
		{/each}
	</section>

	<article class="flow prose">
		<header class="section-head">
			<span class="kicker">Across the three</span>
			<h2>Three rulebooks, one blind spot</h2>
		</header>
		<p>
			The rules differ completely. India’s betting apps work at the edge of the law and of Meta’s
			own policies. Europe’s operators are licensed, and each country sets its own limits on whom
			they may target. America’s prediction markets are regulated as financial contracts, outside
			most gambling law.
		</p>
		<p>
			Yet in each market the rules govern the wrong place. Platform policies govern what an
			advertiser asks for, while the delivery system decides who sees the ad. Ad rules govern ads,
			while promotion moves into fan pages, tipster channels and the news itself. Measuring where
			promotion actually lands, and for whom, is what this work is about.
		</p>
	</article>

	<figure class="fig compare">
		<p class="fig-title">What each act could and could not see</p>
		<div class="scroll">
			<table class="ledger">
				<thead>
					<tr><th></th><th>India</th><th>Europe &amp; UK</th><th>US television</th></tr>
				</thead>
				<tbody>
					<tr>
						<th>The rules</th>
						<td>An illicit market; Meta’s policies prohibit the ads</td>
						<td>Licensed operators; national bans and age floors</td>
						<td>Prediction markets regulated as financial contracts</td>
					</tr>
					<tr>
						<th>Where we looked</th>
						<td>Meta Ad Library, Instagram hashtags, Google Play reviews</td>
						<td>Meta Ad Library, with reach by country, age and sex</td>
						<td>Internet Archive TV News Archive, every 30 seconds</td>
					</tr>
					<tr>
						<th>What it shows</th>
						<td>The pitch, and the harm people report afterwards</td>
						<td>Who the platform delivered each ad to</td>
						<td>How often odds appear, and in what role</td>
					</tr>
					<tr>
						<th>What it misses</th>
						<td>Reach; anyone who never writes a review</td>
						<td>Clicks, deposits, losses</td>
						<td>Other networks (for now); what viewers do next</td>
					</tr>
				</tbody>
			</table>
		</div>
	</figure>

	<div class="flow">
		<Stitch label="Papers" />
		<ul class="pubs">
			{#each pubs as p (p.title)}
				<li>
					<a href={p.href}>{p.title}</a>
					<span class="ui muted">{p.authors}. {p.venue}.</span>
					{#if p.award}<Stamp size="sm" tilt={-2}>{p.award}</Stamp>{/if}
					{#if p.status !== 'published'}<Stamp size="sm" tone="ink" tilt={2}>
							{statusLabel[p.status]}
						</Stamp>{/if}
				</li>
			{/each}
			<li>
				<a href={link('betting/tv/')}>Prediction markets on US cable news</a>
				<span class="ui muted">With Kiran Garimella. Data collection and analysis ongoing.</span>
				<Stamp size="sm" tone="ink" tilt={2}>Work in progress</Stamp>
			</li>
		</ul>
	</div>

	<StoryEnd next={['info', 'health', 'tools']} />
</div>

<style>
	/* Three polaroids fanned out, one per act. */
	.fan {
		position: relative;
		height: 22rem;
		max-width: 26rem;
		margin: 0 auto;
	}
	.pol {
		position: absolute;
		width: 12.5rem;
		padding: 0.6rem 0.6rem 2.2rem;
		background: #fffdf7;
		box-shadow: var(--shadow);
		border: 1px solid var(--rule);
	}
	.pol img {
		display: block;
		width: 100%;
		aspect-ratio: 1;
		object-fit: cover;
		background: #1c1916;
	}
	.pol span {
		position: absolute;
		left: 0;
		right: 0;
		bottom: 0.45rem;
		text-align: center;
		font-size: 1.1rem;
		color: var(--ink-2);
	}
	.p0 {
		left: 0;
		top: 1.2rem;
		transform: rotate(-8deg);
	}
	.p1 {
		left: 6.5rem;
		top: 0;
		transform: rotate(2deg);
		z-index: 1;
	}
	.p2 {
		left: 13rem;
		top: 2.4rem;
		transform: rotate(9deg);
		z-index: 2;
	}
	.p2 img {
		object-fit: cover;
		object-position: 30% 50%;
	}
	@media (max-width: 520px) {
		.fan {
			height: 17rem;
		}
		.pol {
			width: 46%;
		}
		.p1 {
			left: 27%;
		}
		.p2 {
			left: 54%;
		}
	}

	.acts {
		display: grid;
		gap: 2.6rem;
		max-width: 66rem;
		margin: 3rem auto;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.act {
		display: grid;
		grid-template-columns: minmax(0, 2fr) minmax(0, 3fr);
		gap: clamp(1.4rem, 3vw, 2.6rem);
		align-items: center;
		padding: clamp(1.2rem, 3vw, 2rem);
	}
	.act.flip .pic {
		order: 2;
	}
	.pic {
		position: relative;
		background: #1c1916;
		padding: 0.5rem;
		box-shadow: var(--shadow);
	}
	.pic :global(img) {
		display: block;
		width: 100%;
		max-height: 22rem;
		object-fit: contain;
	}
	.words h2 {
		font-size: clamp(1.8rem, 3.2vw, 2.5rem);
		margin: 0.35rem 0 0.9rem;
	}
	.words h2 a {
		text-decoration: none;
	}
	.big {
		display: flex;
		align-items: baseline;
		gap: 0.7rem;
		margin: 0 0 0.8rem;
		line-height: 1.2;
	}
	.big .num {
		font-size: clamp(2.6rem, 5vw, 3.6rem);
		color: var(--accent);
		flex: none;
	}
	.big .ui {
		font-size: 1.05rem;
		font-weight: 600;
		color: var(--ink-2);
		max-width: 16rem;
	}
	.body {
		margin-bottom: 0.9rem;
	}
	.data {
		list-style: none;
		margin: 0 0 1.1rem;
		padding: 0;
		display: flex;
		flex-wrap: wrap;
		gap: 0.3rem 1.2rem;
		font-size: 0.95rem;
		color: var(--ink-2);
	}
	.data li::before {
		content: '▪ ';
		color: var(--accent);
	}
	.foot {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 0.8rem;
	}
	.stamps {
		display: flex;
		gap: 0.6rem;
		flex-wrap: wrap;
	}

	.compare {
		max-width: 66rem;
		margin: 2rem auto 3rem;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.scroll {
		overflow-x: auto;
	}
	.compare table {
		min-width: 44rem;
		/* The ledger's red margin line suits numbered rows, not these row labels. */
		background-image: none;
	}
	.compare tbody th {
		text-align: left;
		white-space: nowrap;
	}
	.pubs {
		list-style: none;
		padding: 0;
		margin: 0 0 2rem;
		display: grid;
		gap: 1rem;
	}
	.pubs li {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.2rem 0.8rem;
	}
	.pubs a {
		font-weight: 600;
		flex-basis: 100%;
	}
	.pubs .muted {
		font-size: 0.98rem;
	}

	@media (max-width: 760px) {
		.act {
			grid-template-columns: minmax(0, 1fr);
		}
		.act.flip .pic {
			order: 0;
		}
		.fan {
			height: 17rem;
			transform: scale(0.78);
			transform-origin: top center;
		}
	}
</style>
