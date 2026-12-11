<!-- Overview of the betting work: one question asked in three markets, with a way into each act. -->
<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import '@fontsource-variable/public-sans/wght.css';
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import Database from '@lucide/svelte/icons/database';
	import AdGallery, { type GalleryItem } from '#lib/components/AdGallery.svelte';
	import Img from '#lib/components/Img.svelte';
	import InkScenes from '#lib/components/InkScenes.svelte';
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
			w: 500,
			h: 500,
			alt: 'Ad for the Aviator crash game: 97% of players win every day',
			caption:
				'Meta ad for the Aviator crash game, India, May 2025. Reproduced from the Meta Ad Library.',
			big: '99.4%',
			bigLabel: 'of annotated Meta ads carry the “Easy Money” narrative',
			body: 'Users are often acquired through social media promotion, while harms become visible later inside apps and in user complaints. Paid ads frame betting as simple, quick and highly winnable, while Google Play reviews describe difficulty winning, blocked or delayed withdrawals, unclear rules and extractive design.',
			data: ['10,526 Meta ads', '2,695 Instagram posts', '329,501 Play Store reviews'],
			stamps: [{ text: 'ICWSM 2026' }, { text: 'Best Paper Runner-Up', tone: 'award' as const }]
		},
		{
			key: 'europe',
			n: 'two',
			img: 'media/europe/1086090937061311.webp',
			w: 600,
			h: 600,
			alt: 'Spanish tipster ad: AI for sports betting',
			caption:
				'BetSimple, Spain. Targeted at every gender and adult age; 97% of the people it reached were men.',
			big: `${Math.round(europe.hist.EU.majority_men * 100)}%`,
			bigLabel: 'of EU ads open to all genders and ages reach mostly men',
			body: 'An advertiser’s targeting settings only determine who is eligible to see an ad; the platform’s delivery algorithms decide who receives it. Gambling ads reach mostly young men, even under open targeting, and the skew is driven by the ad’s creative content. In Italy and Belgium, which ban gambling ads, Meta still delivered over 94 million exposures.',
			data: ['161,559 ads', '1.43 billion exposures', '27 markets'],
			stamps: [{ text: 'Under review · ACM FAccT 2027', tone: 'ink' as const }]
		},
		{
			key: 'tv',
			n: 'three',
			img: TVF,
			w: 720,
			h: 402,
			alt: 'CNN graphic: prediction market odds for the Georgia governor race, source Kalshi',
			caption: 'CNN News Central, 16 October 2026. CNN via the Internet Archive TV News Archive.',
			big: `1 in ${Math.round(100 / oct.named_pct)}`,
			bigLabel: 'CNN broadcasts named a prediction market on screen in October 2026',
			body: 'How often do Kalshi, Polymarket and other prediction markets appear on CNN, and in what role? Screening one frame every 30 seconds from January 2023 to November 2026 shows their odds moving from advertising into the network’s own news graphics.',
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
	<title>Gambling Ads in India, Europe and on US Television · Aatman Vaidya</title>
	<meta
		name="description"
		content="One question in three markets: how betting and gambling are promoted in India, Europe and on US television, and who that promotion reaches."
	/>
</svelte:head>

<div class="page t-betting">
	<ActNav current="all" />

	<StoryHead
		kicker="Online platforms and measuring harm · three acts"
		title="Gambling Ads in India, Europe and on US Television"
		dek="Three studies of how betting and gambling are promoted on mainstream platforms, whom that promotion reaches, and what users report afterwards, in three markets with different rules."
		byline="Aatman Vaidya and Kiran Garimella · 2024 to present"
		stamps={[
			{ text: 'Best Paper Runner-Up · ICWSM 2026', tone: 'award' },
			{ text: '3 markets · 3 data sources', tone: 'ink' }
		]}
		links={[
			{
				label: 'India paper (ICWSM ’26)',
				href: 'https://aatmanvaidya.github.io/assets/papers/betting_apps.pdf',
				kind: 'paper'
			},
			{
				label: 'EU & UK paper',
				href: 'https://gvrkiran.github.io/content/betting_apps_EU_UK.pdf',
				kind: 'paper'
			},
			{
				label: 'Ads dataset (Hugging Face)',
				href: 'https://huggingface.co/datasets/aatman/gambling-ads',
				kind: 'data'
			}
		]}
	>
		{#snippet art()}
			<div class="tri" aria-hidden="true">
				<figure class="t sq ink-card">
					<img src={media(acts[0].img)} alt="" width="500" height="500" />
					<span class="where ui">1 · India · Meta ad</span>
				</figure>
				<figure class="t sq ink-card">
					<img src={media(acts[1].img)} alt="" width="600" height="600" />
					<span class="where ui">2 · Spain · Meta ad</span>
				</figure>
				<figure class="t wide-t ink-card">
					<img src={media(acts[2].img)} alt="" width="720" height="402" />
					<span class="where ui">3 · US · CNN news graphic</span>
				</figure>
			</div>
		{/snippet}
	</StoryHead>
	<StoryNav
		items={[
			{ href: '#studies', label: 'Three studies' },
			{ href: '#pitch', label: 'Ad narratives' },
			{ href: '#rules', label: 'Data and regulation' },
			{ href: '#papers', label: 'Publications' }
		]}
	/>

	<article class="flow prose">
		<p class="lede">
			<!-- prettier-ignore -->
			Online betting and gambling are linked to
			<span class="highlight hot">financial loss, debt stress and addictive use</span>. The ecosystem is
			difficult to quantify because recruitment and harm are observed in different places: users are
			acquired through promotion on social media and television, while harms become visible later,
			inside apps and in user complaints.
		</p>
		<p>
			Each study uses a different public record. In India, we link Meta ads and organic Instagram
			posts to Google Play reviews. In the EU and the UK, the
			<span class="highlight cool">Digital Services Act ad repository</span> reports who each ad reached.
			In the United States, the Internet Archive’s TV News Archive keeps a frame of every CNN broadcast
			every 30 seconds.
		</p>
		<div class="wide">
			<InkScenes scene="three-screens" />
		</div>
	</article>

	<section class="acts" id="studies" aria-label="The three acts">
		{#each acts as a, i (a.key)}
			{@const s = stories[a.key]}
			<article class="act card" class:flip={i % 2 === 1}>
				<div class="pic" class:tvpic={a.key === 'tv'}>
					<Img src={a.img} width={a.w} height={a.h} alt={a.alt} caption={a.caption} />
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

	<section class="flow pitch" id="pitch">
		<header class="section-head prose">
			<span class="kicker">Persuasive frames</span>
			<h2>Betting presented as easy money</h2>
			<p>
				The “Easy Money” narrative is present in over 99% of annotated Meta ads in India, and in 97%
				of EU and 95% of UK gambling ads. Click any ad to enlarge it.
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
			<h2 id="rules">Rules, data sources and what each can see</h2>
		</header>
		<p>
			In India, gambling is regulated primarily at the state level, many platforms position
			themselves as “games of skill”, and offshore operators target Indian users from outside
			jurisdiction. In Europe, operators are licensed and each country sets its own limits on
			advertising. In the United States, prediction markets are regulated federally as financial
			contracts, outside most state gambling law.
		</p>
		<p>
			In each market, the rules address a different point from where exposure happens. Platform
			policies govern what an advertiser selects, while the delivery system decides who sees the ad.
			Advertising rules govern ads, while promotion shifts to surrogate pages, tipster channels and
			news coverage.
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
						<td data-market="India">An illicit market; Meta’s policies prohibit the ads</td>
						<td data-market="Europe &amp; UK">Licensed operators; national bans and age floors</td>
						<td data-market="US television">Prediction markets regulated as financial contracts</td>
					</tr>
					<tr>
						<th>Where we looked</th>
						<td data-market="India">Meta Ad Library, Instagram hashtags, Google Play reviews</td>
						<td data-market="Europe &amp; UK">
							Meta Ad Library, with reach by country, age and sex
						</td>
						<td data-market="US television">Internet Archive TV News Archive, every 30 seconds</td>
					</tr>
					<tr>
						<th>What it shows</th>
						<td data-market="India">The pitch, and the harm people report afterwards</td>
						<td data-market="Europe &amp; UK">Who the platform delivered each ad to</td>
						<td data-market="US television">How often odds appear, and in what role</td>
					</tr>
					<tr>
						<th>What it misses</th>
						<td data-market="India">Reach; anyone who never writes a review</td>
						<td data-market="Europe &amp; UK">Clicks, deposits, losses</td>
						<td data-market="US television">Other networks (for now); what viewers do next</td>
					</tr>
				</tbody>
			</table>
		</div>
	</figure>

	<section class="flow prose">
		<header class="section-head">
			<span class="kicker">Papers</span>
			<h2 id="papers">Publications</h2>
		</header>
		<ul class="pubs">
			{#each pubs as p (p.title)}
				{@const showSt =
					p.status !== 'published' &&
					!p.venue.toLowerCase().startsWith(statusLabel[p.status].toLowerCase())}
				<li>
					<a href={p.href}>{p.title}</a>
					<span class="ui muted">{p.authors}. {p.venue}.</span>
					<span class="badges">
						{#if p.award}<Stamp size="sm" tone="award">{p.award}</Stamp>{/if}
						{#if showSt}<Stamp size="sm" tone="ink">{statusLabel[p.status]}</Stamp>{/if}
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
		gap: 0.75rem;
		max-width: 26rem;
		margin: 0 auto;
	}
	.t {
		--ink-card-bg: #14171c;
		margin: 0;
		display: flex;
		flex-direction: column;
	}
	.t img {
		display: block;
		width: 100%;
		height: auto;
		object-fit: contain;
		border-radius: 6px 6px 0 0;
	}
	.sq img {
		aspect-ratio: 1;
	}
	.wide-t {
		grid-column: span 2;
	}
	.wide-t img {
		aspect-ratio: 16 / 9;
	}
	.where {
		display: block;
		padding: 0.25rem 0.55rem 0.28rem;
		background: var(--ink-paper);
		border-top: 1.5px solid var(--ink-line);
		border-radius: 0 0 6px 6px;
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

	@media (max-width: 46rem) {
		.compare .ledger {
			min-width: 0;
			display: block;
		}
		.compare .ledger thead {
			position: absolute;
			width: 1px;
			height: 1px;
			overflow: hidden;
			clip: rect(0, 0, 0, 0);
		}
		.compare .ledger tbody {
			display: grid;
			gap: 0.85rem;
		}
		.compare .ledger tr {
			display: grid;
			border-top: 1px solid var(--rule);
			gap: 0.3rem;
		}
		.compare .ledger th {
			display: block;
			border: 0;
			padding: 0.5rem 0 0.15rem;
		}
		.compare .ledger td {
			display: grid;
			grid-template-columns: 5.7rem minmax(0, 1fr);
			gap: 0.6rem;
			padding: 0.4rem 0;
			border: 0;
			font-size: 0.9rem;
		}
		.compare .ledger td:before {
			content: attr(data-market);
			font-weight: 750;
			color: var(--accent-text);
			font-size: 0.75rem;
		}
	}
</style>
