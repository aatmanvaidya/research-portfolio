<script lang="ts">
	import Library from '@lucide/svelte/icons/library-big';
	import ScanEye from '@lucide/svelte/icons/scan-eye';
	import Search from '@lucide/svelte/icons/search';
	import UsersRound from '@lucide/svelte/icons/users-round';
	import Globe from '@lucide/svelte/icons/globe';
	import AdWall from '#lib/charts/europe/AdWall.svelte';
	import AgeCurves from '#lib/charts/europe/AgeCurves.svelte';
	import EuropeMap from '#lib/charts/europe/EuropeMap.svelte';
	import ExposureGrid from '#lib/charts/europe/ExposureGrid.svelte';
	import GapBar from '#lib/charts/europe/GapBar.svelte';
	import HarmLine from '#lib/charts/europe/HarmLine.svelte';
	import Ladder from '#lib/charts/europe/Ladder.svelte';
	import MaleShareHist from '#lib/charts/europe/MaleShareHist.svelte';
	import PgsiPyramid from '#lib/charts/europe/PgsiPyramid.svelte';
	import R2Steps from '#lib/charts/europe/R2Steps.svelte';
	import SameCreative from '#lib/charts/europe/SameCreative.svelte';
	import AdGallery, { type GalleryItem } from '#lib/components/AdGallery.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import StepFlow from '#lib/components/StepFlow.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import ActNav from '../ActNav.svelte';
	import europe from '#lib/data/europe.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.title.startsWith('Auditing Gambling Ads'))!;
	const H = europe.hist;
	const B = europe.banned;
	const E = europe.elsewhere;

	const NAMES: Record<string, string> = Object.fromEntries(europe.map.map((m) => [m.id, m.name]));
	const G = europe.gallery as Record<string, (typeof europe.gallery)[keyof typeof europe.gallery]>;
	const reach = (n: number) =>
		n >= 1e6 ? `${(n / 1e6).toFixed(1)} million` : n.toLocaleString('en-GB');
	const meta = (id: string, extra = '') => {
		const a = G[id];
		const bits = [
			NAMES[a.country] ?? a.country,
			`${reach(a.reach)} accounts`,
			a.male !== null ? `${Math.round(a.male * 100)}% men` : ''
		];
		if (extra) bits.push(extra);
		return bits.filter(Boolean).join(' · ');
	};
	const item = (
		id: string,
		o: Partial<GalleryItem> & { alt: string },
		extra = ''
	): GalleryItem => ({
		src: `media/europe/${id}.webp`,
		who: G[id].page,
		meta: meta(id, extra),
		...o
	});

	const banned: GalleryItem[] = [
		item(
			'727855305828705',
			{
				alt: 'NetBetNews.it ad: athletes from several sports around a man holding a football',
				tag: 'Italy · banned'
			},
			'running since Oct 2023'
		),
		item(
			'1911628112782346',
			{
				alt: 'bwin.tv ad: Serie A players celebrating a goal',
				tag: 'Italy · banned',
				english: '“Relive the historic goals of Serie A!” (translated from Italian)'
			},
			'targeted at men'
		),
		item('998777971395448', {
			alt: 'Gold ad reading Bonus di benvenuto e giri gratis',
			tag: 'Italy · banned',
			english: '“Welcome bonus and free spins. 18+, play responsibly.” (translated from Italian)'
		}),
		item(
			'819838667780344',
			{
				alt: 'bwin.tv video: football match footage inside a branded frame',
				video: 'media/europe/819838667780344.mp4',
				tag: 'Italy · banned'
			},
			'targeted at men'
		),
		item('572160782633617', {
			alt: 'bwin.tv ad offering two tickets to the Belgian Supercup',
			tag: 'Belgium · banned',
			english: 'In English in the original: “Win 2 tickets, Supercup.”'
		}),
		item('1472753031095687', {
			alt: 'Holland Casino Valkenburg building, with an offer of 250 free spins',
			tag: 'Belgium · banned',
			english:
				'“Holland Casino Valkenburg is now officially online. 250 free spins for all new players.” (translated from Dutch)'
		})
	];

	const promises: GalleryItem[] = [
		item(
			'1230401368686724',
			{
				alt: 'Video of a streamer reacting to a slot game, with a deposit offer',
				video: 'media/europe/1230401368686724.mp4',
				english: '“Deposit €50, cash out €10,000.” (translated from French)'
			},
			`${Math.round(G['1230401368686724'].young * 100)}% aged 18–24`
		),
		item(
			'1477128230271689',
			{
				alt: 'Slot machine reels with 375 free spins offered to new players',
				english: 'In English in the original: “375 free spins to all new players.”'
			},
			'aimed at ages 25–48'
		),
		item('1246052424159339', {
			alt: 'An image of Elon Musk next to an Amazon slots logo, offering free spins without deposit',
			tag: 'Fake endorsement',
			tagTone: 'ink',
			english: '“200 free spins + €1,500 free. No deposit.” (translated from Italian)'
		}),
		item('905400228859270', {
			alt: 'Cartoon of Jeff Bezos promoting an Amazon Casino with three ticked promises',
			tag: 'Fake endorsement',
			tagTone: 'ink',
			english:
				'“Why do I play at Amazon Casino every day? … Better than a normal job, fast payouts guaranteed.” (translated from Italian)'
		}),
		item('3184155851786825', {
			alt: 'Video: a likeness of Cristiano Ronaldo holding a phone showing a crash game and a €5,000 bonus',
			video: 'media/europe/3184155851786825.mp4',
			tag: 'Synthetic likeness',
			tagTone: 'ink',
			english: 'On the phone: the crash game “Chicken Road” and “User selected bonus: €5,000”.'
		})
	];

	const pipeline = [
		{
			icon: Search,
			title: 'Search',
			text: '110 gambling keywords in EU languages and 98 for the UK, run against Meta’s Ad Library.'
		},
		{
			icon: Library,
			title: 'Collect',
			text: 'Every matching ad delivered from April 2025 to March 2026, with its media and targeting.'
		},
		{
			icon: ScanEye,
			title: 'Read the creative',
			text: 'A vision-language model labels product, message and synthetic media; 93% (EU) and 90% (UK) correct on 1,200 hand-checked ads.'
		},
		{
			icon: UsersRound,
			title: 'Measure the audience',
			text: 'Reach by country, age and sex for each ad, compared with who uses Facebook and Instagram.'
		}
	];

	const regions = [
		{ k: 'EU', ...E.eu, ads: europe.corpus.eu_ads },
		{ k: 'UK', ...E.uk, ads: europe.corpus.uk_ads },
		{ k: 'United States', ...E.us },
		{ k: 'Brazil', ...E.br }
	];
	const pct = (v: number) => `${Math.round(v * 100)}%`;
</script>

<svelte:head>
	<title>The algorithm picks the audience · Gambling ads in Europe · Aatman Vaidya</title>
	<meta
		name="description"
		content="An audit of 161,559 gambling ads on Facebook and Instagram in the EU and the UK: open targeting, yet delivery skews to men, steered by the creative; bans and age floors leak."
	/>
</svelte:head>

<div class="t-betting">
	<ActNav current="europe" />

	<StoryHead
		kicker="Act two · Europe and the UK"
		title="The algorithm picks the audience"
		dek="European rules say whom gambling companies may target. On Facebook and Instagram, targeting only decides who is eligible; Meta’s delivery system decides who actually sees the ad. We audited 161,559 gambling ads, seen 1.43 billion times, to find out who that turns out to be."
		byline="Aatman Vaidya and Kiran Garimella · Under review at ACM FAccT 2027"
		stamps={[{ text: 'Under review' }, { text: '1.43 billion exposures', tone: 'ink' }]}
	>
		{#snippet art()}
			<div class="pair">
				<figure>
					<Img
						src="media/europe/1086090937061311.webp"
						alt="Spanish tipster ad: AI for sports betting, ChatGPT plus bet365 equals money"
						caption="BetSimple, Spain. Open to every gender and adult age. 38,579 accounts reached, 97% men, 38% aged 18–24."
					/>
					<figcaption>
						<Stamp tone="neel" size="lg">97% men</Stamp>
						<span class="ui">BetSimple · Spain</span>
					</figcaption>
				</figure>
				<figure>
					<Img
						src="media/europe/1619772872561586.webp"
						alt="French casino ad for a bingo evening"
						caption="Pasino Partouche, France. Open to every gender and adult age. 46,088 accounts reached, 27% men."
					/>
					<figcaption>
						<Stamp size="lg">73% women</Stamp>
						<span class="ui">Pasino · France</span>
					</figcaption>
				</figure>
				<p class="pair-note ui">Same settings on both: every gender, ages 18 to 65+</p>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			Both ads above ran with the same settings: every gender, every adult age. The first, from a
			Spanish tipster channel selling “AI for sports betting”, reached 38,579 accounts, 97 percent
			of them men. The second, a bingo night at a French casino, reached 46,088, and almost three in
			four were women. Neither advertiser asked for that split in the settings the library shows.
		</p>
		<p>
			Europe regulates gambling advertising more tightly than almost anything else sold online.
			Dutch law requires at least 95 percent of an online gambling ad’s audience to be 24 or older.
			The UK advertising code limits paid social ads to people over 25. Italy and Belgium ban
			gambling ads outright. Each of these rules is about targeting: whom the advertiser may pick.
			On platforms that optimise delivery, the advertiser only draws the outer fence.
		</p>
		<p>
			The EU’s Digital Services Act gave us a way to see inside it. Very large platforms must keep a
			public library of every ad they show in the EU, with how many accounts each ad reached by
			country, age and sex. Meta keeps the same records for the UK. Between April 2025 and March
			2026 we collected <strong>127,004 gambling ads in the EU and 34,555 in the UK</strong>, from
			7,925 advertiser networks.
		</p>

		<figure class="fig wide">
			<p class="fig-title">From the ad library to an audience</p>
			<StepFlow steps={pipeline} />
		</figure>

		<header class="section-head">
			<span class="kicker">1 · Who is reached</span>
			<h2>Leave the door open, and men walk in</h2>
		</header>
		<p>
			Most gambling advertisers barely narrow their audience. A third of EU ads and 43 percent of UK
			ads were open to every gender and every adult age. If delivery simply followed who uses the
			platforms, these ads would reach about as many women as men: 47 percent of adult Facebook and
			Instagram users in these countries are men.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Nearly every ad open to everyone still reached mostly men</p>
			<p class="fig-sub">
				Ads open to all genders and ages 18–65+ that reached at least 300 accounts, by the share of
				men among those accounts
			</p>
			<MaleShareHist />
			<p class="fig-note">
				{H.EU.ads.toLocaleString('en-GB')} EU and {H.UK.ads.toLocaleString('en-GB')} UK ads. Source: Meta
				Ad Library (DSA Article 39), April 2025 to March 2026; platform users from NapoleonCat.
			</p>
		</figure>

		<p>
			Across all ads, gambling advertising reached <strong>
				73 percent men in the EU and 67 percent in the UK
			</strong>. Little of that comes from advertisers choosing men. When we split the excess over
			the user base, most of it appears inside settings that were open to everyone.
		</p>

		<figure class="fig">
			<p class="fig-title">Most of the skew appears where nobody asked for it</p>
			<p class="fig-sub">
				Share of men among all gambling-ad exposures, split by where the excess over users comes
				from
			</p>
			<GapBar />
		</figure>

		<p>
			Splitting by age shows who carries the load. In the EU, men aged 25 to 34 receive 1.78 times
			their share of users, and every male age group up to 64 is over-represented while every female
			group is under. The UK looks the same with one hole: 18 to 24 year olds, whom the UK’s 25+
			code is meant to protect, are barely reached. In the EU, ads open to everyone skew further
			towards young men, to 1.87 times their share.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Men between 25 and 44 see far more than their share</p>
			<p class="fig-sub">
				Each group’s share of delivered reach divided by its share of Facebook and Instagram users.
				1.0× means in proportion.
			</p>
			<ExposureGrid />
			<p class="fig-note">
				Hover a cell for its 95% interval (bootstrap over advertiser networks).
			</p>
		</figure>

		<header class="section-head">
			<span class="kicker">2 · What decides the audience</span>
			<h2>First the advertiser, then the picture</h2>
		</header>
		<p>
			If targeting does not explain the skew, what does? The first answer is the advertiser. A
			single brand, bwin, accounts for a fifth of all EU exposures; in the UK, bet365 alone is a
			third. Among the twelve largest networks, campaigns with identical open targeting range from
			64 to 88 percent men in the EU. Knowing which network ran an open-targeted ad explains about
			60 percent of the variation in who it reached.
		</p>
		<p>
			Within one advertiser, audiences still drift. We compared pairs of ads that ran at the same
			time, in the same country, with the same disclosed targeting, and measured how far apart their
			audiences were.
		</p>

		<figure class="fig">
			<p class="fig-title">
				Swapping the creative moves the audience as much as swapping the advertiser
			</p>
			<p class="fig-sub">
				Average gap in male share between two concurrent ads with the same targeting in the same
				country, in percentage points
			</p>
			<Ladder />
		</figure>

		<p>
			Two copies of the same creative from the same advertiser differ by about 4 points, already
			three times what sampling noise would produce. Swap in another creative from the same
			advertiser and the gap nearly doubles. Two creatives from one advertiser, run side by side
			with the same settings, can reach audiences almost as different as two unrelated companies’.
		</p>
		<p>
			The copies are where this is easiest to see. Advertisers often upload one picture or video
			many times, as separate ads with identical settings. Each copy is delivered on its own, and
			each ends up with its own crowd.
		</p>

		<figure class="fig wide">
			<p class="fig-title">One creative, many ads, many audiences</p>
			<p class="fig-sub">
				Copies of the same creative, each run as a separate open-targeted ad in one country and
				reaching at least 5,000 accounts
			</p>
			<SameCreative />
		</figure>

		<figure class="fig full exhibit">
			<div class="exhibit-in">
				<p class="fig-title">Same open settings, very different crowds</p>
				<p class="fig-sub">
					Twelve ads from the corpus, all open to every gender and adult age, each reaching more
					than 30,000 accounts. The bar is the share of men reached; the dashed tick marks the share
					of men among users. Click any ad to enlarge it.
				</p>
				<AdWall />
			</div>
		</figure>

		<p>
			The pattern holds across the corpus. With advertiser and context held fixed, sports imagery
			and prediction charts push delivery towards men, while slot reels, casino art and cartoon
			graphics pull it towards women. Tipster formats, with their odds tables and betting slips,
			reach 84 to 96 percent men. The most male ad above, a channel selling “AI” betting tips, also
			drew 38 percent of its audience from 18 to 24 year olds, close to three times the EU average.
		</p>

		<figure class="fig">
			<p class="fig-title">
				Within an advertiser, the creative explains five times more than the settings do
			</p>
			<p class="fig-sub">
				Out-of-sample R² for predicting an ad’s male share as we add information, on 54,361 EU and
				15,093 UK ads open to all genders
			</p>
			<R2Steps />
		</figure>

		<p>
			Targeting and context alone explain 14 percent of the variation in the EU. Adding the
			advertiser lifts that to 43 percent. Broad product labels, such as “casino” or “sports
			betting”, add almost nothing. The creative itself, represented as an image embedding, takes it
			to 54 percent, and within a single advertiser it raises the explained share from 4 to 21
			percent. The delivery system is reading the picture.
		</p>

		<header class="section-head">
			<span class="kicker">3 · What the ads promise</span>
			<h2>Easy money, free spins and borrowed faces</h2>
		</header>
		<p>
			Casino and slot games make up 78 percent of EU ads and 64 percent of UK ads; sports betting 14
			and 24 percent. Nearly all of them sell gambling as easy money (97 percent in the EU, 95 in
			the UK), and most play down the risk. Synthetic media appears in 4 percent of EU and 10
			percent of UK creatives, often as a celebrity who never agreed to appear.
		</p>

		<figure class="fig wide">
			<p class="fig-title">A sample of what ran</p>
			<p class="fig-sub">
				Click a picture to enlarge it, or a clip to play it. Numbers are adult accounts reached.
			</p>
			<AdGallery items={promises} cols={5} />
			<p class="fig-note">
				Amazon runs no casino; the “Amazon” slot apps above borrow its name and the likenesses of
				public figures. Clips are 8 to 15 second excerpts, without sound.
			</p>
		</figure>

		<header class="section-head">
			<span class="kicker">4 · Rules on paper</span>
			<h2>Bans, floors, and the people they miss</h2>
		</header>
		<p>
			Every country on the map below regulates gambling ads, in one of three ways: an outright ban
			(Italy under its 2018 Dignity Decree, Belgium since 2023, Bulgaria and Latvia; Finland
			reserves gambling for a state monopoly), limits on what ads may say or whom they may reach, or
			a licence requirement. Across the five restricted markets, Meta delivered
			<strong>
				{B.ads.toLocaleString('en-GB')} real-money gambling ads and {B.exposures_m} million exposures
			</strong>
			in a year. Almost all of them ({pct(B.explicit)}) came from ads that named the restricted
			country in their own targeting. Italy alone received {B.italy_m} million, which puts it fourth in
			the EU by volume.
		</p>

		<figure class="fig wide">
			<p class="fig-title">A ban does not empty the map</p>
			<p class="fig-sub">
				The rule in each country, and how many real-money gambling-ad exposures reached its adult
				Facebook and Instagram users. Hover, tap or tab to a country.
			</p>
			<EuropeMap />
			<p class="fig-note">
				Rules as summarised in the paper from national law and regulator guidance. “What we found”
				lines are the paper’s per-country compliance checks. Exposures are summed per-ad reach,
				excluding social-casino ads.
			</p>
		</figure>

		<p>
			Regulators’ blocklists catch almost none of it. Matching landing pages against the Italian,
			Belgian, Polish and Lithuanian lists covers less than half a percent of exposures. In Italy,
			two entities, bwin.tv and NetBet_News, produce more than half of all exposures. In Belgium, a
			third of the reach comes from disposable clusters of five or more coordinated pages.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Ads delivered where gambling ads are banned</p>
			<p class="fig-sub">
				Real-money gambling ads in Italy and Belgium, with the accounts each reached there and
				beyond
			</p>
			<AdGallery items={banned} cols={3} />
		</figure>

		<p>
			Age rules work, in a narrow sense. Fewer than 0.01 percent of exposures reach 13 to 17 year
			olds, and ads with a 25+ floor deliver essentially nothing to 18 to 24 year olds. The
			Netherlands meets its 95 percent rule in aggregate: young adults get 0.19 of their share of
			users, the lowest in the EU. Even so, an estimated quarter of Dutch campaigns break the
			threshold. The market complies because a few large operators set conservative floors.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Age floors push the exposure up a decade</p>
			<p class="fig-sub">
				Share of reach divided by share of users, by age band. Grey: every other market with over a
				million accounts reached.
			</p>
			<AgeCurves />
		</figure>

		<p>
			The exposure does not disappear; it moves. In both the Netherlands and the UK, reach among 25
			to 44 year olds rises above every other European market. Does that protect anyone? The
			Gambling Survey for Great Britain measures problem gambling with the PGSI scale, where a score
			of 8 or more marks a problem gambler. Men aged 25 to 34 score 8+ as often as men aged 18 to 24
			(6.3 and 6.1 percent), and they are the group UK gambling ads reach most.
		</p>

		<figure class="fig wide">
			<p class="fig-title">The group with the most problem gamblers gets the most ads</p>
			<p class="fig-sub">
				UK gambling-ad exposure and share of adults by sex and age, with each group’s rate of
				problem gambling
			</p>
			<PgsiPyramid />
			<p class="fig-note">
				Exposure shares from the UK corpus; adult population and PGSI 8+ rates from the Gambling
				Survey for Great Britain 2025.
			</p>
		</figure>

		<p>
			Men aged 25 to 34 are 8 percent of UK adults and receive 24 percent of UK gambling-ad
			exposures. Weighting every group’s exposure by its problem-gambling rate gives one number: UK
			gambling ads put 43 percent more exposure on problem gambling than an even spread across
			adults would. Ads aimed at men alone reach 68 percent more.
		</p>

		<figure class="fig">
			<p class="fig-title">Raising the age floor barely changes who is at risk</p>
			<p class="fig-sub">
				Harm Alignment Index for UK gambling ads under hypothetical age floors. Above 1.0, exposure
				is concentrated on higher-risk groups.
			</p>
			<HarmLine />
		</figure>

		<p>
			A 25+ floor on every ad would take the index from 1.43 to 1.38. Only a floor of 35 brings it
			below parity.
		</p>
		<p>
			Meta also says gambling advertisers must be licensed. Where public registers let us check,
			unverified operators still accounted for 14.9 percent of UK exposures and 29.4 percent in
			Spain. On 19 January 2026 the UK Gambling Commission warned that Meta was running ads for
			casinos that evade GamStop, the national self-exclusion scheme. Over the next two months, 13
			new ads promising casinos “not on GamStop” launched anyway, from five pages.
		</p>

		<aside class="elsewhere card">
			<p class="kicker"><Globe class="icon" aria-hidden="true" /> Beyond Europe</p>
			<p>
				We ran the same keyword collection in the United States and Brazil, and annotated those ads
				with the same model and labels. The content looks alike: casino games lead everywhere, and
				nearly every ad sells easy money. What we cannot compare is delivery. Meta publishes
				audience breakdowns mostly for ads shown in Europe, so who sees gambling ads in the US and
				Brazil stays hidden.
			</p>
			<div class="cmp" role="table" aria-label="Gambling ad content by region">
				<div class="cmp-h ui" role="row">
					<span role="columnheader">Region</span>
					<span role="columnheader">Casino and slots</span>
					<span role="columnheader">Sells easy money</span>
				</div>
				{#each regions as r (r.k)}
					<div class="cmp-r" role="row">
						<span class="ui rk" role="cell">
							{r.k}<small>{r.ads.toLocaleString('en-GB')} ads</small>
						</span>
						<span class="cb" role="cell">
							<i style:width={pct(r.casino)}></i><b class="ui">{pct(r.casino)}</b>
						</span>
						<span class="cb" role="cell">
							<i class="em" style:width={pct(r.easy_money)}></i><b class="ui">
								{pct(r.easy_money)}
							</b>
						</span>
					</div>
				{/each}
			</div>
		</aside>

		<header class="section-head">
			<span class="kicker">5 · What it means</span>
			<h2>Audit the delivery, not the targeting</h2>
		</header>
		<p>
			Rules written around targeting ask the wrong party the wrong question. Targeting is the lever
			advertisers adjust least: most run the same settings on every campaign. The audience is set by
			who the advertiser is and what the ad shows, and the platform’s optimiser turns that into who
			sees it. Oversight has to look at delivered reach.
		</p>
		<p>
			The ad library makes that possible, but only just. It publishes reach breakdowns but no policy
			flags, violation markers or takedown notices. Ads in banned markets run for a median of two
			days, exactly as long as anywhere else, so enforcement and ordinary churn look the same from
			outside. Prohibited advertising was still running when our collection ended, with
			{B.new_ads_march_it.toLocaleString('en-GB')} new ads in Italy and
			{B.new_ads_march_be.toLocaleString('en-GB')} in Belgium in March 2026 alone.
		</p>

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<h3>Ads</h3>
			<p>
				Keyword searches of Meta’s Ad Library API in local languages, for ads delivered in the EU
				and the UK between 1 April 2025 and 31 March 2026. Non-gambling ads were filtered out. For
				each remaining ad we downloaded the video or the first high-resolution image, and
				Qwen3-Omni-30B labelled it with 28 categories for product, messaging and media type; checks
				on 600 ads per region found 93 percent (EU) and 90 percent (UK) of labels correct. Each
				creative also has an image embedding and 42 zero-shot content scores. Pages were grouped
				into advertiser networks by shared payers, landing domains or page names.
			</p>
			<h3>Audiences</h3>
			<p>
				The library reports each ad’s reach by country, age band and sex. We sum per-ad reach as
				“exposures”, so one person who saw two ads counts twice. Platform users by country, age and
				sex come from NapoleonCat; problem-gambling prevalence from the Gambling Survey for Great
				Britain. Intervals come from a bootstrap over advertiser networks.
			</p>
			<h3>Same creative</h3>
			<p>
				Copies of a creative were matched with PDQ perceptual hashes: images within 2 of 256 bits of
				each other, and videos whose frames match in at least 95 percent of frames. The examples
				above show the copies that were open to every gender and adult age, delivered in one
				country, and reached at least 5,000 accounts there. Network letters are ordered by reach
				within each example.
			</p>
			<h3>Rules</h3>
			<p>
				Each country’s regime comes from its gambling law and regulator guidance, sorted into bans,
				content or audience limits, and licence requirements. Countries with under a million
				real-money exposures are shown but not assessed.
			</p>
			<h3>Limits</h3>
			<p>
				We see reach, not impressions, clicks or gambling. User counts are estimates. We cannot see
				advertisers’ custom or lookalike audiences, which the library does not disclose, and part of
				what we attribute to delivery may come from them. The analysis is observational: the
				creative predicts delivery, but we did not run our own ads.
			</p>
			<h3>Media on this page</h3>
			<p>
				Pictures and clips are the creatives from the Ad Library records, resized; clips are short
				excerpts without sound. Ads that are not in English carry an English translation.
			</p>
		</section>
	</article>

	<StoryEnd next={['tv', 'india', 'uliDataset']}>
		<PaperBox
			{pub}
			note="Figures on this page are recomputed from the paper’s replication data or quoted from the manuscript under review."
		/>
	</StoryEnd>
</div>

<style>
	.pair {
		position: relative;
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 1rem;
		max-width: 30rem;
		margin: 0 auto;
	}
	.pair figure {
		margin: 0;
	}
	.pair :global(img) {
		aspect-ratio: 4 / 5;
		object-fit: cover;
		object-position: top;
		border-radius: var(--radius);
		box-shadow: var(--shadow);
	}
	.pair figcaption {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0.4rem 0.6rem;
		margin-top: 0.6rem;
		font-size: 0.82rem;
		color: var(--ink-3);
	}
	.pair-note {
		grid-column: 1 / -1;
		margin: 0;
		font-size: 0.85rem;
		font-weight: 600;
		color: var(--ink-2);
		text-align: center;
		padding-top: 0.4rem;
		border-top: 1px dashed var(--rule);
	}
	.exhibit {
		background: var(--paper-2);
		border-top: 1px solid var(--rule-2);
		border-bottom: 1px solid var(--rule-2);
		padding: 2rem 0 2.5rem;
	}
	.exhibit-in {
		max-width: 64rem;
		margin: 0 auto;
		padding: 0 1.25rem;
	}
	.elsewhere {
		margin: 2.25rem 0 1rem;
		padding: 1.1rem 1.25rem 1.2rem;
		box-shadow: none;
		background: var(--paper-2);
		border: 0;
	}
	.elsewhere .kicker {
		display: flex;
		align-items: center;
		gap: 0.4em;
		margin: 0 0 0.4rem;
	}
	.elsewhere > p {
		font-size: 1rem;
		margin: 0 0 1rem;
	}
	.cmp-h,
	.cmp-r {
		display: grid;
		grid-template-columns: 8.5rem 1fr 1fr;
		gap: 0.8rem;
		align-items: center;
	}
	.cmp-h {
		font-size: 0.72rem;
		font-weight: 750;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--ink-3);
		padding-bottom: 0.3rem;
	}
	.cmp-r {
		padding: 0.3rem 0;
		border-top: 1px solid var(--rule);
	}
	.rk {
		font-weight: 700;
		font-size: 0.9rem;
		display: flex;
		flex-direction: column;
	}
	.rk small {
		font-weight: 500;
		font-size: 0.75rem;
		color: var(--ink-3);
	}
	.cb {
		position: relative;
		display: flex;
		align-items: center;
		gap: 0.4rem;
		height: 1.2rem;
	}
	.cb i {
		display: block;
		height: 100%;
		max-width: calc(100% - 2.6rem);
		background: var(--cool-2);
		border-radius: 2px;
	}
	.cb i.em {
		background: var(--hot);
	}
	.cb b {
		font-size: 0.82rem;
	}
</style>
