<script lang="ts">
	import '@fontsource-variable/archivo/wght.css';
	import FrameWall from '#lib/charts/tv/FrameWall.svelte';
	import Timeline from '#lib/charts/tv/Timeline.svelte';
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import Img from '#lib/components/Img.svelte';
	import frames from '#lib/data/tv_frames.json';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import tv from '#lib/data/tv.json';
	import ActNav from '../ActNav.svelte';

	let step = $state(2);
	const T = tv.totals;

	const examples = [
		{
			title: 'Advertisement',
			context: 'commercial',
			id: 'CNNW_20260530_030000_Laura_Coates_Live_003150',
			note: 'A commercial for Kalshi featuring Giannis Antetokounmpo.'
		},
		{
			title: 'Sponsored segment',
			context: 'network_promo',
			id: 'CNNW_20250706_150000_Inside_Politics_With_Manu_Raju_001647',
			note: 'An on-screen sports-odds graphic carrying a BetMGM sponsorship.'
		},
		{
			title: 'Editorial graphic',
			context: 'editorial',
			id: 'CNNW_20261016_130000_CNN_News_Central_002820',
			note: 'CNN presents Kalshi’s market odds as part of reporting on the Georgia governor’s race.'
		}
	];
	const views = [
		{
			label: 'Before 2026',
			note: 'Named markets rarely appeared on CNN before late 2025: in most months, no more than about 4% of broadcasts.'
		},
		{
			label: 'Ads vs. news graphics',
			note: 'In December 2025 appearances of named prediction markets inside CNN’s news graphics rise, then outpace advertising and sponsored placements.'
		},
		{
			label: 'Full timeline',
			note: 'By October 2026, one in six broadcasts named a market. November covers only the election-heavy first half of the month.'
		},
		{
			label: 'All betting odds',
			note: 'The line includes all betting odds detected on screen, not just named prediction-market platforms.'
		}
	];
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
		dek="How often do Kalshi, Polymarket and other prediction markets appear on CNN, on screen, from January 2023 to November 2026, and in what role: as advertising, or inside the network’s own news graphics?"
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
			<figure class="hero-frame">
				<Img
					src="media/tv/CNNW_20261016_130000_CNN_News_Central_002820.webp"
					eager
					width={720}
					height={402}
					alt="CNN presenter beside a graphic displaying prediction-market odds for the Georgia governor’s race"
				/>
				<figcaption class="fig-note">
					CNN News Central · 16 October 2026 · Source: Kalshi (on-screen attribution). CNN via the
					Internet Archive.
				</figcaption>
			</figure>
		{/snippet}
	</StoryHead>
	<StoryNav
		items={[
			{ href: '#placements', label: 'On-screen examples' },
			{ href: '#timeline', label: 'Over time' },
			{ href: '#frames', label: 'Frame archive' },
			{ href: '#next', label: 'Next steps' },
			{ href: '#method', label: 'Methodology' }
		]}
	/>
	<section class="flow" id="placements">
		<div class="wide">
			<p class="fig-title">Three forms of exposure, in the same medium</p>
			<div class="placement-grid">
				{#each examples as example}
					{@const frame = frames.find((f) => f.id === example.id)!}
					<figure class="placement">
						<div class="placement-image">
							<Img
								src={'media/tv/' + example.id + '.webp'}
								alt={frame.text}
								caption={example.note}
							/>
							<span class="frame-tag ui">{example.title}</span>
						</div>
						<figcaption>
							<b>{example.title}</b>
							<p>{example.note}</p>
							<small>{frame.date} · {frame.show}</small>
						</figcaption>
					</figure>
				{/each}
			</div>
			<p class="fig-note">
				Real CNN frames from the archive; examples illustrate placement, not proof of a commercial
				relationship in editorial coverage.
			</p>
			<ResearchSummary
				findings={[
					'Named prediction markets were uncommon on CNN before late 2025.',
					'By October 2026, around one in six broadcasts named a prediction market on screen.',
					'The preliminary screening identifies an increase in appearances inside editorial news graphics.'
				]}

				note="CNN only · 33,280 broadcasts and 4,112,927 sampled frames. Model-based screening is preliminary and awaits manual validation."
			/>
		</div>
	</section>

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

	<section class="flow" id="timeline">
		<div class="wide">
			<header class="section-head">
				<span class="kicker">Over time</span>
				<h2>From commercial breaks to news graphics</h2>
			</header>
			<div class="toggle" role="group" aria-label="Choose the timeline view">
				{#each views as view, i}<button aria-pressed={step === i} onclick={() => (step = i)}>
						{view.label}
					</button>{/each}
			</div>
			<p class="timeline-note" aria-live="polite">{views[step].note}</p>
			<div class="graphic-in"><Timeline {step} /></div>
			<p class="fig-note">
				Monthly CNN broadcasts or sampled frames; November 2026 is partial. A frame can capture
				repeated appearances of the same graphic.
			</p>
		</div>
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

	<figure class="fig wall-wrap" id="frames">
		<div class="wall-in">
			<p class="fig-title">Twenty frames from four years of CNN</p>
			<p class="fig-sub">
				Blue: CNN’s own news graphic. Yellow: an ad or sponsored segment. Filter the three
				classifications independently.
			</p>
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

		<header class="section-head" id="next">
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
	.hero-frame {
		margin: 0;
	}
	.placement-grid {
		display: grid;
		grid-template-columns: repeat(3, minmax(0, 1fr));
		gap: 1rem;
	}
	.placement {
		margin: 0;
	}
	.placement-image {
		position: relative;
		border: 1px solid var(--rule);
		background: #15212d;
	}
	.placement-image :global(img) {
		aspect-ratio: 16/9;
		object-fit: contain;
	}
	.frame-tag {
		position: absolute;
		top: 0.35rem;
		left: 0.35rem;
		font-size: 0.7rem;
		font-weight: 750;
		color: white;
		background: #15212d;
		padding: 0.25rem 0.4rem;
		border-radius: 3px;
		pointer-events: none;
	}
	.placement figcaption {
		padding: 0.5rem 0;
		font-size: 0.9rem;
		line-height: 1.4;
	}
	.placement figcaption p {
		margin: 0.15rem 0;
	}
	.placement figcaption small {
		color: var(--ink-3);
		font-size: 0.76rem;
	}
	.timeline-note {
		margin: 0.65rem 0;
		font-size: 1rem;
		color: var(--ink-2);
	}
	.graphic-in {
		width: 100%;
		padding: 0.55rem 0;
	}
	.wall-wrap {
		background: var(--paper-2);
		border-block: 1px solid var(--rule);
		padding: 1.5rem 0;
		margin: 1.75rem 0;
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
	@media (max-width: 48rem) {
		.placement-grid {
			grid-template-columns: 1fr;
		}
		.placement {
			display: grid;
			grid-template-columns: minmax(0, 1fr);
			gap: 0.3rem;
		}
	}
</style>
