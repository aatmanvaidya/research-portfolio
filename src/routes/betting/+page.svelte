<!-- Overview of the betting work: one question asked in three markets, with a way into each act. -->
<script lang="ts">
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import Database from '@lucide/svelte/icons/database';
	import AdGallery, { type GalleryItem } from '#lib/components/AdGallery.svelte';
	import Img from '#lib/components/Img.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import europe from '#lib/data/europe.json';
	import tv from '#lib/data/tv.json';
	import { link, media } from '#lib/paths.ts';
	import { publications, statusLabel, stories } from '#lib/site.ts';
	import ActNav from './ActNav.svelte';

	const oct = tv.months.find((m) => m.month === '2026-10')!;
	const pubs = publications.filter((p) => p.story?.startsWith('betting/'));
	const G = europe.gallery as Record<string, (typeof europe.gallery)[keyof typeof europe.gallery]>;
	const NAMES: Record<string, string> = Object.fromEntries(europe.map.map((m) => [m.id, m.name]));
	const reach = (n: number) =>
		n >= 1e6 ? `${(n / 1e6).toFixed(1)} million` : n.toLocaleString('en-GB');

	const INDIA = 'betting/india/assets/ads/';
	const TVF = 'media/tv/CNNW_20261016_130000_CNN_News_Central_002820.webp';

	const acts = [
		{
			key: 'india',
			n: 'one',
			img: `${INDIA}aviator_97.webp`,
			alt: 'Ad for the Aviator crash game: 97% of players win every day',
			caption:
				'Meta ad for the Aviator crash game, India, May 2025. Reproduced from the Meta Ad Library.',
			big: '99.4%',
			bigLabel: 'of the paid ads we coded sold easy money',
			body: 'Betting apps recruit Indian users through Facebook and Instagram ads, surrogate “sports” pages and Instagram promoters. We read the ads, the posts and the one-star reviews that follow, and found the same mismatch everywhere: quick, safe wins in the pitch; blocked withdrawals and losses in the complaints.',
			data: ['10,526 Meta ads', '2,695 Instagram posts', '329,501 Play Store reviews'],
			stamps: [{ text: 'ICWSM 2026' }, { text: 'Best Paper Runner-Up', tone: 'award' as const }]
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
			stamps: [{ text: 'Under review', tone: 'ink' as const }]
		},
		{
			key: 'tv',
			n: 'three',
			img: TVF,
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
			stamps: [{ text: 'Work in progress', tone: 'ink' as const }]
		}
	] as const;

	const eu = (id: string, o: Partial<GalleryItem> & { alt: string }): GalleryItem => {
		const a = G[id];
		return {
			src: `media/europe/${id}.webp`,
			who: a.page,
			meta: [
				NAMES[a.country] ?? a.country,
				`${reach(a.reach)} accounts`,
				a.male !== null ? `${Math.round(a.male * 100)}% men` : ''
			]
				.filter(Boolean)
				.join(' · '),
			...o
		};
	};

	// The same pitch, in both ad libraries. India captions follow the published India story, which
	// masks pages named after private people.
	const pitch: GalleryItem[] = [
		{
			src: `${INDIA}aviator_89_hi.webp`,
			alt: 'Hindi ad for the Aviator crash game: a red plane among banknotes, with a bonus offer',
			tag: 'India',
			who: 'An Aviator promoter',
			meta: 'Facebook, Instagram, Messenger · May 2025',
			english:
				'“Plinko’s done… now it’s Aviator’s turn again! ₹10,000 bonus for all new players! India’s biggest hit: an 89% chance to win!” (translated from Hindi)'
		},
		{
			src: `${INDIA}loss_cover_hi.webp`,
			alt: 'Instagram ad with two screenshots of a betting wallet and a Hindi offer to recover losses',
			tag: 'India',
			who: 'A “91 Club” hacks account',
			meta: 'Instagram · July 2025',
			english:
				'“Want to cover your losses with ten minutes of hacking? Get in touch. Pay 30% of your winnings after the withdrawal.” (translated from Hindi)'
		},
		{
			src: `${INDIA}ipl_1win.webp`,
			alt: '1win ad with Indian cricket players and the IPL trophy: bet on your favourite team',
			tag: 'India',
			who: 'A page named after a person',
			meta: 'Facebook · IPL 2025, March 2025',
			english: 'In English in the original: “Bet on your favourite team!”'
		},
		{
			src: `${INDIA}rummy_instant.webp`,
			alt: 'Rummy Passion ad: get instant withdrawals for all users',
			tag: 'India',
			who: 'Rummy Passion',
			meta: 'Facebook, Instagram · ran 25 days, May–June 2025',
			english: 'In English in the original: “Get instant withdrawals for all users.”'
		},
		eu('905400228859270', {
			alt: 'Cartoon of Jeff Bezos promoting an Amazon Casino with three ticked promises',
			tag: 'Fake endorsement',
			tagTone: 'ink',
			english:
				'“Why do I play at Amazon Casino every day? … Better than a normal job, fast payouts guaranteed.” (translated from Italian)'
		}),
		eu('1230401368686724', {
			alt: 'Video of a streamer reacting to a slot game, with a deposit offer',
			video: 'media/europe/1230401368686724.mp4',
			tag: 'France',
			english: '“Deposit €50, cash out €10,000.” (translated from French)'
		}),
		eu('2740544539614309', {
			alt: 'bwin ad in Spanish: two arm-wrestlers, with a first-bet refund offer',
			tag: 'Spain',
			english:
				'“A good bettor never gets carried away by emotion. €100 guaranteed if you lose your first bet.” (translated from Spanish)'
		}),
		eu('4135074126773680', {
			alt: 'Coral ad: two men in front of a blue background, “New season. Top offers. Get in.”',
			tag: 'UK',
			english: 'In English in the original: “New season. Top offers. Get in.”'
		})
	];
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
		kicker="Online platforms and measuring harm · three acts"
		title="Who gets sold the bet"
		dek="Gambling is among the most restricted things a platform can advertise. I study what happens anyway: which channels the promotion takes, whom it reaches, and what people say happens after they sign up. The same question, asked in three markets with three different rulebooks."
		byline="With Kiran Garimella · 2024 to now"
		stamps={[
			{ text: 'Best Paper Runner-Up · ICWSM 2026', tone: 'award' },
			{ text: '3 markets · 3 data sources', tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="tri" aria-hidden="true">
				<figure class="t sq">
					<img src={media(acts[0].img)} alt="" />
					<span class="where ui">1 · India · Meta ad</span>
				</figure>
				<figure class="t sq">
					<img src={media(acts[1].img)} alt="" />
					<span class="where ui">2 · Spain · Meta ad</span>
				</figure>
				<figure class="t wide-t">
					<img src={media(acts[2].img)} alt="" />
					<span class="where ui">3 · US · CNN news graphic</span>
				</figure>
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
				<div class="pic" class:tvpic={a.key === 'tv'}>
					<Img src={a.img} alt={a.alt} caption={a.caption} />
				</div>
				<div class="words">
					<p class="kicker">{s.kicker}</p>
					<h2><a href={link(s.slug)}>{s.title}</a></h2>
					<p class="big"><span class="num">{a.big}</span> <span class="ui">{a.bigLabel}</span></p>
					<p class="body">{a.body}</p>
					<ul class="data ui" aria-label="Data">
						<li class="ic" aria-hidden="true"><Database class="icon" /></li>
						{#each a.data as d (d)}<li>{d}</li>{/each}
					</ul>
					<div class="foot">
						<span class="stamps">
							{#each a.stamps as st (st.text)}
								<Stamp size="sm" tone={'tone' in st ? st.tone : 'accent'}>{st.text}</Stamp>
							{/each}
						</span>
						<a class="btn" href={link(s.slug)}>
							Read act {a.n}
							<ArrowRight class="icon" aria-hidden="true" />
						</a>
					</div>
				</div>
			</article>
		{/each}
	</section>

	<section class="flow pitch">
		<header class="section-head prose">
			<span class="kicker">The pitch</span>
			<h2>Easy money, in every market</h2>
			<p>
				Different laws, different languages, the same promise. In India, 99.4% of the paid ads we
				coded sold easy money; in the EU and UK sample it was 97% and 95%. Click any ad to enlarge
				it.
			</p>
		</header>
		<div class="wide">
			<AdGallery items={pitch} cols={4} />
			<p class="fig-note">
				Ads from the Meta Ad Library. India captions follow the published India story, which leaves
				out the names of pages named after private people. Reach is the number of accounts in the EU
				or UK that Meta reports the ad reached.
			</p>
		</div>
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

	<section class="flow prose">
		<header class="section-head">
			<span class="kicker">Papers</span>
			<h2>Where the work is written up</h2>
		</header>
		<ul class="pubs">
			{#each pubs as p (p.title)}
				<li>
					<a href={p.href}>{p.title}</a>
					<span class="ui muted">{p.authors}. {p.venue}.</span>
					<span class="badges">
						{#if p.award}<Stamp size="sm" tone="award">{p.award}</Stamp>{/if}
						{#if p.status !== 'published'}<Stamp size="sm" tone="ink">
								{statusLabel[p.status]}
							</Stamp>{/if}
					</span>
				</li>
			{/each}
			<li>
				<a href={link('betting/tv/')}>Prediction markets on US cable news</a>
				<span class="ui muted">With Kiran Garimella. Data collection and analysis ongoing.</span>
				<span class="badges"><Stamp size="sm" tone="ink">Work in progress</Stamp></span>
			</li>
		</ul>
	</section>

	<StoryEnd next={['uliDataset', 'info', 'tools']} />
</div>

<style>
	/* Hero: one picture per act, no tilt. */
	.tri {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 0.7rem;
		max-width: 26rem;
		margin: 0 auto;
	}
	.t {
		position: relative;
		margin: 0;
		border-radius: 10px;
		overflow: hidden;
		background: #0f1115;
		box-shadow: var(--shadow);
	}
	.t img {
		display: block;
		width: 100%;
		height: 100%;
		object-fit: cover;
	}
	.sq {
		aspect-ratio: 1;
	}
	.wide-t {
		grid-column: span 2;
		aspect-ratio: 16 / 9;
	}
	.where {
		position: absolute;
		left: 0.45rem;
		bottom: 0.45rem;
		padding: 0.15rem 0.5rem;
		border-radius: 999px;
		background: rgb(255 255 255 / 0.92);
		color: var(--ink);
		font-size: 0.72rem;
		font-weight: 750;
	}

	.acts {
		display: grid;
		gap: 1.6rem;
		max-width: 66rem;
		margin: 2rem auto;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.act {
		display: grid;
		grid-template-columns: minmax(0, 2fr) minmax(0, 3fr);
		gap: clamp(1.2rem, 3vw, 2.2rem);
		align-items: center;
		padding: clamp(1rem, 2.5vw, 1.6rem);
		border-top: 4px solid var(--accent);
	}
	.act.flip .pic {
		order: 2;
	}
	@media (max-width: 46rem) {
		.act {
			grid-template-columns: minmax(0, 1fr);
		}
		.act.flip .pic {
			order: 0;
		}
	}
	.pic {
		border-radius: var(--radius);
		overflow: hidden;
		background: #0f1115;
	}
	.pic :global(img) {
		display: block;
		width: 100%;
		max-height: 20rem;
		object-fit: contain;
	}
	.words h2 {
		font-size: clamp(1.5rem, 2.6vw, 2rem);
		margin: 0.3rem 0 0.7rem;
	}
	.words h2 a {
		text-decoration: none;
	}
	.words h2 a:hover {
		color: var(--accent-text);
	}
	.big {
		display: flex;
		align-items: baseline;
		gap: 0.7rem;
		margin: 0 0 0.7rem;
		line-height: 1.2;
	}
	.big .num {
		font-size: clamp(2.2rem, 4vw, 3rem);
		font-weight: 800;
		color: var(--accent-text);
		flex: none;
	}
	.big .ui {
		font-size: 1rem;
		font-weight: 600;
		color: var(--ink-2);
		max-width: 16rem;
	}
	.body {
		margin-bottom: 0.8rem;
	}
	.data {
		list-style: none;
		margin: 0 0 1rem;
		padding: 0;
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.3rem 0.5rem;
		font-size: 0.9rem;
		color: var(--ink-2);
	}
	.data :global(.icon) {
		color: var(--accent);
	}
	.data li.ic {
		padding: 0;
		background: none;
	}
	.data li {
		padding: 0.1rem 0.55rem;
		border-radius: 999px;
		background: var(--paper-2);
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
		gap: 0.5rem;
		flex-wrap: wrap;
	}
	.foot .btn {
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
	}

	section.flow {
		margin: 0;
	}
	.pitch .section-head p {
		margin: 0.5rem 0 0;
	}

	.compare {
		max-width: 66rem;
		margin: 1.5rem auto 2rem;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.scroll {
		overflow-x: auto;
	}
	.compare table {
		min-width: 44rem;
		background-image: none;
	}
	.compare tbody th {
		text-align: left;
		white-space: nowrap;
	}
	.pubs {
		list-style: none;
		padding: 0;
		margin: 0 0 1.5rem;
		display: grid;
		gap: 0.9rem;
	}
	.pubs li {
		display: flex;
		flex-direction: column;
		gap: 0.2rem;
		padding-left: 0.9rem;
		border-left: 3px solid var(--accent-soft);
	}
	.pubs a {
		font-weight: 700;
	}
	.badges {
		display: flex;
		gap: 0.4rem;
		flex-wrap: wrap;
	}
</style>
