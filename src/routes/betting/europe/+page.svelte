<script lang="ts">
	import AdWall from '#lib/charts/europe/AdWall.svelte';
	import AgeCurves from '#lib/charts/europe/AgeCurves.svelte';
	import ExposureGrid from '#lib/charts/europe/ExposureGrid.svelte';
	import GapBar from '#lib/charts/europe/GapBar.svelte';
	import HarmLine from '#lib/charts/europe/HarmLine.svelte';
	import Ladder from '#lib/charts/europe/Ladder.svelte';
	import MaleShareHist from '#lib/charts/europe/MaleShareHist.svelte';
	import R2Steps from '#lib/charts/europe/R2Steps.svelte';
	import TileMap from '#lib/charts/europe/TileMap.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import ActNav from '../ActNav.svelte';
	import europe from '#lib/data/europe.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.title.startsWith('Auditing Gambling Ads'))!;
	const H = europe.hist;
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
				<figure class="pol a">
					<span class="tape" style="top:-0.7rem;left:30%;transform:rotate(-4deg)"></span>
					<Img
						src="media/europe/1086090937061311.webp"
						alt="Spanish tipster ad: AI for sports betting, ChatGPT plus bet365 equals money"
						caption="BetSimple, Spain. Open to every gender and adult age. 38,579 accounts reached, 97% men, 38% aged 18–24."
					/>
					<figcaption><Stamp tone="neel" tilt={-6} size="lg">97% men</Stamp></figcaption>
				</figure>
				<figure class="pol b">
					<span class="tape" style="top:-0.7rem;left:40%;transform:rotate(3deg)"></span>
					<Img
						src="media/europe/1619772872561586.webp"
						alt="French casino ad for a bingo evening"
						caption="Pasino Partouche, France. Open to every gender and adult age. 46,088 accounts reached, 27% men."
					/>
					<figcaption><Stamp tilt={5} size="lg">73% women</Stamp></figcaption>
				</figure>
				<p class="hand pair-note">same settings: everyone, 18–65+</p>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			Both ads above ran with the same settings: every gender, every adult age. The first, from a
			Spanish tipster channel selling “AI for sports betting”, reached 38,579 accounts, 97 percent
			of them men. The second, a bingo night at a French casino, reached 46,088, and almost three in
			four were women. Neither advertiser asked for that split. The platform produced it.
		</p>
		<p>
			Europe regulates gambling advertising more tightly than almost anything else sold online.
			Dutch law requires at least 95 percent of an online gambling ad’s audience to be 24 or older.
			The UK advertising code limits paid social ads to people over 25. Italy and Belgium ban
			gambling ads outright. Every one of these rules is an instruction about targeting, about whom
			the advertiser may pick. On platforms that optimise delivery, the advertiser only draws the
			outer fence.
		</p>
		<p>
			The EU’s Digital Services Act gave us a way to see inside it. Very large platforms must keep a
			public library of every ad they show in the EU, including how many accounts each ad reached by
			country, age and sex. We collected every gambling ad that Meta’s library returned for 110
			keywords in the EU and 98 in the UK between April 2025 and March 2026: <strong>
				127,004 ads in the EU and 34,555 in the UK
			</strong>, from 7,925 advertiser networks.
		</p>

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
			code is meant to protect, are barely reached. Switch the EU view to ads open to everyone, and
			the young-men skew grows rather than shrinks, to 1.87 times.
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
			<h2>The advertiser matters. The picture matters more than anyone admits.</h2>
		</header>
		<p>
			If targeting does not explain the skew, what does? The first answer is the advertiser. A
			single brand, bwin, accounts for a fifth of all EU exposures; in the UK, bet365 alone is a
			third. Among the twelve largest networks, campaigns with identical open targeting range from
			64 to 88 percent men in the EU. Knowing which network ran an open-targeted ad explains about
			60 percent of the variation in who it reached.
		</p>
		<p>
			Within one advertiser, though, audiences still drift. To find out why, we compared pairs of
			ads that ran at the same time, in the same country, with the same disclosed targeting, and
			asked how far apart their audiences were.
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
			The wall is twelve ads, but the pattern holds across the corpus. With advertiser and context
			held fixed, sports imagery and prediction charts push delivery towards men, while slot reels,
			casino art and cartoon graphics pull it towards women. Tipster formats, with their odds tables
			and betting slips, reach 84 to 96 percent men. The most male ad on the wall, a channel selling
			“AI” betting tips, also drew 38 percent of its audience from 18 to 24 year olds, close to
			three times the EU average.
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
			<span class="kicker">3 · Rules on paper</span>
			<h2>Bans, floors, and the people they miss</h2>
		</header>
		<p>
			Italy banned gambling advertising in 2018 and Belgium in 2023; Finland reserves it for a state
			monopoly. Across five restricted markets (Italy, Belgium, Bulgaria, Latvia and Finland), Meta
			delivered <strong>62,583 real-money gambling ads and 94.3 million exposures</strong> in a year.
			Almost all of them (98 to 99 percent) came from ads that named the restricted country in their own
			targeting. Italy alone received 76.2 million, which puts it fourth in the EU by volume.
		</p>

		<figure class="fig wide">
			<p class="fig-title">A ban does not empty the map</p>
			<p class="fig-sub">
				Gambling-ad exposure per platform user relative to the EU median, or reach among 18–24 year
				olds relative to their share of users. Hover or tab through the countries.
			</p>
			<TileMap />
			<p class="fig-note">
				Luxembourg had no ads in the sample. Exposures are summed per-ad reach.
			</p>
		</figure>

		<p>
			Regulators’ blocklists catch almost none of it. Matching landing pages against the Italian,
			Belgian, Polish and Lithuanian lists covers less than half a percent of exposures. In Italy,
			two entities, bwin.tv and NetBet_News, produce more than half of all exposures. In Belgium, a
			third of the reach comes from disposable clusters of five or more coordinated pages.
		</p>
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
			to 44 year olds rises above every other European market. Does that protect anyone? Men aged 25
			to 34 in Britain have the same rate of problem gambling as men aged 18 to 24 (6.3 and 6.1
			percent). We combined UK exposure with problem-gambling rates from the Gambling Survey for
			Great Britain into a single index of how much exposure lands on higher-risk groups.
		</p>

		<figure class="fig">
			<p class="fig-title">Raising the age floor barely changes who is at risk</p>
			<p class="fig-sub">
				Harm Alignment Index for UK gambling ads: each group’s share of exposure, weighted by its
				rate of problem gambling (PGSI 8+), relative to the population. Above 1.0, exposure is
				concentrated on higher-risk groups.
			</p>
			<HarmLine />
		</figure>

		<p>
			UK gambling ads deliver 43 percent more exposure to problem gambling than population parity
			would. A 25+ floor on every ad would take the index from 1.43 to 1.38. Only a floor of 35
			brings it below parity.
		</p>
		<p>
			Meta also says gambling advertisers must be licensed. Where public registers let us check,
			unverified operators still accounted for 14.9 percent of UK exposures and 29.4 percent in
			Spain. In January 2026 the UK Gambling Commission warned that Meta was running ads for casinos
			that evade GamStop, the national self-exclusion scheme. Over the next two months, 13 new ads
			promising casinos “not on GamStop” launched anyway.
		</p>

		<Stitch label="What it means" />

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
			outside. Prohibited advertising was still running when our collection ended, with 4,353 new
			ads in Italy and 2,217 in Belgium in March 2026 alone.
		</p>

		<details class="methods">
			<summary class="ui">How we did it, and what we can’t say</summary>
			<div>
				<p>
					<b>Ads.</b> Keyword searches of Meta’s Ad Library API in local languages, for ads delivered
					in the EU and the UK between April 2025 and March 2026. Non-gambling ads were filtered out;
					each remaining ad was annotated by a vision-language model with 28 labels for product, messaging
					and media type, plus 42 zero-shot content scores and an image embedding of the creative. Pages
					were grouped into advertiser networks.
				</p>
				<p>
					<b>Audiences.</b> The library reports each ad’s reach by country, age band and sex. We sum per-ad
					reach as “exposures”; one person who saw two ads counts twice. Platform users by country, age
					and sex come from NapoleonCat; problem-gambling prevalence from the Gambling Survey for Great
					Britain. Intervals come from a bootstrap over advertiser networks.
				</p>
				<p>
					<b>Limits.</b> We see reach, not impressions, clicks or gambling. User counts are estimates.
					We cannot see advertisers’ custom or lookalike audiences, which the library does not disclose,
					and part of what we attribute to delivery may come from them. The analysis is observational:
					the creative predicts delivery, but we did not run our own ads.
				</p>
			</div>
		</details>
	</article>

	<StoryEnd next={['tv', 'india', 'info']}>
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
		gap: 1.4rem;
		padding: 1rem 0.5rem 2.4rem;
		max-width: 30rem;
		margin: 0 auto;
	}
	.pol {
		position: relative;
		background: var(--card);
		padding: 0.55rem 0.55rem 0.4rem;
		box-shadow: var(--shadow);
	}
	.pol.a {
		transform: rotate(-3deg);
	}
	.pol.b {
		transform: rotate(2.5deg) translateY(1.4rem);
	}
	.pol :global(img) {
		aspect-ratio: 4 / 5;
		object-fit: cover;
		object-position: top;
	}
	.pol figcaption {
		position: absolute;
		bottom: -1.1rem;
		right: -0.8rem;
		background: color-mix(in oklab, var(--card) 88%, transparent);
		padding: 0.2rem;
		border-radius: 4px;
	}
	.pair-note {
		position: absolute;
		bottom: -0.4rem;
		left: 0.5rem;
		margin: 0;
		font-size: 1.1rem;
		color: var(--ink-2);
		transform: rotate(-2deg);
	}
	.exhibit {
		background: var(--paper-2);
		border-top: 1px solid var(--rule);
		border-bottom: 1px solid var(--rule);
		padding: 2.5rem 0 3rem;
	}
	.exhibit-in {
		max-width: 64rem;
		margin: 0 auto;
		padding: 0 1.25rem;
	}
	.methods {
		margin: 3rem 0 1rem;
		border: 1px solid var(--rule);
		border-radius: var(--radius);
		background: var(--card);
		padding: 0.8rem 1.1rem;
	}
	.methods summary {
		cursor: pointer;
		font-weight: 700;
		font-size: 1.05rem;
	}
	.methods div {
		padding-top: 0.6rem;
		font-size: 0.98rem;
	}
</style>
