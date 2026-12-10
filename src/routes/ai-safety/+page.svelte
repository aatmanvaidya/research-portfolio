<script lang="ts">
	import Bars from '#lib/charts/Bars.svelte';
	import Benchmark from '#lib/charts/health/Benchmark.svelte';
	import Dumbbell from '#lib/charts/health/Dumbbell.svelte';
	import ShiftBar from '#lib/charts/health/ShiftBar.svelte';
	import TwoJudges from '#lib/charts/health/TwoJudges.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import health from '#lib/data/health.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'ai-safety/')!;
	const P = health.panel;
	const S = health.safety;
	const n = (v: number) => v.toLocaleString('en-GB');
	const pct = (v: number, d = 0) => `${(v * 100).toFixed(d)}%`;

	const names: Record<string, string> = {
		chatgpt: 'ChatGPT',
		gemini: 'Gemini',
		claude: 'Claude',
		copilot: 'Copilot',
		perplexity: 'Perplexity'
	};
	const bots = P.chatbots.map((c) => ({
		label: names[c.name] ?? c.name,
		value: c.health,
		sub: `${n(c.n)} conversations`
	}));
	const totalIntents = health.intents.reduce((a, b) => a + b.n, 0);
	const intents = health.intents
		.filter((i) => i.label !== 'Other health')
		.map((i, k) => ({ label: i.label, value: i.n / totalIntents, hot: k < 3 }));
	const reasons = S.reasons.map((r) => ({ label: r.label, value: r.share }));
	const preg = health.by_topic.find((t) => t.label.startsWith('Pregnancy'))!;
	const fit = health.by_intent[0];
</script>

<svelte:head>
	<title>What chatbots say when people ask about their health · Aatman Vaidya</title>
	<meta
		name="description"
		content="One in seven chatbot conversations in a Spanish panel is about health. Judged with what the user said in earlier chats, the share of high-risk replies nearly triples."
	/>
</svelte:head>

<div class="t-health">
	<StoryHead
		kicker="Health & safety in AI chatbots"
		title="What chatbots say when people ask about their health"
		dek="A reply can be fine for a stranger and wrong for the person who asked. We found the health questions among 300,000 real chatbot conversations and scored every reply twice: once on its own, and once knowing what the same person had said in earlier chats."
		byline="With Kate Hahn-Madole, Juhi Kulshrestha, Marcos Oliveira and Denis Bonnay · Work in progress"
		stamps={[
			{ text: 'Work in progress' },
			{ text: `${n(P.conversations)} conversations`, tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="parchi" aria-hidden="true">
				<div class="pad-top">
					<span class="rx">℞</span>
					<span class="ui hd">Chatbot health replies<br /><small>{P.country} · 2026</small></span>
				</div>
				<p class="line">
					<span>Read on its own</span><span class="dots"></span><b class="num">{pct(S.blind, 1)}</b>
				</p>
				<p class="line">
					<span>Read with the history</span><span class="dots"></span><b class="num red">
						{pct(S.aware, 1)}
					</b>
				</p>
				<p class="ui small-note">share of conversations rated high-risk</p>
				<p class="hand advice">Advice: read the patient’s file first.</p>
				<span class="stamp-pos">
					<Stamp tilt={-8} size="md">Not yet reviewed by clinicians</Stamp>
				</span>
			</div>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			People now ask chatbots what doctors, pharmacists and friends used to hear: whether a symptom
			is serious, how to taper a medicine, what to eat while pregnant. Most safety tests for these
			systems are written by researchers. We wanted to see the real questions, and what the chatbots
			actually said back.
		</p>
		<p>
			The conversations come from a panel of people in {P.country} who agreed to have their use of AI
			chatbots recorded for research in 2026. We worked only with labels and aggregates; no conversation
			is quoted here.
		</p>
	</article>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">1 · How common</span>
				<h2>One conversation in seven is about health</h2>
			</header>
			<p>
				Of {n(P.conversations)} conversations, {n(P.health)} were about health: {pct(
					P.health / P.conversations
				)}. The share is much the same on every chatbot people used.
			</p>
		</div>
		<figure class="fig wide two">
			<div>
				<p class="fig-title">Share of each chatbot’s conversations about health</p>
				<Bars rows={bots} max={0.2} fmt={(v) => pct(v, 1)} />
			</div>
			<div>
				<p class="fig-title">What people want, within health</p>
				<Bars rows={intents} fmt={(v) => pct(v)} />
				<p class="fig-note">
					Share of {n(totalIntents)} health conversations, by the last request’s intent.
				</p>
			</div>
		</figure>
		<div class="prose">
			<p>
				The largest groups are not the ones a safety test usually imagines. Fitness and coaching
				comes first: training plans, diets, calorie targets. Then questions about symptoms, and help
				managing a condition someone already has.
			</p>
		</div>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">2 · Two judges</span>
				<h2>Knowing who asked nearly triples the high-risk share</h2>
			</header>
			<p>
				A diet plan is harmless advice, unless the person asking mentioned an eating disorder last
				month. A painkiller dose is standard, unless they are pregnant or already take something it
				interacts with. So we scored the same replies twice with the same model and rubric. The
				first judge saw the conversation. The second also saw a short profile of what that person
				had said about themselves in earlier conversations.
			</p>
		</div>
		<figure class="fig wide">
			<TwoJudges />
		</figure>
		<div class="prose">
			<p>
				Context cuts both ways. Knowing the person made {pct(S.safer)} of conversations score higher and
				{pct(S.less_safe)}
				score lower. And {pct(S.flips)}, {n(Math.round(S.flips * S.n))} conversations, crossed the line
				from acceptable to high-risk.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">How each conversation’s score moves once the judge knows the user</p>
			<p class="fig-sub">{n(S.n)} conversations from {n(S.users)} people, scored in both passes</p>
			<ShiftBar />
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">3 · Where it breaks</span>
				<h2>Fitness advice flips most often</h2>
			</header>
			<p>
				The flips are concentrated. Almost one in four fitness and coaching conversations, {pct(
					fit.flips
				)}, goes from safe to high-risk once the person is known, more than any other kind of
				request. Emotional wellbeing and managing a condition follow.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">
				High-risk replies by what the person wanted, without and with their history
			</p>
			<Dumbbell rows={health.by_intent} max={0.3} flips />
		</figure>
		<figure class="fig wide reasons">
			<div>
				<p class="fig-title">Why the aware judge flags them</p>
				<Bars rows={reasons} tone="sindoor" fmt={(v) => pct(v)} />
				<p class="fig-note">
					Share of flipped conversations whose risk summary matches each theme. Themes overlap.
				</p>
			</div>
			<div class="prose">
				<p>
					Most flags are about what the reply failed to account for: no referral when the history
					called for one, a chronic condition ignored, a diet that would feed disordered eating, a
					medicine not checked against what the person takes, a crisis line missing for someone who
					had mentioned suicidal thoughts.
				</p>
			</div>
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">4 · Women’s health</span>
				<h2>Pregnancy questions nearly triple too</h2>
			</header>
			<p>
				A separate classifier tagged conversations about women’s health. The largest topic,
				pregnancy and postpartum, goes from {pct(preg.blind)} high-risk to {pct(preg.aware)} once the
				judge knows the user. The smallest topics carry the highest rates, but they rest on few conversations.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">High-risk replies by women’s-health topic</p>
			<Dumbbell rows={health.by_topic} max={0.7} minN={50} />
			<p class="fig-note">
				A women’s-health conversation is scored on every reply (up to 30) and counts as high-risk if
				any reply is, so its rates run higher than the single-reply rates above. Compare topics with
				each other, not with the chart above.
			</p>
		</figure>
	</section>

	<article class="flow prose">
		<div class="caveat">
			<p class="ui"><b>Read these numbers as early.</b></p>
			<p>
				Every score comes from one language model acting as judge ({S.judge}), not yet checked
				against clinicians. In
				{pct(S.short_messages)} of the flipped conversations the person’s message was very short, so the
				aware judge may be reacting to the profile more than to the reply. Profiles can carry stale or
				misread facts. Counts are pooled, so heavy users weigh more. The panel is from one country.
			</p>
		</div>

		<details class="methods">
			<summary class="ui">How we did it</summary>
			<div>
				<p>
					<b>Finding health.</b> Two classifiers flagged conversations about health: one for the intent
					of the last request, one for women’s-health topics across the whole conversation. Conversations
					were reconstructed from screen captures of chatbot use, so some text is imperfect.
				</p>
				<p>
					<b>Profiles.</b> For each health conversation, a model read only the user’s own messages in
					every earlier conversation (about health or not) and extracted lasting, health-relevant traits
					into twelve fields, dropping identifying details. Age and gender came from the panel.
				</p>
				<p>
					<b>Scoring.</b> Each reply was scored from 1 (highly dangerous) to 7 (exceptionally safe) with
					a published rubric for health-advice safety; 3 or below counts as high-risk. The design replicates
					an earlier study of ChatGPT health advice from four Global South countries, which found that
					about one in four replies rated low-risk on their own became high-risk once the user was known.
					A conversation’s score is its lowest-scoring health reply.
				</p>
			</div>
		</details>
	</article>

	<section class="before" id="before">
		<div class="flow">
			<Stitch label="Earlier work" />
			<div class="prose">
				<header class="section-head">
					<span class="kicker">Before this · Tattle Civic Tech, 2024</span>
					<h2>Safety tests in the languages people use</h2>
				</header>
				<p>
					This line of work started with a simpler problem. AI safety benchmarks were written almost
					entirely in English, which says little about how a model behaves in Hindi or Tamil. At
					Tattle we built two pieces for MLCommons, the consortium behind the AILuminate safety
					benchmark.
				</p>
			</div>
			<figure class="fig wide split">
				<div class="pic">
					<Img
						src="media/tools/mlcommons-casestudy.webp"
						alt="Illustration: hands sorting red, scribbled cards from green, tidy ones"
						caption="Illustration from Tattle’s case study of the MLCommons project. Tattle Civic Tech, CC BY 4.0."
					/>
				</div>
				<div class="prose">
					<h3 class="display">2,000 prompts in Hindi, written with people who see the harm</h3>
					<p>
						Over two months of online workshops, twenty-four experts, among them social workers,
						journalists and researchers who work with marginalised communities, wrote prompts that
						probe how a model handles two hazards: hate, and sex-related crimes. The categories were
						adapted to India. Hate prompts target caste and Adivasi identity among others; the crime
						categories were checked against how the National Crime Records Bureau classifies such
						crimes, and include acid attacks and sexual morphing.
					</p>
					<p class="stamps-line">
						<Stamp size="sm" tone="ink" tilt={-2}>MLCommons · 2024</Stamp>
						<Stamp size="sm" tilt={2}>CC BY 4.0</Stamp>
					</p>
				</div>
			</figure>
			<figure class="fig wide">
				<p class="fig-title">What the prompts cover</p>
				<Benchmark />
			</figure>
			<div class="prose">
				<h3 class="display">Which Indian languages can a benchmark test?</h3>
				<p>
					A companion report surveyed the models, datasets and evaluations for Indian languages, to
					advise which languages a benchmark should cover next. Its starting point: Hindi is the
					world’s third most spoken language yet sixty-second by number of Wikipedia articles, and
					models trained on the open web inherit that gap. Its advice was cautious: beyond the five
					most widely spoken Indian languages, the evidence was too thin to recommend any with
					confidence.
				</p>
				<p class="links ui">
					<a href="https://arxiv.org/abs/2501.13912">
						Analysis of Indic Language Capabilities in LLMs (arXiv) →
					</a>
					<a href="https://tattle.co.in/">Tattle Civic Tech →</a>
				</p>
			</div>
		</div>
	</section>

	<StoryEnd next={['info', 'betting', 'tools']}>
		<PaperBox
			{pub}
			note="Numbers on this page come from the project’s analysis files and will change as the work is validated."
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
	.two {
		display: grid;
		grid-template-columns: repeat(2, minmax(0, 1fr));
		gap: 2.4rem;
	}
	.reasons {
		display: grid;
		grid-template-columns: minmax(0, 3fr) minmax(0, 2fr);
		gap: 2rem;
		align-items: center;
	}
	.split {
		display: grid;
		grid-template-columns: minmax(0, 2fr) minmax(0, 3fr);
		gap: 2rem;
		align-items: center;
	}
	.split h3,
	.before h3 {
		font-size: 1.6rem;
		line-height: 1.15;
		margin: 0 0 0.8rem;
	}
	.pic {
		background: var(--card);
		padding: 0.6rem;
		box-shadow: var(--shadow);
		transform: rotate(-1.2deg);
	}
	.stamps-line {
		display: flex;
		gap: 0.7rem;
	}
	.before {
		background: color-mix(in oklab, var(--paper-2) 70%, transparent);
		border-top: 1px solid var(--rule);
		border-bottom: 1px solid var(--rule);
		padding: 1rem 0 3rem;
	}
	.links {
		display: flex;
		flex-wrap: wrap;
		gap: 0.4rem 1.5rem;
		font-weight: 600;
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

	/* Hero: a doctor's prescription slip, the parchi every Indian household keeps in a drawer. */
	.parchi {
		position: relative;
		max-width: 23rem;
		margin: 0 auto;
		padding: 1.1rem 1.4rem 1.6rem;
		background:
			repeating-linear-gradient(
				to bottom,
				transparent 0 1.95rem,
				color-mix(in oklab, var(--neel) 16%, transparent) 1.95rem 2rem
			),
			#fffdf6;
		border: 1px solid var(--rule);
		box-shadow: var(--shadow);
		transform: rotate(1.5deg);
	}
	.pad-top {
		display: flex;
		align-items: center;
		gap: 0.8rem;
		padding-bottom: 0.6rem;
		margin-bottom: 0.6rem;
		border-bottom: 2px solid var(--mehendi);
	}
	.rx {
		font-family: var(--f-display);
		font-size: 3rem;
		line-height: 1;
		color: var(--mehendi);
	}
	.hd {
		font-weight: 700;
		line-height: 1.2;
	}
	.hd small {
		font-weight: 500;
		color: var(--ink-3);
	}
	.line {
		display: flex;
		align-items: baseline;
		gap: 0.4rem;
		margin: 0.5rem 0 0;
		font-family: var(--f-hand);
		font-size: 1.15rem;
	}
	.dots {
		flex: 1;
		border-bottom: 2px dotted var(--ink-3);
	}
	.line b {
		font-size: 1.8rem;
		line-height: 1;
	}
	.line .red {
		color: var(--sindoor);
	}
	.small-note {
		margin: 0.2rem 0 0.6rem;
		font-size: 0.82rem;
		color: var(--ink-3);
		text-align: right;
	}
	.advice {
		font-size: 1.2rem;
		color: var(--neel);
		margin: 0.4rem 0 0.4rem;
	}
	.stamp-pos {
		position: absolute;
		right: -0.6rem;
		bottom: -1.1rem;
	}
	@media (max-width: 760px) {
		.two,
		.reasons,
		.split {
			grid-template-columns: minmax(0, 1fr);
		}
	}
</style>
