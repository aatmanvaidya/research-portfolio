<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import '@fontsource-variable/ibm-plex-sans/wght.css';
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
	import EditorialSketch from '#lib/components/EditorialSketch.svelte';
	import InkScenes from '#lib/components/InkScenes.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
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

	const toc = [
		{ href: '#s-example', label: 'Same creative' },
		{ href: '#s-who', label: '1 · Who is reached' },
		{ href: '#s-what', label: '2 · What decides' },
		{ href: '#s-promises', label: '3 · What ads promise' },
		{ href: '#s-bans', label: '4 · Bans & age floors' },
		{ href: '#s-discuss', label: '5 · Discussion' },
		{ href: '#method', label: 'Methodology' }
	];
</script>

<svelte:head>
	<title>Auditing Gambling Ads on Meta in the EU and the UK · Aatman Vaidya</title>
	<meta
		name="description"
		content="An audit of 127,004 gambling ads in the EU and 34,555 in the UK on Facebook and Instagram: delivery reaches mostly young men even under open targeting, steered by the creative; bans and age floors fail to protect."
	/>
</svelte:head>

<div class="page t-europe">
	<ActNav current="europe" />
	<StoryHead
		kicker="Act two · Europe and the UK"
		title="Auditing Gambling Ads on Meta in the EU and the UK"
		dek="Two copies of the same Coral ad, launched on the same day with the same disclosed targeting, reached audiences that were 55% and 89% male. We audit how the audiences actually reached by gambling ads diverge from advertiser settings and legal safeguards."
		byline="Aatman Vaidya and Kiran Garimella"
		stamps={[
			{ text: 'Under review · ACM FAccT 2027' },
			{ text: '1.43 billion exposures', tone: 'ink' }
		]}
		links={[
			{ label: 'Read the paper', href: pub.href!, kind: 'paper' },
			{
				label: 'Dataset (Hugging Face)',
				href: 'https://huggingface.co/datasets/aatman/gambling-ads',
				kind: 'data'
			}
		]}
	>
		{#snippet art()}
			<div class="hero-pair">
				<div class="hero-sketch">
					<EditorialSketch
						kind="same-ad"
						label="Illustration of the same sports betting ad on two phones"
					/>
					<p class="fig-note">Illustration · identical creative</p>
				</div>
				<div class="pair-bars">
					<p class="kicker">Same creative · same advertiser · same day</p>
					{#each [europe.same.coral.ads[0], europe.same.coral.ads[5]] as ad}
						<div>
							<b>{Math.round(ad.male * 100)}% men</b><span class="pair-track">
								<i style:width={ad.male * 100 + '%'}></i>
							</span><small>{ad.reach.toLocaleString('en-GB')} accounts reached</small>
						</div>
					{/each}
					<p class="fig-note">Coral, UK · both open to all adult ages and genders.</p>
				</div>
			</div>
		{/snippet}
	</StoryHead>

	<StoryNav items={toc} />

	<div class="flow">
		<div class="wide">
			<ResearchSummary
				findings={[
					'73% of EU and 67% of UK exposures reached men, even when targeting was broadly open.',
					'Advertiser identity and creative content jointly explain substantial variation in delivered audiences.',
					'Bans and age floors do not necessarily prevent exposure among populations vulnerable to gambling harm.'
				]}
				note="161,559 ads · 1.43 billion summed per-ad exposures, April 2025–March 2026. Observational audit, not a randomized intervention."
			/>
		</div>
	</div>
	<section class="flow" id="s-example">
		<figure class="fig wide">
			<p class="fig-title">One creative, many ads, many audiences</p>
			<p class="fig-sub">
				Copies of the same creative, each run as a separate open-targeted ad in one country and
				reaching at least 5,000 accounts
			</p>
			<SameCreative />
		</figure>
	</section>
	<article class="flow prose">
		<p class="lede">
			We use Meta’s Ad Library to audit
			<strong>127,004 gambling ads in the EU and 34,555 in the UK</strong>, covering 1.43 billion
			exposures between April 2025 and March 2026. We find that gambling ads reach mostly
			<span class="highlight men">young men</span> (73% in the EU and 67% in the UK), even when advertisers
			leave targeting open to all genders and adult ages.
		</p>
		<p>
			Gambling advertising is among the most tightly regulated forms of commercial promotion in
			Europe. Dutch law requires that at least 95% of the audience of an online gambling ad is aged
			24 or older. The UK advertising industry code limits paid social media gambling promotions to
			users aged 25 and over.
			<!-- prettier-ignore -->
			<span class="highlight hot">Italy and Belgium prohibit gambling advertising outright</span>.
			On algorithmic advertising platforms, however, an ad’s audience is not chosen by the
			advertiser alone. Advertisers select broad eligibility criteria; the platform’s delivery
			system decides which accounts see an ad.
		</p>
		<p>
			Under Article 39 of the EU Digital Services Act, very large online platforms must keep a
			public repository with the content, run period, disclosed targeting and delivery of every ad
			shown in the EU. Meta’s Ad Library reports each ad’s reach broken down by country, age bracket
			and sex. Together, the campaigns we collected come from 7,925 advertiser networks.
		</p>

		<figure class="fig wide">
			<p class="fig-title">From the ad library to an audience</p>
			<StepFlow steps={pipeline} />
		</figure>

		<header class="section-head" id="s-who">
			<span class="kicker">1 · Who is reached</span>
			<h2>Delivery is heavily skewed toward young men</h2>
		</header>
		<p>
			Men receive <span class="highlight men">73.2% of exposures in the EU</span> and
			<span class="highlight men">67.2% in the UK</span>, roughly 2.7 and 2.0 men for every woman.
			Platform demographics do not explain this pattern: women make up a slight majority of adult
			Facebook and Instagram users in these countries.
		</p>
		<p>
			The skew emerges inside neutral targeting settings. Three-quarters of gambling ads (74% EU,
			79% UK) are open to all genders, and the unrestricted broad setting (all genders, 18–65+) is
			the single most common campaign choice. Ads that restricted neither gender nor age still
			deliver 69.0% male reach in the EU and 66.3% in the UK, against platform user baselines of
			47–48%.
		</p>

		<div class="wide">
			<InkScenes scene="delivery-gate" />
		</div>

		<figure class="fig wide">
			<p class="fig-title">94% of broad EU ads reach mostly men</p>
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
			This skew characterizes the typical broad ad rather than a small group of large campaigns. In
			the EU, 94% of broad ads reach a majority of men, and 90% do so in the UK. Nearly a third of
			them (28% EU, 31% UK) deliver over 80% of their reach to men, and a tail of campaigns (6% EU,
			9% UK) reaches more than 95% men despite setting no demographic exclusions.
		</p>
		<p>
			Because most campaigns leave targeting open, explicit targeting explains little of the
			aggregate male excess. Of the 25.6-point male excess in EU gambling exposures over user
			expectation,
			<!-- prettier-ignore -->
			<span class="highlight warm">disclosed gender targeting accounts for 3.6 points</span>,
			whereas
			<!-- prettier-ignore -->
			<span class="highlight cool">22.0 points emerge inside gender-neutral settings</span>.
		</p>

		<figure class="fig">
			<p class="fig-title">Most of the male excess emerges inside open settings</p>
			<p class="fig-sub">
				Share of men among all gambling-ad exposures, split by where the excess over users comes
				from
			</p>
			<GapBar />
		</figure>

		<p>
			The male concentration is steepest among young adults, reaching 77–78% at ages 18–34 in the EU
			and 78% at ages 18–24 in the UK. Relative to their platform presence, men aged 25–44 receive
			1.7 to 1.8 times their expected share of exposures in both regions, whereas women aged 25 and
			over receive 0.5 to 0.8 of theirs.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Men aged 25–44 receive 1.7 to 1.8 times their share</p>
			<p class="fig-sub">
				Each group’s share of delivered reach divided by its share of Facebook and Instagram users.
				1.0× means in proportion.
			</p>
			<ExposureGrid />
			<p class="fig-note">
				Hover a cell for its 95% interval (bootstrap over advertiser networks).
			</p>
		</figure>

		<header class="section-head" id="s-what">
			<span class="kicker">2 · What decides the audience</span>
			<h2>Advertiser identity, then the creative</h2>
		</header>
		<p>
			Advertising volume is concentrated among a small number of dominant operators. In the EU, a
			single betting brand, bwin, accounts for 20% of all exposures; in the UK, bet365 generates
			34%. Advertisers also rarely alter their disclosed targeting: among networks with at least
			five ads, 59% in the EU and 65% in the UK use a single targeting setting across all campaigns.
			Under identical broad targeting, campaigns from the twelve largest networks still range from
			64% to 88% male in the EU.
			<!-- prettier-ignore -->
			<span class="highlight">Advertiser identity alone explains over 60% of the variance</span> in delivered
			male share.
		</p>
		<p>
			At the same time, advertiser identity is not the whole story. To isolate where audience
			differences originate, we compared pairs of ads delivered in the same country, at the same
			time, under the same disclosed targeting.
		</p>

		<figure class="fig">
			<p class="fig-title">
				Swapping the creative moves the audience as much as swapping the advertiser
			</p>
			<p class="fig-sub">
				Mean absolute gap in male share between two concurrent ads with the same targeting in the
				same country, in percentage points
			</p>
			<Ladder />
		</figure>

		<p>
			Two parallel copies of the same creative, from the same advertiser, differ in male share by
			4.3 points in the EU and 4.7 in the UK, three times the sampling noise. Swapping the creative
			within the same advertiser and targeting setting increases the gap to 7.1 and 9.0 points.
			<!-- prettier-ignore -->
			<span class="highlight hot">Two distinct creatives from the same advertiser</span>, run with
			identical targeting in the same country, reach audiences almost as different as two unrelated
			operators.
		</p>
		<p>
			The matched Coral and bwin examples above illustrate this variation in actual delivered
			audiences.
		</p>

		<figure class="fig full exhibit">
			<div class="exhibit-in">
				<p class="fig-title">Same open settings, different audiences</p>
				<p class="fig-sub">
					Twelve ads from the corpus, all open to every gender and adult age, each reaching more
					than 30,000 accounts. The bar is the share of men reached; the dashed tick marks the share
					of men among users. Click any ad to enlarge it.
				</p>
				<AdWall />
			</div>
		</figure>

		<p>
			The creative predicts delivery beyond disclosed parameters. Holding advertiser identity and
			<!-- prettier-ignore -->
			campaign context fixed,     <span class="highlight men">sports imagery and prediction charts</span>
			shift delivery toward men, whereas
			<span class="highlight women">casino art, slot reels and cartoon graphics</span> pull delivery toward
			women. Tipster formats featuring odds tables and betting slips reach 84–96% men, compared to 68–69%
			for mainstream football brand campaigns.
		</p>

		<figure class="fig">
			<p class="fig-title">The creative embedding lifts out-of-sample R² to 0.54</p>
			<p class="fig-sub">
				Out-of-sample R² for predicting an ad’s male share as we add information, on 54,361 EU and
				15,093 UK ads open to all genders
			</p>
			<R2Steps />
		</figure>

		<p>
			Disclosed context alone explains 14% of male share variance in the EU and 10% in the UK.
			Incorporating the advertiser network lifts out-of-sample R² to 0.43 and 0.45; 28 high-level
			product and messaging labels add almost nothing, and the full creative embedding pushes it to
			0.54 and 0.55. Within advertisers, adding creative embeddings raises the explained share from
			4% to 21% in the EU. Advertiser identity and visual creative content together account for 58%
			(EU) and 62% (UK) of the variance without reference to targeting settings.
		</p>

		<header class="section-head" id="s-promises">
			<span class="kicker">3 · What the ads promise</span>
			<h2>Casino games, easy money and synthetic media</h2>
		</header>
		<p>
			Casino and slot games make up 78% of EU ads and 64% of UK ads; sports betting 14% and 24%.
			Nearly all of them present gambling as easy money (97% in the EU, 95% in the UK). Synthetic
			media appears in 4% of EU and 10% of UK creatives, often as a public figure who never agreed
			to appear.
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

		<aside class="principle wide">
			<p class="kicker">From parity to harm alignment</p>
			<h3>Equal exposure is not always a desirable outcome.</h3>
			<div class="principle-grid">
				<p>
					<b>Opportunity domains</b><br />Unequal delivery can exclude people from jobs or housing.
				</p>
				<p>
					<b>Harmful products</b><br />Making gambling-ad delivery equal could simply extend
					exposure to more people. The relevant question is whether reach is concentrated among
					higher-risk groups.
				</p>
			</div>
			<p class="fig-note">
				Our Harm Alignment Index weights each group’s delivered reach by its problem-gambling
				prevalence. <a href="#s-harm">Explore the index below →</a>
			</p>
		</aside>
		<header class="section-head" id="s-bans">
			<span class="kicker">4 · National rules and platform gatekeeping</span>
			<h2>Statutory bans and monopoly protections fail to prevent exposure</h2>
		</header>
		<p>
			Across Europe, gambling regulations include statutory advertising bans (Italy under its 2018
			Dignity Decree, Belgium since 2023, Bulgaria and Latvia), state monopoly protections
			(Finland), youth age thresholds and operator licensing regimes. Across the five restricted
			markets, Meta delivered
			<!-- prettier-ignore -->
			<span class="highlight hot">{B.ads.toLocaleString('en-GB')} real-money gambling ads and {B.exposures_m} million exposures</span>
			in the year to March 2026. These exposures reflect deliberate geographic targeting, with
			{pct(B.explicit)} coming from ads that explicitly named the restricted country in their settings.
			Italy is the fourth largest EU market in our dataset, with {B.italy_m} million real-money exposures.
		</p>

		<figure class="fig wide">
			<p class="fig-title">A ban does not empty the map</p>
			<p class="fig-sub">
				The rule in each country, and how many real-money gambling-ad exposures reached its adult
				Facebook and Instagram users. Hover, tap or tab to a country.
			</p>
			<EuropeMap examples={[...banned, ...promises]} />
			<p class="fig-note">
				Rules as summarised in the paper from national law and regulator guidance. “What we found”
				lines are the paper’s per-country compliance checks. Exposures are summed per-ad reach,
				excluding social-casino ads.
			</p>
		</figure>

		<p>
			Delivery in banned and monopoly jurisdictions concentrates within a few major entities and
			evasion networks. In Italy, two entities generate over half of all exposures, bwin.tv (36%)
			and NetBet_News (23%). In Belgium, delivery shifts to disposable page farms, clusters of five
			or more coordinated pages, which account for 34% of Belgian reach. Official regulatory
			blocklists capture a negligible fraction of this volume: under 0.5% of exposures in each
			market.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Ads delivered where gambling ads are banned</p>
			<p class="fig-sub">
				Real-money gambling ads in Italy and Belgium, with the accounts each reached there and
				beyond
			</p>
			<AdGallery items={banned} cols={3} />
		</figure>

		<h3>Age restrictions produce aggregate compliance but displace risk</h3>
		<p>
			Meta enforces statutory age restrictions strictly at the platform boundary. Fewer than 0.01%
			of exposures reach users aged 13–17, and ads with a 25+ floor deliver less than 0.001% of
			reach to 18–24-year-olds. In the Netherlands, the market meets the 95% rule in aggregate, but
			an estimated 24.8% of Dutch ads exceed the statutory threshold. The market achieves aggregate
			compliance only because several dominant operators set conservative age floors.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Age floors displace exposure to the next age band</p>
			<p class="fig-sub">
				Share of reach divided by share of users, by age band. Grey: every other market with over a
				million accounts reached.
			</p>
			<AgeCurves />
		</figure>

		<p>
			Age floors do not eliminate youth exposure so much as displace it to adjacent age groups. In
			both the Netherlands and the UK, reach drops sharply at ages 18–24, but surges above every
			other European market between ages 25 and 44. Men aged 25–34 experience virtually identical
			<!-- prettier-ignore -->
			rates of problem gambling to men aged 18–24 (<span class="highlight men">6.3% and 6.1%</span>, PGSI
			score of 8 or more in the Gambling Survey for Great Britain).
		</p>

		<figure class="fig wide">
			<p class="fig-title">Men aged 25–34 receive the most UK gambling-ad exposure</p>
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
			We define a Harm Alignment Index that weights each group’s share of exposure by its rate of
			problem gambling; 1.0 denotes demographic parity. Across all UK gambling ads, the index is
			<!-- prettier-ignore -->
			<span class="highlight hot">1.43</span>: 43% higher exposure to problem gambling than
			population parity. Registered operators’ campaigns using a 25+ floor yield 1.41, virtually
			identical to campaigns with lower age floors.
		</p>

		<figure class="fig" id="s-harm">
			<p class="fig-title">A 25+ floor barely changes the index</p>
			<p class="fig-sub">
				Harm Alignment Index for UK gambling ads under hypothetical age floors. Above 1.0, exposure
				is concentrated on higher-risk groups.
			</p>
			<HarmLine />
		</figure>

		<p>
			Mandating a 25+ floor across all UK gambling ads would barely shift the index, from 1.43 to
			1.38, and only an age floor of 35 brings delivery below population parity. Shifting exposures
			away from 18–24-year-olds simply redirects delivery to an equally vulnerable group.
		</p>
		<p>
			Meta requires gambling advertisers to obtain written authorization and demonstrate licensing
			before running ads. In practice, unverified entities account for 14.9% of exposures in the UK
			and 29.4% in Spain, where public registers allow verification. In January 2026, the UK
			Gambling Commission publicly warned that Meta was running ads for black-market casinos that
			evade GamStop, the national self-exclusion scheme. Over the next two months, 13 new ads across
			five pages launched using “not on GamStop” in their creative text or page name.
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

		<header class="section-head" id="s-discuss">
			<span class="kicker">5 · Discussion</span>
			<h2>Delivery, not targeting, as the object of regulation</h2>
		</header>
		<p>
			Statutory advertising regulations across Europe are written around advertiser choice,
			specifying who may be targeted, at what age and in which jurisdictions. On algorithmic
			platforms, targeting settings only establish account eligibility, while delivery algorithms
			select the audience. Targeting settings are the lever advertisers adjust least; audience
			delivery is governed primarily by advertiser identity and creative content.
		</p>
		<p>
			Audits of algorithmic delivery began in employment, housing and credit, where harm is
			exclusion and the regulatory goal is demographic parity. Gambling is the opposite case:
			<!-- prettier-ignore -->
			<span class="highlight hot">harm is inclusion</span>, falling on the users that delivery
			algorithms prioritize. Demanding parity would imply expanding gambling ads to women and older
			groups. Accountability for harmful products needs governance based on
			<!-- prettier-ignore -->
			<span class="highlight">harm-weighted exposure</span>.
		</p>
		<p>
			The Ad Library makes this audit possible, but only just. It provides no policy flags,
			violation markers or takedown notices. Campaigns in banned markets run for a median of two
			days, the same as in permissive jurisdictions, making regulatory intervention
			indistinguishable from normal advertiser churn. Prohibited advertising continued through the
			end of the collection period, with {B.new_ads_march_it.toLocaleString('en-GB')} new ads in Italy
			and {B.new_ads_march_be.toLocaleString('en-GB')} in Belgium in March 2026 alone.
		</p>

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<h3>Ads</h3>
			<p>
				Keyword searches of Meta’s Ad Library API in local languages, for ads delivered in the EU
				and the UK between 1 April 2025 and 31 March 2026. Non-gambling ads were filtered out. For
				each remaining ad we downloaded the video or the first high-resolution image, and
				Qwen3-Omni-30B labelled it with 28 categories for product, messaging and media type; checks
				on 600 ads per region found 93% (EU) and 90% (UK) of labels correct. Each creative also has
				an image embedding and 42 zero-shot content scores. Pages were grouped into advertiser
				networks by shared payers, landing domains or page names.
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
				each other, and videos whose frames match in at least 95% of frames. The examples above show
				the copies that were open to every gender and adult age, delivered in one country, and
				reached at least 5,000 accounts there. Network letters are ordered by reach within each
				example.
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
	.hero-pair {
		display: grid;
		grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr);
		gap: 0.8rem;
		align-items: center;
		background: var(--card);
		padding: 0.8rem;
		border: 1px solid var(--rule);
		border-radius: 6px;
	}
	.hero-sketch {
		text-align: center;
	}
	.hero-sketch p {
		margin: 0.15rem 0 0;
	}
	.pair-bars {
		display: grid;
		gap: 0.65rem;
		min-width: 0;
	}
	.pair-track {
		display: block;
		height: 12px;
		background: var(--women);
		overflow: hidden;
		border-radius: 2px;
	}
	.pair-track i {
		display: block;
		height: 100%;
		background: var(--men);
	}
	.pair-bars b {
		font-family: var(--f-head);
		font-size: 1.15rem;
	}
	.pair-bars small {
		font-size: 0.78rem;
		color: var(--ink-2);
	}
	.pair-bars p {
		margin: 0;
	}
	.principle {
		border-block: 1px solid var(--rule);
		padding: 1.2rem 0;
	}
	.principle h3 {
		margin: 0.35rem 0 0.75rem;
	}
	.principle-grid {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 1rem;
	}
	.principle-grid p {
		margin: 0;
		border-left: 3px solid var(--accent);
		padding-left: 0.75rem;
	}
	@media (max-width: 35rem) {
		.hero-pair {
			grid-template-columns: 1fr;
		}
		.hero-sketch {
			max-width: 15rem;
			margin-inline: auto;
		}
		.principle-grid {
			grid-template-columns: 1fr;
		}
	}

	.section-head,
	.methodology h2 {
		scroll-margin-top: 5.4rem;
	}
	.exhibit {
		background: var(--accent-soft);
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
		background: var(--card);
		border: 1px solid var(--rule);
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
