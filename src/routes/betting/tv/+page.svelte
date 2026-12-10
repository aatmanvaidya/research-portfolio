<script lang="ts">
	import FrameWall from '#lib/charts/tv/FrameWall.svelte';
	import Timeline from '#lib/charts/tv/Timeline.svelte';
	import Scrolly from '#lib/components/Scrolly.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import tv from '#lib/data/tv.json';
	import { media } from '#lib/paths.ts';
	import ActNav from '../ActNav.svelte';

	let step = $state<number | undefined>(undefined);
	const T = tv.totals;

	// The hero set cycles through a few frames, like flicking channels.
	const channels = [
		'CNNW_20261016_130000_CNN_News_Central_002820',
		'CNNW_20260530_030000_Laura_Coates_Live_003150',
		'CNNW_20260828_120000_CNN_News_Central_001650',
		'CNNW_20240908_120000_Inside_Politics_With_Manu_Raju_003358'
	];
	let ch = $state(0);
	$effect(() => {
		if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
		const t = setInterval(() => (ch = (ch + 1) % channels.length), 3200);
		return () => clearInterval(t);
	});
</script>

<svelte:head>
	<title>Odds on the news · Prediction markets on CNN · Aatman Vaidya</title>
	<meta
		name="description"
		content="Screening 4.1 million frames from 33,280 CNN broadcasts shows prediction-market odds moving from the ad breaks into CNN's own news graphics in 2026."
	/>
</svelte:head>

<div class="t-betting">
	<ActNav current="tv" />

	<StoryHead
		kicker="Act three · United States"
		title="Odds on the news"
		dek="Prediction markets such as Kalshi and Polymarket let Americans bet on elections, interest rates and almost anything else. In 2026 their odds stopped being something CNN ran ads for and became something CNN reported, under a branded “prediction tracker”. We screened every half-minute of four years of CNN to measure how fast that happened."
		byline="Aatman Vaidya and Kiran Garimella · Ongoing; numbers are preliminary"
		stamps={[
			{ text: 'Work in progress' },
			{ text: `${(T.frames / 1e6).toFixed(1)}M frames screened`, tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="set" aria-hidden="true">
				<div class="cabinet">
					<div class="screen">
						{#each channels as c, i (c)}
							<img src={media(`media/tv/${c}.webp`)} alt="" class:on={i === ch} />
						{/each}
						<span class="scan"></span>
					</div>
					<div class="panel">
						<span class="knob"></span><span class="knob"></span>
						<span class="grille"></span>
						<span class="chan num">CH {ch + 1}</span>
					</div>
				</div>
				<div class="legs"><span></span><span></span></div>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			A prediction market sells contracts that pay a dollar if something happens: a candidate wins,
			the Fed cuts rates, a team covers the spread. Because they are regulated federally as
			financial contracts rather than as gambling, they have largely operated outside state betting
			laws, including the usual 21+ age limit. The price of a contract reads like a probability, and
			that is what makes it so easy to put on television.
		</p>
		<p>
			We wanted to know how often, and in what role. The Internet Archive’s TV News Archive keeps a
			thumbnail of every broadcast every 30 seconds. We took all {T.broadcasts.toLocaleString(
				'en-GB'
			)} CNN broadcasts from January 2023 to mid-November 2026, {(T.frames / 1e6).toFixed(1)} million
			frames, and had a vision-language model screen each one for betting odds or prediction markets.
			A second pass read the frames it flagged: which platform, where on screen, and whether it was an
			ad, a sponsored segment or CNN’s own news graphic.
		</p>
	</article>

	<section class="scrolly full-bleed" aria-label="Prediction markets on CNN over time">
		<div class="scrolly-graphic">
			<div class="graphic-in card graph-paper"><Timeline step={step ?? 0} /></div>
		</div>
		<Scrolly bind:value={step}>
			<div class="step">
				<div class="step-card">
					<p class="kicker">2023 to late 2025</p>
					<p>
						For almost three years, named prediction markets were rare on CNN. In any month, at most
						about 4 percent of broadcasts showed Kalshi, Polymarket, PredictIt or Robinhood’s
						markets on screen, and close to half of those frames were ads.
					</p>
				</div>
			</div>
			<div class="step">
				<div class="step-card">
					<p class="kicker">December 2025</p>
					<p>
						Then the odds move from the ad breaks into the news. Counted by frame, appearances
						inside CNN’s own graphics jump from about ten a month to 92 in December 2025 and keep
						rising, far ahead of the ads. By January 2026, CNN News Central was running graphics
						branded “Kalshi Prediction Tracker”.
					</p>
				</div>
			</div>
			<div class="step">
				<div class="step-card">
					<p class="kicker">2026</p>
					<p>
						By October 2026, <strong>one broadcast in six</strong> named a prediction market on
						screen. In the first half of November, around the midterm elections, it was
						<strong>three in ten</strong>. That last month is partial and election-heavy, so read it
						as a peak, not a trend.
					</p>
				</div>
			</div>
			<div class="step">
				<div class="step-card">
					<p class="kicker">All the odds</p>
					<p>
						Named markets are only part of it. Counting every frame with betting odds of any kind,
						from sportsbook lines to “likely or unlikely” polls of viewers, a third of October’s
						broadcasts had some.
					</p>
				</div>
			</div>
		</Scrolly>
	</section>

	<article class="flow prose">
		<header class="section-head">
			<span class="kicker">What it looks like</span>
			<h2>The news, priced in cents</h2>
		</header>
		<p>
			The frames below are a sample of what the screen caught. Some are ads: Kalshi’s campaign with
			Giannis Antetokounmpo, a contract on a March rate cut “paying 13.4x”, DraftKings’ “spend $5,
			get $200”. Many more are CNN’s own graphics, quoting market prices as if they were polls, on
			the Georgia governor’s race, Texas turnout, a NASA moon landing, and once on a California wage
			rule for goat herders.
		</p>
	</article>

	<figure class="fig wall-wrap">
		<div class="wall-in">
			<p class="fig-title">Twenty frames from four years of CNN</p>
			<p class="fig-sub">Red: CNN’s own news graphic. Yellow: an ad or sponsored segment.</p>
			<FrameWall />
		</div>
	</figure>

	<article class="flow prose">
		<p>
			The same channel also reports the downside. In the frames above, CNN covers a trader who made
			more than $950,000 on “remarkably accurate” bets about Iran, asks whether prediction markets
			are a “legal loophole” around state gambling law, and reports that adults under 21 had traded
			$5 billion on Kalshi by August 2026. The tracker and the warnings now run on the same network,
			sometimes the same show.
		</p>

		<Stitch label="Where this is going" />

		<p>
			This is the third market in the same story. In India, betting apps that Indian law largely
			prohibits reach people through ads on Facebook and Instagram. In Europe, regulated operators
			reach the people that delivery algorithms choose for them. In the United States, the odds have
			become part of the news itself, which no ad library records and no gambling regulator covers.
		</p>
		<p>Next we are working on:</p>
		<ul class="todo">
			<li>Comparing CNN with Fox News and MSNBC over the same period.</li>
			<li>
				Matching the frames to closed captions, to separate graphics that are discussed on air from
				ones that sit in a corner.
			</li>
			<li>
				Validating the model’s labels against a hand-coded sample, before any of these numbers go
				into a paper.
			</li>
		</ul>

		<details class="methods">
			<summary class="ui">How we did it, and what to be careful about</summary>
			<div>
				<p>
					<b>Frames.</b> Thumbnails from the Internet Archive TV News Archive, one every 30 seconds,
					for every CNN broadcast from {T.first} to {T.last}. We fetched individual frames from a
					large archive without downloading it, by reading byte ranges.
				</p>
				<p>
					<b>Screening.</b>
					{T.model} read each frame and flagged betting odds or prediction markets; a second pass on the
					{T.hits.toLocaleString('en-GB')} flagged frames recorded the platform, context (ad, sponsored
					segment, news graphic), placement and prominence. “Named” counts frames that show Kalshi, Polymarket,
					PredictIt or Robinhood.
				</p>
				<p>
					<b>Caveats.</b> These are model labels without a validated hand-coded sample yet. A frame every
					30 seconds will miss brief graphics and count long ones several times. November 2026 covers
					only the first half of the month.
				</p>
			</div>
		</details>
	</article>

	<StoryEnd next={['europe', 'india', 'info']} />
</div>

<style>
	.full-bleed {
		max-width: 76rem;
		margin-left: auto;
		margin-right: auto;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.graphic-in {
		width: 100%;
		padding: 1rem 1.2rem 0.6rem;
	}
	.step-card p:last-child {
		margin-bottom: 0.5rem;
	}
	.wall-wrap {
		background: var(--paper-2);
		border-top: 1px solid var(--rule);
		border-bottom: 1px solid var(--rule);
		padding: 2.5rem 0 2.5rem;
		margin: 2rem 0 3rem;
	}
	.wall-in {
		max-width: 72rem;
		margin: 0 auto;
		padding: 0 clamp(1.25rem, 4vw, 2.5rem);
	}
	.todo {
		padding-left: 1.2rem;
	}
	.todo li {
		margin-bottom: 0.4rem;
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

	/* A 1990s television, of the kind that sat on a crocheted doily in every living room. */
	.set {
		max-width: 26rem;
		margin: 0 auto;
		transform: rotate(-1.5deg);
	}
	.cabinet {
		display: grid;
		grid-template-columns: 1fr 4.2rem;
		gap: 0.8rem;
		padding: 1rem;
		border-radius: 18px;
		background: linear-gradient(160deg, #6b4a34, #3d2a1e);
		box-shadow:
			inset 0 2px 0 rgb(255 255 255 / 0.15),
			var(--shadow);
	}
	.screen {
		position: relative;
		aspect-ratio: 4 / 3;
		border-radius: 22px / 18px;
		overflow: hidden;
		background: #111;
		box-shadow: inset 0 0 30px rgb(0 0 0 / 0.8);
	}
	.screen img {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
		opacity: 0;
		transition: opacity 0.35s;
		filter: saturate(1.1) contrast(1.05);
	}
	.screen img.on {
		opacity: 1;
	}
	.scan {
		position: absolute;
		inset: 0;
		background: repeating-linear-gradient(0deg, rgb(0 0 0 / 0.12) 0 1px, transparent 1px 3px);
		border-radius: inherit;
		pointer-events: none;
	}
	.panel {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 0.6rem;
		padding-top: 0.4rem;
	}
	.knob {
		width: 2.2rem;
		height: 2.2rem;
		border-radius: 50%;
		background: radial-gradient(circle at 35% 35%, #d9cbb2, #7d6b57);
		box-shadow: 0 2px 3px rgb(0 0 0 / 0.4);
	}
	.grille {
		width: 2.8rem;
		height: 3.4rem;
		background: repeating-linear-gradient(0deg, #2a1d14 0 2px, #8a6a50 2px 5px);
		border-radius: 3px;
	}
	.chan {
		color: var(--haldi);
		font-size: 1.2rem;
		background: #1b130d;
		padding: 0.1rem 0.35rem 0;
		border-radius: 2px;
	}
	.legs {
		display: flex;
		justify-content: space-between;
		padding: 0 3rem;
	}
	.legs span {
		width: 0.6rem;
		height: 1.2rem;
		background: #3d2a1e;
		border-radius: 0 0 3px 3px;
	}
</style>
