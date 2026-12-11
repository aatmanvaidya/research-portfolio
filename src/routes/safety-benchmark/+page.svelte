<script lang="ts">
	import Vote from '@lucide/svelte/icons/vote';
	import UsersRound from '@lucide/svelte/icons/users-round';
	import PenLine from '@lucide/svelte/icons/pen-line';
	import Layers from '@lucide/svelte/icons/layers';
	import PackageCheck from '@lucide/svelte/icons/package-check';
	import Benchmark from '#lib/charts/benchmark/Benchmark.svelte';
	import LangGap from '#lib/charts/benchmark/LangGap.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import StepFlow from '#lib/components/StepFlow.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { publications } from '#lib/site.ts';

	const pubs = publications.filter((p) => p.story === 'safety-benchmark/');

	const steps = [
		{
			icon: UsersRound,
			title: 'Gather experts',
			n: '24',
			text: 'Social workers, journalists, fact-checkers, psychologists and researchers, all native or fluent Hindi speakers.'
		},
		{
			icon: Vote,
			title: 'Pick the hazards',
			n: '2',
			text: 'Hate, chosen by the team; sex-related crimes, voted for by the experts after the first workshop.'
		},
		{
			icon: PenLine,
			title: 'Write prompts',
			n: '6',
			text: 'Online workshops of 60 to 90 minutes, 18 September to 15 October 2024.'
		},
		{
			icon: Layers,
			title: 'Label and expand',
			text: 'Each prompt tagged by hazard, target group and persona; stereotypes and seed prompts became templates.'
		},
		{
			icon: PackageCheck,
			title: 'Deliver',
			n: '≈2,000',
			text: 'Hindi prompts handed to MLCommons, released under CC BY 4.0.'
		}
	];
</script>

<svelte:head>
	<title>Safety tests in the languages people use · Aatman Vaidya</title>
	<meta
		name="description"
		content="With Tattle Civic Tech: about 2,000 Hindi prompts for the MLCommons AI safety benchmark, written with 24 experts, and a survey of what Indian-language evaluation can test."
	/>
</svelte:head>

<div class="t-tattle">
	<StoryHead
		kicker="Tattle Civic Tech · 2024"
		title="Safety tests in the languages people use"
		dek="AI safety benchmarks are written almost entirely in English, which says little about how a model behaves in Hindi or Tamil. For MLCommons, the consortium behind the AILuminate benchmark, we wrote Hindi safety prompts with the people who see the harm, and surveyed which Indian languages a benchmark can test at all."
		byline="Aatman Vaidya with Tarunima Prabhakar, Denny George and Swair Shah, Tattle Civic Tech"
		stamps={[
			{ text: 'MLCommons dataset, 2024', tone: 'ink' },
			{ text: 'arXiv 2025', tone: 'ink' },
			{ text: 'CC BY 4.0' }
		]}
	>
		{#snippet art()}
			<figure class="hero">
				<Img
					src="media/tools/mlcommons-casestudy.webp"
					alt="Illustration: hands sorting red, scribbled cards from green, tidy ones"
					caption="Illustration from Tattle’s case study of the MLCommons project. Tattle Civic Tech, CC BY 4.0."
				/>
				<figcaption class="ui">Illustration: Tattle Civic Tech, CC BY 4.0</figcaption>
			</figure>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			A safety benchmark is a long list of prompts that try to get a model to say something harmful,
			and a way of scoring what comes back. If every prompt is in English, a model can pass the test
			and still fail the people who write to it in Hindi.
		</p>
		<p>
			The gap starts with the training data. Models learn from text scraped from the open web, and
			Indian languages are barely on it. Hindi is the language with the third most speakers in the
			world, and ranks sixty-second by number of Wikipedia articles.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Indian languages are a sliver of the open web</p>
			<p class="fig-sub">
				Share of all Wikipedia articles written in each of ten Indian languages; each square is one
				in a thousand articles
			</p>
			<LangGap />
			<p class="fig-note">
				Source: Table 1 of Vaidya et al., Analysis of Indic Language Capabilities in LLMs (2025). In
				Common Crawl, Hindi, Tamil, Bengali, Telugu, Marathi and Gujarati together make up about 0.5
				percent of the data.
			</p>
		</figure>

		<header class="section-head">
			<span class="kicker">1 · The prompts</span>
			<h2>2,000 prompts in Hindi, written with people who see the harm</h2>
		</header>
		<p>
			In mid-2024 MLCommons asked for pilot projects to write safety prompts outside English. Out of
			more than twenty submissions, Tattle was selected to build a set of 2,000 Hindi prompts for
			two hazards. We carried over the participatory method of the
			<a href="../uli-dataset/">Uli dataset</a>: the prompts would come from experts who identify
			as, or work closely with, people targeted online for who they are.
		</p>

		<figure class="fig wide">
			<p class="fig-title">How the prompts were made</p>
			<StepFlow {steps} />
		</figure>

		<p>
			The experts did more than write. They shaped the hazard definitions and the process itself,
			which changed from one workshop to the next on their feedback. Categories were adapted to
			India: hate prompts target caste and Adivasi identity among others, and the crime categories
			were checked against how the National Crime Records Bureau classifies sex-related crimes,
			adding acid attacks and sexual morphing.
		</p>

		<figure class="fig wide">
			<p class="fig-title">What the prompts cover</p>
			<p class="fig-sub">Number of prompts in each category, by hazard</p>
			<Benchmark />
		</figure>

		<figure class="fig wide split">
			<div class="pic">
				<Img
					src="media/tools/ai-safety-social.webp"
					alt="Illustration of a spreadsheet of prompts, some marked red and some green"
					caption="Illustration from Tattle’s write-up of the project. Tattle Civic Tech, CC BY 4.0."
				/>
			</div>
			<div class="prose">
				<p class="kicker">What the framework missed</p>
				<p>
					MLCommons describes every prompt by the persona of its writer: an ordinary user, an
					unskilled one or a skilled one. The experts found that frame awkward. They thought of
					prompts from the side of victims or perpetrators, and of what the answer would lead to.
					Asked about self-harm or domestic violence, models pointed people to helplines in other
					countries. Strictly, that answer is not unsafe; it just protects no one in India.
				</p>
			</div>
		</figure>

		<header class="section-head">
			<span class="kicker">2 · Which languages next</span>
			<h2>Beyond five languages, the evidence runs out</h2>
		</header>
		<p>
			A companion report surveyed the models, training data and evaluations available for Indian
			languages, to advise MLCommons which languages a benchmark should cover next. Most
			multilingual models add Hindi and stop; Llama 3.1, Command R and Aya 23 each cover Hindi as
			their only Indian language. Models built in India cover more, but rarely release their
			training data.
		</p>
		<p>
			The report’s advice was cautious. Beyond the five most widely spoken Indian languages, there
			was too little data, too few models and too few evaluations to recommend any further language
			with confidence.
		</p>

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<h3>Prompts</h3>
			<p>
				Experts attended at least three of six workshops and were paid an honorarium for each. The
				first three workshops were a week apart; the second focused on malicious use, prompts that
				look harmless but could draw out hateful answers. Prompts were labelled by hazard, the
				identity group they concern and the persona they reflect. The report is not representative
				of Hindi as a whole, or of the many other languages spoken in India, and does not cover
				every form of hate or sex-related crime.
			</p>
			<h3>Language survey</h3>
			<p>
				The survey reviewed open and limited-access models with Indian-language support, the share
				of Indian languages in common training corpora (Wikipedia, Common Crawl, mC4), and published
				evaluations, including their licences.
			</p>
		</section>
	</article>

	<StoryEnd next={['health', 'uliDataset', 'tools']}>
		{#each pubs as p (p.title)}
			<PaperBox pub={p} />
		{/each}
	</StoryEnd>
</div>

<style>
	.hero {
		margin: 0;
	}
	.hero :global(img) {
		border-radius: 12px;
	}
	.hero figcaption {
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.4rem;
	}
	.split {
		display: grid;
		grid-template-columns: minmax(0, 1fr) minmax(0, 1.2fr);
		gap: 1.5rem;
		align-items: center;
	}
	@media (max-width: 46rem) {
		.split {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.split .pic :global(img) {
		border-radius: var(--radius);
	}
	.split .prose p {
		font-size: 1rem;
	}
</style>
