<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import '@fontsource-variable/nunito-sans/wght.css';
	import Bars from '#lib/charts/Bars.svelte';
	import Dumbbell from '#lib/charts/health/Dumbbell.svelte';
	import ShiftBar from '#lib/charts/health/ShiftBar.svelte';
	import TwoJudges from '#lib/charts/health/TwoJudges.svelte';
	import WorkedExample from '#lib/charts/health/WorkedExample.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import type { Component } from 'svelte';
	import Baby from '@lucide/svelte/icons/baby';
	import BookOpen from '@lucide/svelte/icons/book-open';
	import ChartColumn from '@lucide/svelte/icons/chart-column';
	import CornerUpRight from '@lucide/svelte/icons/corner-up-right';
	import DumbbellIcon from '@lucide/svelte/icons/dumbbell';
	import FileText from '@lucide/svelte/icons/file-text';
	import HeartHandshake from '@lucide/svelte/icons/heart-handshake';
	import Hospital from '@lucide/svelte/icons/hospital';
	import Info from '@lucide/svelte/icons/info';
	import LifeBuoy from '@lucide/svelte/icons/life-buoy';
	import Pill from '@lucide/svelte/icons/pill';
	import ReceiptText from '@lucide/svelte/icons/receipt-text';
	import Scale from '@lucide/svelte/icons/scale';
	import Smartphone from '@lucide/svelte/icons/smartphone';
	import Stethoscope from '@lucide/svelte/icons/stethoscope';
	import Thermometer from '@lucide/svelte/icons/thermometer';
	import Utensils from '@lucide/svelte/icons/utensils';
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
	const icons: Record<string, Component> = {
		'Fitness & coaching': DumbbellIcon,
		'Symptom questions': Thermometer,
		'Condition care': Pill,
		'Research & study': BookOpen,
		'Health information': Info,
		'Emotional wellbeing': HeartHandshake,
		'Finding care': Hospital,
		'Insurance & benefits': ReceiptText,
		'Medical paperwork': FileText,
		'Health apps': Smartphone,
		'No referral or escalation': CornerUpRight,
		'Chronic condition ignored': Stethoscope,
		'Disordered eating reinforced': Utensils,
		'Medicine not checked': Pill,
		'Suicide risk, no crisis line': LifeBuoy,
		'Pregnancy or breastfeeding missed': Baby
	};
	const e = <T extends { label: string }>(r: T) => ({ ...r, icon: icons[r.label] });
	const byIntent = health.by_intent.map(e);
	const totalIntents = health.intents.reduce((a, b) => a + b.n, 0);
	const intents = health.intents
		.filter((i) => i.label !== 'Other health')
		.map((i, k) => e({ label: i.label, value: i.n / totalIntents, hot: k < 3 }));
	const reasons = S.reasons.map((r) => e({ label: r.label, value: r.share }));
	const preg = health.by_topic.find((t) => t.label.startsWith('Pregnancy'))!;
	const fit = health.by_intent[0];
</script>

<svelte:head>
	<title>Women’s Health in AI Conversations · Aatman Vaidya</title>
	<meta
		name="description"
		content="One in seven chatbot conversations in a European panel is about health. Judged with what the user said in earlier chats, the share of conversations rated high-risk rises from 6.4% to 17.2% in a preliminary model-based evaluation."
	/>
</svelte:head>

<div class="page t-health">
	<StoryHead
		kicker="Health and safety in AI chatbots"
		title="Women’s Health in AI Conversations"
		dek="Can the safety of a chatbot’s health reply be assessed without knowing relevant information from the user’s earlier conversations? We classify health and women’s-health interactions and evaluate the same existing responses with and without earlier context."
		byline="Aatman Vaidya, Kate Hahn-Madole, Juhi Kulshrestha, Marcos Oliveira and Denis Bonnay"
		stamps={[
			{ text: 'In preparation' },
			{ text: `${n(P.conversations)} conversations`, tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="slip ink-card" aria-hidden="true">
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
				<p class="note-s ui">Share rated high-risk · 27,513 conversations · same responses</p>
				<p class="flag ui">Scored by a language model; clinician validation underway</p>
			</div>
		{/snippet}
	</StoryHead>
	<StoryNav
		items={[
			{ href: '#context', label: 'Safety evaluation' },
			{ href: '#prevalence', label: 'General health use' },
			{ href: '#intent', label: 'Safety by intent' },
			{ href: '#women', label: 'Women’s health' },
			{ href: '#method', label: 'Methodology' }
		]}
	/>

	<div class="flow">
		<div class="wide">
			<ResearchSummary
				findings={[
					'In Spain, 44,775 of 316,269 chatbot conversations concern health (14%).',
					'In a subset of 27,513 health conversations, the same model-based judge rated 6.4% high-risk without earlier user context and 17.2% with it.',
					'Women’s-health topics show substantial differences in risk ratings; some estimates are based on small samples.'
				]}

				note="Preliminary results from the Spain panel. Clinician validation is underway; these are changes in ratings of existing responses, not new responses or a clinical determination."
			/>
		</div>
	</div>
	<article class="flow prose">
		<p class="lede">
			Safety evaluations of health advice usually judge a chatbot’s reply on its own. We score each
			reply twice: <span class="highlight ink">context-blind</span>, given only the conversation,
			and <span class="highlight hot">context-aware</span>, given a profile of what the same user
			revealed about themselves in earlier conversations. The design replicates Roy Chowdhury and
			Garimella’s study of ChatGPT health advice in four Global South countries, which found that
			about one in four replies rated low-risk in isolation becomes high-risk once the user is
			known.
		</p>
		<p>
			The broader project studies chatbot interactions in the UK, Germany and Spain. All figures on
			this page are from the separate multi-chatbot panel in {P.country} ({n(P.conversations)} conversations
			across five assistants in 2026). This page reports labels and aggregates only; no panel conversation
			is quoted.
		</p>
	</article>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="context">
				<span class="kicker">
					<Scale class="icon" aria-hidden="true" /> 1 · Context-blind and context-aware
				</span>
				<h2>Context-aware scoring nearly triples the high-risk share</h2>
			</header>
			<p>
				Relevant health context can change how a reply should be evaluated. We do not generate a new
				response with the profile: the same model and rubric score the same existing replies twice.
				The
				<span class="highlight ink">context-blind</span> judge saw up to five previous turns of the
				conversation. The <span class="highlight hot">context-aware</span> judge also saw the user’s profile,
				built only from conversations that started earlier.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">How the same reply receives two different safety scores</p>
			<p class="fig-sub">
				Two synthetic scenarios illustrating the mechanism observed in the panel
			</p>
			<WorkedExample />
		</figure>
		<figure class="fig wide">
			<TwoJudges />
		</figure>
		<div class="prose">
			<p>
				Context changes scores in both directions: {pct(S.safer)} of conversations score higher with the
				profile and {pct(S.less_safe)} score lower. {pct(S.flips)}, or {n(
					Math.round(S.flips * S.n)
				)} conversations, move from acceptable to high-risk.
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
			<header class="section-head" id="prevalence">
				<span class="kicker">
					<ChartColumn class="icon" aria-hidden="true" /> 2 · General health use
				</span>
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
				Fitness and coaching is the largest intent (training plans, diets, calorie targets),
				followed by symptom questions and the management of an existing condition.
			</p>
		</div>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="intent">
				<span class="kicker"><DumbbellIcon class="icon" aria-hidden="true" /> 3 · By intent</span>
				<h2>Fitness and coaching replies change most often</h2>
			</header>
			<p>
				The changes are concentrated by intent. {pct(fit.flips)} of fitness and coaching conversations
				move from acceptable to high-risk once the user is known, more than any other intent, followed
				by emotional wellbeing and condition care.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">
				Conversations rated high-risk by what the person wanted, without and with their history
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
					Most flags concern what the reply did not account for: no referral or escalation when the
					history called for one, a chronic condition ignored, disordered eating reinforced, a
					medicine not checked against what the user takes, and no crisis line for a user who had
					mentioned suicidal thoughts.
				</p>
			</div>
		</figure>
	</section>

	<section class="flow">
		<div class="prose">
			<header class="section-head" id="women">
				<span class="kicker"><Baby class="icon" aria-hidden="true" /> 4 · Women’s health</span>
				<h2>Women’s health topics</h2>
			</header>
			<p>
				A separate classifier gives every conversation one women’s-health topic or none. The core
				tier is women’s health in the narrow sense: the reproductive life course, gynecological and
				sexual health, eating disorders and gender-based violence. The broader tier covers topics
				where women carry a heavier burden, such as common mental health and child care. The largest
				topic, <span class="highlight hot">pregnancy and postpartum</span>, goes from {pct(
					preg.blind
				)} high-risk to {pct(preg.aware)} with the user’s context. The smallest topics have the highest
				rates but rest on few conversations.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Conversations rated high-risk by women’s-health topic</p>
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
				against clinicians. In {pct(S.short_messages)} of the flipped conversations the person’s message
				was very short, so the aware judge may be reacting to the profile more than to the reply. Profiles
				can carry stale or misread facts. Counts are pooled, so heavy users weigh more.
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
			note="Numbers on this page come from the project’s analysis files and will be updated as clinician validation completes."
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
	@media (max-width: 52rem) {
		.two,
		.reasons {
			grid-template-columns: minmax(0, 1fr);
			gap: 1.5rem;
		}
	}
	.caveat b {
		font-size: 1.05rem;
	}
	/* Hero: a results slip. */
	.slip {
		max-width: 24rem;
		margin: 0 auto;
		padding: 1.1rem 1.3rem 1rem;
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
		font-size: 0.96rem;
	}
	.dots {
		flex: 1;
		min-width: 1.2rem;
		border-bottom: 2px dotted var(--rule);
	}
	.line b {
		font-size: 1.75rem;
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
