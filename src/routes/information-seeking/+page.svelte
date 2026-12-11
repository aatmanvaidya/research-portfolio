<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import '@fontsource-variable/source-sans-3/wght.css';
	import LayoutGrid from '@lucide/svelte/icons/layout-grid';
	import Puzzle from '@lucide/svelte/icons/puzzle';
	import Repeat from '@lucide/svelte/icons/repeat';
	import Shuffle from '@lucide/svelte/icons/shuffle';
	import TrendingDown from '@lucide/svelte/icons/trending-down';
	import Search from '@lucide/svelte/icons/search';
	import EventStudy from '#lib/charts/info/EventStudy.svelte';
	import ToolLoop from '#lib/charts/info/ToolLoop.svelte';
	import Handoff from '#lib/charts/info/Handoff.svelte';
	import RoutingDots from '#lib/charts/info/RoutingDots.svelte';
	import ShareGrid from '#lib/charts/info/ShareGrid.svelte';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import info from '#lib/data/info.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'information-seeking/')!;
	const C = info.cohort;
	const n = (v: number) => v.toLocaleString('en-GB');

	const sources = [
		{
			brand: 'chatgpt',
			name: 'ChatGPT',
			n: C.records.chatgpt,
			unit: 'conversations',
			span: 'Dec 2022 – Feb 2026'
		},
		{
			brand: 'gemini',
			name: 'Gemini',
			n: C.records.gemini,
			unit: 'conversations',
			span: 'Jul 2024 – Feb 2026'
		},
		{
			brand: 'google',
			name: 'Google Search',
			n: C.records.google_search,
			unit: 'search queries',
			span: 'Sep 2007 – Feb 2026'
		},
		{
			brand: 'youtube',
			name: 'YouTube',
			n: C.records.youtube_search,
			unit: 'search queries',
			span: 'Dec 2010 – Feb 2026'
		}
	] as const;

	const toc = [
		{ href: '#s-handoffs', label: '1 · Manual handoffs' },
		{ href: '#s-intent', label: '2 · Topic vs. intent' },
		{ href: '#s-within', label: '3 · Within users' },
		{ href: '#s-adoption', label: '4 · Around adoption' },
		{ href: '#s-discuss', label: '5 · Discussion' },
		{ href: '#method', label: 'Methodology' }
	];
</script>

<svelte:head>
	<title>Information Seeking Across ChatGPT, Google Search and YouTube · Aatman Vaidya</title>
	<meta
		name="description"
		content="Donated ChatGPT, Gemini, Google Search and YouTube histories from people in India: platforms specialize by functional intent, not topic, and generative AI absorbs new expressive capabilities rather than substituting traditional search."
	/>
</svelte:head>

<div class="page t-info">
	<StoryHead
		kicker="How people seek information"
		title="Information Seeking Across ChatGPT, Google Search and YouTube"
		dek="We investigate how people distribute information-seeking tasks across generative AI and web search, using complete account histories donated by users in India across ChatGPT, Gemini, Google Search and YouTube."
		byline="Aatman Vaidya and Kiran Garimella"
		stamps={[
			{ text: 'In preparation · ACM TOCHI' },
			{ text: `${n(C.requests)} routing requests`, tone: 'ink' }
		]}
		links={[{ label: 'Read the paper', href: pub.href!, kind: 'paper' }]}
	>
		{#snippet art()}
			<div class="desk" aria-hidden="true">
				<div class="pane search ink-card">
					<span class="cap ui"><BrandIcon name="google" tint />Google Search</span>
					<p class="pill"><Search class="icon" />gold rate today</p>
					<p class="pill"><Search class="icon" />disney plus hotstar</p>
					<p class="pill"><Search class="icon" />infosys</p>
					<p class="pill"><Search class="icon" />kurta pant set</p>
					<p class="len ui">2–3 words</p>
				</div>
				<div class="pane chat ink-card">
					<span class="cap ui"><BrandIcon name="chatgpt" tint />ChatGPT</span>
					<p class="b">can you make this resume professional for me</p>
					<p class="b">
						what if i do cfa level 1 and mba. how much salary i can get and does collage matter in
						it
					</p>
					<p class="b">write a program to check vowels, consonants, and numbers in Java</p>
					<p class="len ui">whole sentences</p>
				</div>
				<p class="scribble ui">Requests from the study, rephrased for privacy</p>
			</div>
		{/snippet}
	</StoryHead>

	<StoryNav items={toc} />

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="s-handoffs">
				<span class="kicker"><Repeat class="icon" aria-hidden="true" /> 1 · Across platforms</span>
				<h2>Single information tasks span multiple platforms</h2>
			</header>
			<p>
				Quantitative distributions show where categories of requests land, but not how a user
				coordinates multiple systems during a single task. We read fifteen participants’ complete
				histories chronologically from their first ChatGPT conversation. Participants routinely used
				ChatGPT to formulate plans and generate drafts, while using Google Search to locate specific
				tools, primary sources or documentation to execute those plans. Because current interfaces
				lack cross-tool integration, users manage this coordination through
				<!-- prettier-ignore -->
				<span class="highlight">manual handoffs</span>.
			</p>
		</div>
		<figure class="fig wide">
			<Handoff />
		</figure>
	</section>

	<div class="flow">
		<div class="wide">
			<ResearchSummary
				findings={[
					'The same person turns to AI for personalized advice and finished artifacts, and to search for facts and navigation.',
					'Participants manually carry context between tools within one task.',
					'The event study estimates a modest, uncertain decline in search volume after adoption, with little change in composition.'
				]}
				note="389 donors overall; 209 paired ChatGPT and Google donors; 468,141 requests in the within-user routing model."
			/>
		</div>
	</div>
	<article class="flow prose">
		<p class="lede">
			Public and academic debates question whether generative AI will displace, cannibalize or
			complement web search. Server-side log studies analyze prompts or queries at scale but are
			blind to off-platform behavior; browsing panels log domain visits rather than query text; and
			surveys are limited by recall. Little of this evidence follows the same person across tools.
		</p>
		<p>
			We analyze complete, user-donated account histories from the same individuals in India,
			capturing the exact text and timestamps of every interaction. {C.donors} people exported and donated
			their ChatGPT histories and their Google activity archives, covering Google Search, YouTube and
			Gemini. That is
			{n(C.records.google_search)} Google searches, {n(C.records.chatgpt)} ChatGPT conversations and {n(
				C.records.youtube_search
			)} YouTube searches. Most comparisons below use the {C.paired} people who donated both ChatGPT and
			Google, across January 2023 to February 2026. A unified taxonomy classifies every request by
			<span class="highlight cool">topic</span> (ten domains) and by
			<span class="highlight hot">functional intent</span> (eight categories), so that routing can be
			compared across systems and within individual users.
		</p>
		<figure class="fig wide">
			<p class="fig-title">Four donated histories from the same people</p>
			<ul class="sources">
				{#each sources as s (s.brand)}
					<li>
						<span class="logo"><BrandIcon name={s.brand} tint /></span>
						<b class="ui">{s.name}</b>
						<span class="num big">{n(s.n)}</span>
						<span class="ui unit">{s.unit}</span>
						<span class="ui span">{s.span}</span>
					</li>
				{/each}
			</ul>
			<p class="fig-note">
				Records across all {C.donors} donors and years, from Table 1 of the paper. YouTube also includes
				{n(C.records.youtube_watched)} watched video titles. Cross-platform comparisons use the {C.paired}
				people who donated both ChatGPT and Google, from January 2023 to February 2026.
			</p>
		</figure>
	</article>

	<section class="flow">
		<figure class="fig wide">
			<p class="fig-title">How people split one task between a chatbot and a search engine</p>
			<p class="fig-sub">
				The pattern from reading full histories, with how the median person routes each kind of
				request
			</p>
			<ToolLoop />
			<p class="fig-note">
				Bars: within-person medians for the {C.paired} people who donated both ChatGPT and Google histories.
				People search about twenty times for every ChatGPT conversation.
			</p>
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="s-intent">
				<span class="kicker">
					<LayoutGrid class="icon" aria-hidden="true" /> 2 · Topic and intent
				</span>
				<h2>Platforms differ by functional intent, not topic</h2>
			</header>
			<p>
				The platforms overlap extensively in subject matter. Technology &amp; Computing is the
				single largest topic across ChatGPT (37.5%), Gemini (35.2%) and Google Search (25.1%).
				Entertainment dominates YouTube, and content drafting appears frequently on conversational
				AI, but no <span class="highlight cool">topic</span> is exclusive to a single interface.
			</p>
			<p>
				Instead, platforms diverge sharply in the
				<span class="highlight hot">functional move</span> requested. On ChatGPT, requests focus on creation
				and problem-solving: programming code, formal correspondence, document formatting, and personalized
				situational advice. On Google, users search for destinations and facts, such as a banking portal
				or today’s gold rate. On YouTube, Access dominates (59.4%), followed by instructional queries
				for physical tasks and tutorials.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">What people ask each platform for</p>
			<p class="fig-sub">
				Switch between topic and functional intent to compare how people use each platform.
			</p>
			<ShareGrid />
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="s-within">
				<span class="kicker">
					<Shuffle class="icon" aria-hidden="true" /> 3 · Within individual users
				</span>
				<h2>The functional division holds within each user</h2>
			</header>
			<p>
				Platform averages could reflect different users rather than different uses. We therefore
				compute, for each user and intent, the share of requests routed to ChatGPT rather than
				Google Search.
			</p>
			<p>
				Participants issue roughly twenty Google queries for every ChatGPT conversation. Even so,
				the routing share is highest for <span class="highlight hot">Strategic guidance</span>
				(median 49%), followed by Deliverable (25%), Instructional guidance (21%) and Conceptual knowledge
				(12%), while dropping near zero for Evaluative guidance, Concrete knowledge, Access and Contextual
				knowledge. Relative to a Concrete fact lookup, the odds that a user directs a request to ChatGPT
				rather than Google are {info.odds.strategic} times higher for Strategic guidance.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Share of each kind of request sent to ChatGPT rather than Google</p>
			<p class="fig-sub">Within each person, for the {C.paired} people who donated both</p>
			<RoutingDots />
		</figure>
		<div class="prose">
			<p>
				Participants vary in their degree of adoption: the interquartile range for Strategic
				guidance routing spans from 15% to 77%. The directional ordering is shared. Ranking the
				eight intents for each individual gives Kendall’s W = {info.kendall.w}, and for {Math.round(
					info.kendall.top_two * 100
				)}% of users the single most assistant-directed intent is either Strategic guidance or
				Deliverable. When individuals seek personal advice or finished artifacts, they turn to
				conversational assistants; when they seek verifiable facts or web resources, they remain
				with search.
			</p>
		</div>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="s-adoption">
				<span class="kicker">
					<TrendingDown class="icon" aria-hidden="true" /> 4 · Around adoption
				</span>
				<h2>An estimated decline in search volume, with little change in composition</h2>
			</header>
			<p>
				Under the substitution hypothesis, adopting an assistant should depress overall search
				traffic and specifically siphon away the queries that chatbots handle best: conceptual
				explanations and personal advice. We conduct an event study tracking {info.event.adopters} adopters
				relative to their own pre-adoption baseline, 26 weeks before to 26 weeks after each user’s first
				ChatGPT conversation.
			</p>
		</div>
		<figure class="fig wide">
			<EventStudy />
		</figure>
		<div class="prose">
			<p>
				Prior to adoption, 12.0% of an adopter’s Google queries were for categories a chatbot could
				serve. Following adoption, this share moved by only −0.4 percentage points, with no
				detectable pre-trend. Overall search volume was estimated to decline by approximately 11% (p
				= 0.07). The uncertainty means this is not firm evidence of a decline.
				<!-- prettier-ignore -->
				<span class="highlight">The results are consistent with assistants serving additional needs rather than directly replacing traditional search.</span>
			</p>
		</div>
	</section>

	<article class="flow prose">
		<header class="section-head" id="s-discuss">
			<span class="kicker"><Puzzle class="icon" aria-hidden="true" /> 5 · Discussion</span>
			<h2>Conversational AI serves unmet needs</h2>
		</header>
		<p>
			The two largest categories on ChatGPT are finished artifacts and personal advice. Neither
			category had a home in search: deliverables reach Google almost exclusively as download
			queries, and requests for situated advice account for less than one percent of Google traffic.
			For this cohort, the center of search is reaching named places and checking facts, and the
			assistant contests its edge.
		</p>
		<p>
			The stakes of these platform choices are high. A search engine returns sources and leaves
			synthesis and credibility judgments to the user. An assistant returns a single authoritative
			voice and shows little of where it came from. People send
			<span class="highlight hot">personal advice and explanation requests</span> to the single voice.
			Rather than merging the two systems, each could support the handoffs: an assistant’s plan could
			be exported as a set of editable web searches, and any system that merges the two functions should
			keep verification visible.
		</p>
		<div class="caveat">
			<p class="ui"><b>Who this is, and isn’t.</b></p>
			<p>
				The donors are platform users in India recruited through a crowdwork site: young (median age {C.median_age})
				and mostly men ({Math.round(C.men * 100)}%). Google’s generative search features were not
				broadly available in India during the study, so these are classic web searches. Labels come
				from a language-model classifier that agreed with hand labels 85% of the time; its mistakes
				cluster on the line between facts and explanations. All example requests are rephrased.
			</p>
		</div>

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<div>
				<h3>Donation</h3>
				<p>
					Participants exported their ChatGPT history with OpenAI’s export tool and their Google
					activity with Google Takeout, chose which archives to share, and were paid for their time.
					The study was approved by an institutional review board. Each ChatGPT or Gemini
					conversation counts once, by its opening prompt; each search or watched video counts once.
				</p>
				<h3>Labels</h3>
				<p>
					Every request was labelled with one of ten topics and one of eight intents in three
					families (knowledge, guidance, output). The classifier was validated against human labels
					on samples from every source.
				</p>
				<h3>Routing</h3>
				<p>
					For each person and intent with at least 20 requests, the share sent to ChatGPT rather
					than Google, and the within-person lift (that intent’s share of the person’s ChatGPT use
					divided by its share of their Google use). A conditional logit with people as strata gives
					odds ratios relative to fact lookups: {info.odds.strategic}× for personal advice, {info
						.odds.instructional}× for how-to, {info.odds.deliverable}× for making something.
				</p>
				<h3>Adoption</h3>
				<p>
					An event study over 26 weeks either side of each person’s first ChatGPT conversation, in
					two-week bins, with person and calendar fixed effects. A cohort that never adopted was not
					available: almost everyone who donated only Google data had used ChatGPT too.
				</p>
			</div>
		</section>
	</article>

	<StoryEnd next={['health', 'betting', 'tools']}>
		<PaperBox
			{pub}
			note="Numbers on this page come from the paper’s analysis files; the manuscript is in preparation."
		/>
	</StoryEnd>
</div>

<style>
	.wide {
		grid-column: wide;
	}
	section.flow {
		margin: 0;
	}
	.section-head,
	.methodology h2 {
		scroll-margin-top: 5.4rem;
	}
	.caveat b {
		font-size: 1.05rem;
	}
	/* Hero: a search pane of short keyword slips next to a chat pane of long, conversational bubbles. */
	.desk {
		display: grid;
		grid-template-columns: 1fr 1.25fr;
		gap: 0.9rem;
		max-width: 31rem;
		margin: 0 auto;
	}
	.pane {
		position: relative;
		display: flex;
		flex-direction: column;
		padding: 0.8rem 0.85rem 0.7rem;
	}
	.search {
		align-self: start;
	}
	.sources {
		list-style: none;
		margin: 0.4rem 0 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(4, minmax(0, 1fr));
		gap: 0.75rem;
	}
	@media (max-width: 44rem) {
		.sources {
			grid-template-columns: repeat(2, minmax(0, 1fr));
		}
	}
	.sources li {
		display: flex;
		flex-direction: column;
		gap: 0.1rem;
		padding: 1rem 1.1rem;
		background: var(--card);
		border: 1px solid var(--rule);
		border-radius: 12px;
	}
	.sources .logo {
		font-size: 1.9rem;
		line-height: 1;
		margin-bottom: 0.5rem;
	}
	.sources b {
		font-size: 0.95rem;
	}
	.sources .big {
		font-family: var(--f-head);
		font-size: clamp(1.35rem, 2.4vw, 1.75rem);
		font-weight: 750;
		line-height: 1.15;
	}
	.sources .unit {
		font-size: 0.85rem;
		color: var(--ink-2);
	}
	.sources .span {
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.3rem;
	}
	.cap {
		display: flex;
		align-items: center;
		gap: 0.4em;
		font-size: 0.78rem;
		font-weight: 750;
		color: var(--ink-2);
		margin-bottom: 0.7rem;
	}
	.pill {
		display: flex;
		align-items: center;
		gap: 0.45em;
		margin: 0 0 0.45rem;
		padding: 0.3rem 0.7rem;
		border: 1.5px solid var(--ink-line);
		border-radius: 999px;
		font-family: var(--f-ui);
		font-size: 0.88rem;
		white-space: nowrap;
	}
	.pill :global(.icon) {
		color: var(--ink-3);
		flex: 0 0 auto;
	}
	.b {
		margin: 0 0 0.5rem auto;
		max-width: 95%;
		padding: 0.45rem 0.7rem;
		border-radius: 0.9rem 0.9rem 0.2rem 0.9rem;
		border: 1.5px solid var(--ink-line);
		background: var(--accent-soft);
		font-size: 0.86rem;
		line-height: 1.4;
	}
	.len {
		margin: 0.2rem 0 0;
		font-size: 0.7rem;
		font-weight: 750;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--accent-text);
	}
	.scribble {
		grid-column: 1 / -1;
		margin: 0;
		font-size: 0.8rem;
		color: var(--ink-3);
		text-align: center;
	}
	@media (max-width: 520px) {
		.desk {
			grid-template-columns: 1fr;
		}
	}
</style>
