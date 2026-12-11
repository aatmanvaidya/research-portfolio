<script lang="ts">
	import '@fontsource-variable/archivo/wght.css';
	import FrameWall from '#lib/charts/tv/FrameWall.svelte';
	import Timeline from '#lib/charts/tv/Timeline.svelte';
	import Scrolly from '#lib/components/Scrolly.svelte';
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
	<title>Prediction Markets on US Cable News · Aatman Vaidya</title>
	<meta
		name="description"
		content="Screening 4.1 million frames from 33,280 CNN broadcasts shows prediction-market odds moving from the ad breaks into CNN's own news graphics in 2026."
	/>
</svelte:head>

<div class="page t-tv">
	<ActNav current="tv" />

	<StoryHead
		kicker="Act three · United States"
		title="Prediction Markets on US Cable News"
		dek="How often do Kalshi, Polymarket and other prediction markets appear on CNN, in its captions and on screen, from January 2023 to November 2026, and in what role: as advertising, or inside the network’s own news graphics?"
		byline="Aatman Vaidya and Kiran Garimella"
		stamps={[
			{ text: 'Work in progress · preliminary' },
			{ text: `${(T.frames / 1e6).toFixed(1)}M frames screened`, tone: 'ink' }
		]}
		links={[
			{
				label: 'CNN dataset (Hugging Face)',
				href: 'https://huggingface.co/datasets/aatman/us-cable-news',
				kind: 'data'
			}
		]}
	>
		{#snippet art()}
			<div class="set" aria-hidden="true">
				<div class="bezel ink-card">
					<div class="screen">
						{#each channels as c, i (c)}
							<img
								src={media(`media/tv/${c}.webp`)}
								alt=""
								width="720"
								height="402"
								class:on={i === ch}
							/>
						{/each}
						<span class="live ui">CH {ch + 1}</span>
					</div>
				</div>
				<div class="stand"></div>
				<div class="dots">
					{#each channels as c, i (c)}<span class:on={i === ch}></span>{/each}
				</div>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			A prediction market sells contracts that pay out if an event happens: a candidate wins, the
			Fed cuts rates, a team covers the spread. Because they are regulated federally as financial
			contracts rather than as gambling, they have largely operated outside state betting laws,
			including the usual 21+ age limit. A contract’s price is read as a probability, and in 2026
			CNN began quoting those prices in its own coverage.
		</p>
		<p>
			The Internet Archive’s TV News Archive keeps a thumbnail of every broadcast every 30 seconds.
			We took all {T.broadcasts.toLocaleString('en-GB')} CNN broadcasts from January 2023 to mid-November
			2026, {(T.frames / 1e6).toFixed(1)} million frames, and a vision-language model screened each one
			for betting odds or prediction markets. A second pass described the frames it flagged: which platform,
			where on screen, and whether it was an
			<span class="highlight warm">ad or sponsored segment</span> or
			<!-- prettier-ignore -->
			<span class="highlight hot">CNN’s own news graphic</span>.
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
						Counted by frame, appearances inside
						<span class="highlight hot">CNN’s own news graphics</span> jump from about ten a month
						to 92 in December 2025 and keep rising, far ahead of the
						<!-- prettier-ignore -->
						<span class="highlight warm">ads</span>. By January 2026, CNN News Central was running
						graphics branded “Kalshi Prediction Tracker”.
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
			<span class="kicker">On screen</span>
			<h2>Ads, sponsored segments and news graphics</h2>
		</header>
		<p>
			The frames below are a sample of what the screening flagged. Some are
			<!-- prettier-ignore -->
			<span class="highlight warm">ads</span>: Kalshi’s campaign with Giannis Antetokounmpo, a
			contract on a March rate cut “paying 13.4x”, DraftKings’ “spend $5, get $200”. More are
			<!-- prettier-ignore -->
			<span class="highlight hot">CNN’s own graphics</span>, quoting market prices alongside polls,
			on the Georgia governor’s race, Texas turnout, a NASA moon landing and a California wage rule
			for goat herders.
		</p>
	</article>

	<figure class="fig wall-wrap">
		<div class="wall-in">
			<p class="fig-title">Twenty frames from four years of CNN</p>
			<p class="fig-sub">Blue: CNN’s own news graphic. Yellow: an ad or sponsored segment.</p>
			<FrameWall />
		</div>
	</figure>

	<article class="flow prose">
		<p>
			The same network also reports on the risks. In the frames above, CNN covers a trader who made
			more than $950,000 on “remarkably accurate” bets about Iran, asks whether prediction markets
			are a “legal loophole” around state gambling law, and reports that adults under 21 had traded
			$5 billion on Kalshi by August 2026. The tracker and this coverage run on the same network,
			sometimes on the same show.
		</p>

		<header class="section-head">
			<span class="kicker">Next steps</span>
			<h2>Relation to the other two studies</h2>
		</header>

		<p>
			In India, betting apps that Indian law largely prohibits recruit users through ads on Facebook
			and Instagram. In Europe, regulated operators reach the audiences that Meta’s delivery
			algorithms select. In the United States, prediction-market odds appear inside news coverage
			itself, which no ad library records and no state gambling regulator covers.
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

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<h3>Frames</h3>
			<p>
				Thumbnails from the Internet Archive TV News Archive, one every 30 seconds, for every CNN
				broadcast from {T.first} to {T.last}. We fetched individual frames from a large archive
				without downloading it, by reading byte ranges.
			</p>
			<h3>Screening</h3>
			<p>
				{T.model} read each frame and flagged betting odds or prediction markets; a second pass on the
				{T.hits.toLocaleString('en-GB')} flagged frames recorded the platform, context (ad, sponsored
				segment, news graphic), placement and prominence. “Named” counts frames that show Kalshi, Polymarket,
				PredictIt or Robinhood.
			</p>
			<h3>Caveats</h3>
			<p>
				These are model labels without a validated hand-coded sample yet. A frame every 30 seconds
				will miss brief graphics and count long ones several times. November 2026 covers only the
				first half of the month.
			</p>
		</section>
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
	@media (max-width: 60rem) {
		.graphic-in {
			padding: 0.7rem 0.75rem 0.4rem;
		}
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
	/* A flat screen that flicks between channels. */
	.set {
		max-width: 26rem;
		margin: 0 auto;
	}
	.bezel {
		--ink-card-bg: var(--ink-line);
		padding: 0.5rem;
		border-radius: 12px;
	}
	.screen {
		position: relative;
		aspect-ratio: 16 / 9;
		border-radius: 6px;
		overflow: hidden;
		background: #000;
	}
	.screen img {
		position: absolute;
		inset: 0;
		width: 100%;
		height: 100%;
		object-fit: cover;
		opacity: 0;
		transition: opacity 0.35s;
	}
	.screen img.on {
		opacity: 1;
	}
	.live {
		position: absolute;
		top: 0.5rem;
		right: 0.5rem;
		padding: 0.1rem 0.45rem;
		border-radius: 999px;
		background: rgb(0 0 0 / 0.65);
		color: var(--hl);
		font-size: 0.72rem;
		font-weight: 800;
		letter-spacing: 0.06em;
	}
	.stand {
		width: 5.5rem;
		height: 0.9rem;
		margin: 0 auto;
		background: var(--ink-line);
		clip-path: polygon(30% 0, 70% 0, 100% 100%, 0 100%);
	}
	.dots {
		display: flex;
		justify-content: center;
		gap: 0.35rem;
		margin-top: 0.7rem;
	}
	.dots span {
		width: 0.45rem;
		height: 0.45rem;
		border-radius: 50%;
		background: var(--rule);
		transition: background 0.3s;
	}
	.dots span.on {
		background: var(--accent);
	}
</style>
