<script lang="ts">
	import EventStudy from '#lib/charts/info/EventStudy.svelte';
	import GuessGame from '#lib/charts/info/GuessGame.svelte';
	import Handoff from '#lib/charts/info/Handoff.svelte';
	import RoutingDots from '#lib/charts/info/RoutingDots.svelte';
	import ShareGrid from '#lib/charts/info/ShareGrid.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import info from '#lib/data/info.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'information-seeking/')!;
	const C = info.cohort;
	const n = (v: number) => v.toLocaleString('en-GB');
</script>

<svelte:head>
	<title>Search for facts, chat for everything else · Aatman Vaidya</title>
	<meta
		name="description"
		content="Donated ChatGPT and Google histories from 389 people in India show that people did not swap search for chatbots. They split the work by what they want."
	/>
</svelte:head>

<div class="t-info">
	<StoryHead
		kicker="How people seek information"
		title="Search for facts, chat for everything else"
		dek="Will chatbots replace search? We asked people in India to donate their complete ChatGPT, Google and YouTube histories, and read what they actually asked where. They did not swap one tool for the other. They split the work."
		byline="Aatman Vaidya and Kiran Garimella · In preparation for ACM TOCHI"
		stamps={[{ text: 'In preparation' }, { text: `${n(C.requests)} requests`, tone: 'ink' }]}
	>
		{#snippet art()}
			<div class="desk" aria-hidden="true">
				<div class="pane search">
					<span class="cap ui">search</span>
					<p class="pill"><span class="mag"></span>gold rate today</p>
					<p class="pill"><span class="mag"></span>disney plus hotstar</p>
					<p class="pill"><span class="mag"></span>infosys</p>
					<p class="pill"><span class="mag"></span>kurta pant set</p>
				</div>
				<div class="pane chat">
					<span class="cap ui">chat</span>
					<p class="b">can you make this resume professional for me</p>
					<p class="b">
						what if i do cfa level 1 and mba. how much salary i can get and does collage matter in
						it
					</p>
					<p class="b">write a program to check vowels, consonants, and numbers in Java</p>
				</div>
				<p class="hand scribble">searches are short, prompts are long</p>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			Since ChatGPT arrived, the forecast has been the same: chatbots will eat search. Most of the
			evidence comes from surveys, from traffic data, or from a single platform’s logs. Little of it
			follows the same person moving between tools from one day to the next.
		</p>
		<p>
			So we asked for the full record. Through a crowdwork platform, {C.donors} people in India exported
			and donated their ChatGPT conversation histories and their Google activity archives, covering Google
			Search, YouTube and Gemini. That is
			{n(C.records.google_search)} Google searches, {n(C.records.chatgpt)} ChatGPT conversations and {n(
				C.records.youtube_search
			)} YouTube searches. Most comparisons below use the {C.paired} people who donated both ChatGPT and
			Google, across January 2023 to February 2026. A language model, checked against hand labels, sorted
			each request by its topic and by what the person wanted from it.
		</p>
	</article>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">Before we start</span>
				<h2>Where would you have typed it?</h2>
			</header>
			<p>
				Six requests from the study, rephrased for privacy. Three were typed into Google, three into
				ChatGPT. Guess which.
			</p>
		</div>
		<figure class="fig wide">
			<GuessGame />
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">1 · Topics overlap, jobs do not</span>
				<h2>Same subjects, different work</h2>
			</header>
			<p>
				If you sort requests by subject, the platforms look much alike. Technology and computing is
				the largest topic on ChatGPT, on Gemini and on Google; finance, education and health appear
				everywhere. Only YouTube stands apart, with entertainment.
			</p>
			<p>
				Sort them instead by what the person wants, and they come apart. Searches are short and name
				a destination or a fact: a streaming service, an employer, a product, today’s gold price.
				Prompts are long, conversational, often in Hinglish, and ask for something to be made or for
				advice about the person’s own situation.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">What people ask each platform for</p>
			<p class="fig-sub">Flip between topic and intent. The bars stop agreeing.</p>
			<ShareGrid />
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">2 · Every person keeps the split</span>
				<h2>Advice goes to the chatbot. Places stay with search.</h2>
			</header>
			<p>
				Platform averages could hide two kinds of people, heavy chatbot users and heavy searchers.
				So we looked within each person: of all the times someone wanted personal advice, what share
				did they take to ChatGPT rather than Google?
			</p>
			<p>
				People search roughly twenty times for every ChatGPT conversation, which makes the result
				more striking. The median person sent half of their requests for personal advice to ChatGPT,
				a quarter of their requests for something to be made, and almost none of their requests to
				reach a site or check something local.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Share of each kind of request sent to ChatGPT rather than Google</p>
			<p class="fig-sub">Within each person, for the {C.paired} people who donated both</p>
			<RoutingDots />
		</figure>
		<div class="prose">
			<p>
				People differ in how much they use the assistant: the middle half of people send anywhere
				from 15 to 77 percent of their personal-advice requests to it. They agree on the order.
				Ranking the eight intents person by person gives a concordance of {info.kendall.w} on a scale
				where 1 is perfect agreement, and for {Math.round(info.kendall.top_two * 100)}
				percent of people the intent they most often take to ChatGPT is personal advice or making something.
			</p>
		</div>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">3 · One task, two tools</span>
				<h2>The plan comes from the chatbot. The pieces come from search.</h2>
			</header>
			<p>
				The numbers say where requests land, not how they connect. For that we read fifteen people’s
				histories in full, in order, from their first ChatGPT conversation on. The same sequence
				kept recurring. A need goes to the assistant as a situation and comes back as a plan, a
				draft or a list of named things. The person then goes to Google to find those things.
			</p>
		</div>
		<figure class="fig wide">
			<Handoff />
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">4 · Did the chatbot eat search?</span>
				<h2>A little less searching, and the same kind</h2>
			</header>
			<p>
				If chatbots replace search, adopting one should do two things: cut how much a person
				searches, and take away the searches a chatbot handles best, the explanations and the
				advice. For {info.event.adopters} people whose Google history reaches back far enough, we compared
				each one with their own past in the half year before and after their first ChatGPT conversation.
			</p>
		</div>
		<figure class="fig wide">
			<EventStudy />
		</figure>
		<div class="prose">
			<p>
				Searching dipped by about a tenth, and even that is not firmly distinguishable from no
				change. What people searched for did not move at all: before adoption, 12 percent of their
				searches were the kind a chatbot could serve, and afterwards it was the same within half a
				point. The chatbot added a new kind of request, the made thing and the personal question
				asked in full, rather than taking over the old ones.
			</p>
		</div>
	</section>

	<article class="flow prose">
		<Stitch label="What it means" />
		<p>
			For anyone designing or regulating these tools, the useful unit is not the platform but the
			task. People already treat a chatbot and a search engine as two halves of one workflow, and
			they carry text between them by hand. That is where errors, unverified advice and lost context
			can slip in, and where better design could help.
		</p>
		<div class="caveat">
			<p class="ui"><b>Who this is, and isn’t.</b></p>
			<p>
				The donors are platform users in India recruited through a crowdwork site: young (median age {C.median_age})
				and mostly men ({Math.round(C.men * 100)} percent). Google’s generative search features were not
				broadly available in India during the study, so these are classic web searches. Labels come from
				a language-model classifier that agreed with hand labels 85 percent of the time; its mistakes
				cluster on the line between facts and explanations. All example requests are rephrased.
			</p>
		</div>

		<details class="methods">
			<summary class="ui">How we did it</summary>
			<div>
				<p>
					<b>Donation.</b> Participants exported their ChatGPT history with OpenAI’s export tool and their
					Google activity with Google Takeout, chose which archives to share, and were paid for their
					time. The study was approved by an institutional review board. Each ChatGPT or Gemini conversation
					counts once, by its opening prompt; each search or watched video counts once.
				</p>
				<p>
					<b>Labels.</b> Every request was labelled with one of ten topics and one of eight intents in
					three families (knowledge, guidance, output). The classifier was validated against human labels
					on samples from every source.
				</p>
				<p>
					<b>Routing.</b> For each person and intent with at least 20 requests, the share sent to
					ChatGPT rather than Google, and the within-person lift (that intent’s share of the
					person’s ChatGPT use divided by its share of their Google use). A conditional logit with
					people as strata gives odds ratios relative to fact lookups: {info.odds.strategic}× for
					personal advice, {info.odds.instructional}× for how-to, {info.odds.deliverable}× for
					making something.
				</p>
				<p>
					<b>Adoption.</b> An event study over 26 weeks either side of each person’s first ChatGPT conversation,
					in two-week bins, with person and calendar fixed effects. A cohort that never adopted was not
					available: almost everyone who donated only Google data had used ChatGPT too.
				</p>
			</div>
		</details>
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
	section {
		margin: 3rem 0;
	}
	.caveat b {
		font-size: 1.05rem;
	}
	.methods {
		margin: 2.5rem 0 1rem;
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

	/* Hero: a search pane of short keyword slips next to a chat pane of long, conversational bubbles. */
	.desk {
		position: relative;
		display: grid;
		grid-template-columns: 1fr 1.25fr;
		gap: 1rem;
		max-width: 30rem;
		margin: 0 auto;
		padding-bottom: 2rem;
	}
	.pane {
		position: relative;
		padding: 1.6rem 0.9rem 0.9rem;
		background: var(--card);
		border: 1px solid var(--rule);
		box-shadow: var(--shadow);
	}
	.search {
		transform: rotate(-2.5deg);
		align-self: start;
		margin-top: 1.5rem;
	}
	.chat {
		transform: rotate(1.8deg);
	}
	.cap {
		position: absolute;
		top: 0.45rem;
		left: 0.9rem;
		font-size: 0.75rem;
		letter-spacing: 0.16em;
		text-transform: uppercase;
		color: var(--ink-3);
		font-weight: 700;
	}
	.pill {
		position: relative;
		margin: 0 0 0.5rem;
		padding: 0.3rem 0.6rem 0.2rem 1.7rem;
		border: 1px solid var(--rule);
		border-radius: 999px;
		background: #fff;
		font-family: var(--f-ui);
		font-size: 0.95rem;
		white-space: nowrap;
	}
	.mag {
		position: absolute;
		left: 0.6rem;
		top: 50%;
		width: 0.55rem;
		height: 0.55rem;
		border: 1.5px solid var(--ink-3);
		border-radius: 50%;
		transform: translateY(-60%);
	}
	.b {
		margin: 0 0 0.55rem auto;
		max-width: 95%;
		padding: 0.45rem 0.7rem;
		border-radius: 0.9rem 0.9rem 0.2rem 0.9rem;
		background: color-mix(in oklab, var(--neel) 12%, #fff);
		border: 1px solid color-mix(in oklab, var(--neel) 30%, transparent);
		font-size: 0.9rem;
		line-height: 1.4;
	}
	.scribble {
		position: absolute;
		left: 10%;
		bottom: 0;
		margin: 0;
		font-size: 1.15rem;
		color: var(--neel);
		transform: rotate(-3deg);
	}
	@media (max-width: 520px) {
		.desk {
			grid-template-columns: 1fr;
		}
		.search {
			margin-top: 0;
		}
	}
</style>
