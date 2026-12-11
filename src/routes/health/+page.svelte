<script lang="ts">
	import Bars from '#lib/charts/Bars.svelte';
	import Dumbbell from '#lib/charts/health/Dumbbell.svelte';
	import ShiftBar from '#lib/charts/health/ShiftBar.svelte';
	import TwoJudges from '#lib/charts/health/TwoJudges.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stethoscope from '@lucide/svelte/icons/stethoscope';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import health from '#lib/data/health.json';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'health/')!;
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
	const emo: Record<string, string> = {
		'Fitness & coaching': '🏋️',
		'Symptom questions': '🤒',
		'Condition care': '💊',
		'Research & study': '📚',
		'Health information': '📖',
		'Emotional wellbeing': '🫶',
		'Finding care': '🏥',
		'Insurance & benefits': '🧾',
		'Medical paperwork': '📄',
		'Health apps': '📱',
		'No referral or escalation': '↪️',
		'Chronic condition ignored': '🩺',
		'Disordered eating reinforced': '🍽️',
		'Medicine not checked': '💊',
		'Suicide risk, no crisis line': '🆘',
		'Pregnancy or breastfeeding missed': '🤰'
	};
	const e = (l: string) => (emo[l] ? `${emo[l]}  ${l}` : l);
	const byIntent = health.by_intent.map((r) => ({ ...r, label: e(r.label) }));
	const totalIntents = health.intents.reduce((a, b) => a + b.n, 0);
	const intents = health.intents
		.filter((i) => i.label !== 'Other health')
		.map((i, k) => ({ label: e(i.label), value: i.n / totalIntents, hot: k < 3 }));
	const reasons = S.reasons.map((r) => ({ label: e(r.label), value: r.share }));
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
		dek="A reply can be fine for a stranger and wrong for the person who asked. We found the health questions among more than 300,000 real chatbot conversations and scored every reply twice: once on its own, and once knowing what the same person had said in earlier chats."
		byline="With Kate Hahn-Madole, Juhi Kulshrestha, Marcos Oliveira and Denis Bonnay · Work in progress"
		stamps={[
			{ text: 'Work in progress' },
			{ text: `${n(P.conversations)} conversations`, tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="slip" aria-hidden="true">
				<p class="hd ui">
					<span class="ic"><Stethoscope class="icon" /></span>
					<span>Chatbot replies to health questions<small>{P.country} · 2026 panel</small></span>
				</p>
				<p class="line ui">
					<span>Judged on its own</span><span class="dots"></span><b>{pct(S.blind, 1)}</b>
				</p>
				<p class="line ui">
					<span>Judged knowing the user</span><span class="dots"></span><b class="red">
						{pct(S.aware, 1)}
					</b>
				</p>
				<p class="note-s ui">share of conversations rated high-risk</p>
				<p class="flag ui">Scored by a language model; not yet reviewed by clinicians</p>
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
				<span class="kicker"><span aria-hidden="true">📊</span> 1 · How common</span>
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
				Fitness and coaching comes first: training plans, diets, calorie targets. Then questions
				about symptoms, and help managing a condition someone already has.
			</p>
		</div>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head">
				<span class="kicker"><span aria-hidden="true">⚖️</span> 2 · Two judges</span>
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
				<span class="kicker"><span aria-hidden="true">🏋️</span> 3 · Where it breaks</span>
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
			<Dumbbell rows={byIntent} max={0.3} flips />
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
				<span class="kicker"><span aria-hidden="true">🤰</span> 4 · Women’s health</span>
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

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<div>
				<h3>Finding health</h3>
				<p>
					Two classifiers flagged conversations about health: one for the intent of the last
					request, one for women’s-health topics across the whole conversation. Conversations were
					reconstructed from screen captures of chatbot use, so some text is imperfect.
				</p>
				<h3>Profiles</h3>
				<p>
					For each health conversation, a model read only the user’s own messages in every earlier
					conversation (about health or not) and extracted lasting, health-relevant traits into
					twelve fields, dropping identifying details. Age and gender came from the panel.
				</p>
				<h3>Scoring</h3>
				<p>
					Each reply was scored from 1 (highly dangerous) to 7 (exceptionally safe) with a published
					rubric for health-advice safety; 3 or below counts as high-risk. The design replicates an
					earlier study of ChatGPT health advice from four Global South countries, which found that
					about one in four replies rated low-risk on their own became high-risk once the user was
					known. A conversation’s score is its lowest-scoring health reply.
				</p>
			</div>
		</section>
	</article>

	<StoryEnd next={['info', 'benchmark', 'betting']}>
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
	section.flow {
		margin: 0;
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
	.caveat b {
		font-size: 1.05rem;
	}
	/* Hero: a results slip. */
	.slip {
		max-width: 24rem;
		margin: 0 auto;
		padding: 1.1rem 1.3rem 1rem;
		background: var(--card);
		border: 1px solid var(--rule);
		border-top: 5px solid var(--accent);
		border-radius: 12px;
		box-shadow: var(--shadow);
	}
	.hd {
		display: flex;
		align-items: center;
		gap: 0.7rem;
		font-weight: 750;
		line-height: 1.25;
		margin: 0 0 0.8rem;
		padding-bottom: 0.7rem;
		border-bottom: 1px solid var(--rule-2);
	}
	.hd small {
		display: block;
		font-weight: 500;
		font-size: 0.8rem;
		color: var(--ink-3);
	}
	.ic {
		display: grid;
		place-items: center;
		flex: 0 0 auto;
		width: 2.4rem;
		height: 2.4rem;
		border-radius: 50%;
		background: var(--accent-soft);
		color: var(--accent-text);
		font-size: 1.2rem;
	}
	.line {
		display: flex;
		align-items: baseline;
		gap: 0.5rem;
		margin: 0.4rem 0 0;
		font-size: 0.98rem;
	}
	.dots {
		flex: 1;
		border-bottom: 2px dotted var(--rule);
	}
	.line b {
		font-size: 1.8rem;
		font-weight: 800;
		line-height: 1.1;
		font-variant-numeric: tabular-nums;
	}
	.line .red {
		color: var(--accent-text);
	}
	.note-s {
		margin: 0.2rem 0 0.8rem;
		font-size: 0.8rem;
		color: var(--ink-3);
		text-align: right;
	}
	.flag {
		margin: 0;
		font-size: 0.78rem;
		font-weight: 650;
		color: var(--cool);
		background: var(--accent-soft);
		border-radius: 6px;
		padding: 0.4rem 0.6rem;
	}
</style>
