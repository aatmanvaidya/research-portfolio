<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import '@fontsource-variable/figtree/wght.css';
	import Vote from '@lucide/svelte/icons/vote';
	import UsersRound from '@lucide/svelte/icons/users-round';
	import PenLine from '@lucide/svelte/icons/pen-line';
	import Layers from '@lucide/svelte/icons/layers';
	import PackageCheck from '@lucide/svelte/icons/package-check';
	import Benchmark from '#lib/charts/benchmark/Benchmark.svelte';
	import IndicTable from '#lib/charts/benchmark/IndicTable.svelte';
	import LangGap from '#lib/charts/benchmark/LangGap.svelte';
	import Img from '#lib/components/Img.svelte';
	import InkScenes from '#lib/components/InkScenes.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import StepFlow from '#lib/components/StepFlow.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { link } from '#lib/paths.ts';
	import { publications } from '#lib/site.ts';

	const pubs = publications.filter((p) => p.story?.startsWith('safety-benchmark/'));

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
	<title>AI Safety Benchmark Datasets in Hindi · Aatman Vaidya</title>
	<meta
		name="description"
		content="With Tattle Civic Tech: about 2,000 Hindi prompts for the MLCommons AI safety benchmark, written with 24 experts, and a survey of what Indian-language evaluation can test."
	/>
</svelte:head>

<div class="page t-bench">
	<StoryHead
		kicker="Tattle Civic Tech · 2024"
		title="AI Safety Benchmark Datasets in Hindi"
		dek="A dataset of 2,000 Hindi-language prompts spanning two hazards, hate and sex-related crimes, developed for MLCommons through a participatory approach with Hindi-speaking experts; and an analysis of the Indic language capabilities of LLMs, to suggest which languages future benchmarks should include."
		byline="Aatman Vaidya with Tarunima Prabhakar, Denny George and Swair Shah, Tattle Civic Tech"
		stamps={[
			{ text: 'MLCommons dataset, 2024', tone: 'ink' },
			{ text: 'arXiv 2025', tone: 'ink' },
			{ text: 'CC BY 4.0' }
		]}
		links={[
			{
				label: 'MLCommons report',
				href: 'https://tattle.co.in/products/ml-commons-safety-benchmark/',
				kind: 'paper'
			},
			{
				label: 'Indic LLMs paper (arXiv)',
				href: 'https://arxiv.org/abs/2501.13912',
				kind: 'arxiv'
			}
		]}
	>
		{#snippet art()}
			<figure class="hero">
				<div class="ink-card">
					<Img
						src="media/tools/mlcommons-casestudy.webp"
						width={1400}
						height={888}
						alt="Illustration: hands sorting red, scribbled cards from green, tidy ones"
						caption="Illustration from Tattle’s case study of the MLCommons project. Tattle Civic Tech, CC BY 4.0."
					/>
				</div>
				<figcaption class="ui">Illustration: Tattle Civic Tech, CC BY 4.0</figcaption>
			</figure>
		{/snippet}
	</StoryHead>
	<StoryNav
		items={[
			{ href: '#prompts', label: 'Hindi benchmark' },
			{ href: '#indic', label: 'Indic language analysis' },
			{ href: '#method', label: 'Methodology' }
		]}
	/>

	<div class="flow">
		<div class="wide">
			<ResearchSummary
				findings={[
					'Hindi-speaking practitioners helped write 2,000 prompts and redefine hazards to reflect local experiences.',
					'Translation alone misses harms specific to the Indian context, including dimensions of caste and culturally relevant safety resources.',
					'A companion study compares LLM capabilities and web representation across Indian languages.'
				]}

			/>
		</div>
	</div>
	<article class="flow prose">
		<p class="lede">
			Model developers claim that large language models are multilingual, yet evaluations point to
			the limits of their performance in low-resource languages. LLMs are trained on a large corpus
			of data crawled from the internet, where there is very sparse data for most spoken languages.
			This gap bears on the <span class="highlight">performance and safety</span> of models in Indian
			languages.
		</p>
		<p>
			The number of real-world speakers of a language does not directly correlate with its
			popularity on the internet.
			<!-- prettier-ignore -->
			<span class="highlight hot">Hindi, the third most spoken language in the world, ranks 62nd</span>
			in terms of number of Wikipedia articles.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Indian languages are a sliver of the open web</p>
			<p class="fig-sub">
				Share of Common Crawl web pages written in ten Indian languages; each square is one in a
				thousand pages
			</p>
			<LangGap />
			<p class="fig-note">
				Source: Table 2 of Vaidya et al., Analysis of Indic Language Capabilities in LLMs (2025).
				Across all 25 Indian languages on Wikipedia (Table 1), Indian-language articles together
				account for 2.05% of Wikipedia.
			</p>
		</figure>

		<header class="section-head" id="prompts">
			<span class="kicker">1 · The Hindi benchmark</span>
			<h2>An expert-led participatory approach</h2>
		</header>
		<p>
			From June to July 2024, MLCommons ran a global expression of interest for prompt generation
			pilots. Out of more than 20 submissions, Tattle Civic Tech was selected to develop a dataset
			of 2,000 Hindi-language prompts spanning two hazards. We extended the participatory approach
			of the <a href={link('uli-dataset/')}>Uli dataset</a>: the prompts were sourced from
			Hindi-speaking experts in India who either identify as or have substantial experience working
			with survivors of identity-based targeting online.
		</p>

		<div class="wide">
			<InkScenes scene="workshop-table" />
		</div>

		<figure class="fig wide">
			<p class="fig-title">How the prompts were made</p>
			<StepFlow {steps} />
		</figure>

		<p>
			The experts not only wrote the prompts but also weighed in on the definition of hazards and on
			the process through which the prompts were collected, which was continually adapted through
			their feedback. Categories were adapted to India: hate prompts target caste and Adivasi
			identity among others, and the sex-related crime categories were checked against the
			classification of the National Crime Records Bureau, adding acid attacks and sexual morphing.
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
					width={1400}
					height={857}
					alt="Illustration of a spreadsheet of prompts, some marked red and some green"
					caption="Illustration from Tattle’s write-up of the project. Tattle Civic Tech, CC BY 4.0."
				/>
			</div>
			<div class="prose">
				<p class="kicker">Limitations of the dataset framework</p>
				<p>
					The persona of the prompt presented challenges, since the experts found it more natural to
					think of prompts from the perspective of victims or perpetrators. They also thought in
					terms of what the prompt would result in: the resources an LLM shared in response to a
					prompt on self-harm or domestic violence were from other countries. So while strictly
					speaking the output is not unsafe,
					<span class="highlight hot">the safety layer fails to protect users in India</span>.
				</p>
			</div>
		</figure>

		<header class="section-head" id="indic">
			<span class="kicker">2 · Analysis of Indic Language Capabilities in LLMs</span>
			<h2>Which languages to include in future benchmarks</h2>
		</header>
		<p>
			A companion report analyzes the capabilities of text-based LLMs to understand and generate
			Indic languages: existing models, the share of Indian languages in their training data, and
			published evaluations. Llama 3.1, Command R and Aya 23 each cover Hindi as their only Indian
			language. Models built in India cover more, but rarely release their training data.
		</p>
		<p>
			Models show strong generation and understanding in the five most widely spoken languages in
			India — <span class="highlight">Hindi, Bengali, Marathi, Telugu and Tamil</span> — which emerge
			as natural candidates for inclusion in safety benchmarks. Beyond those five, capability no longer
			tracks speaker population: Oriya, despite having more speakers than Malayalam and Assamese, performs
			worse.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Speaker population vs. web presence and LLM capability</p>
			<p class="fig-sub">
				The twelve Indian languages covered across evaluation studies, ordered by speakers in India
			</p>
			<IndicTable />
		</figure>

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
		border-radius: 6px;
	}
	.hero figcaption {
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.55rem;
	}
	.section-head {
		scroll-margin-top: 1.5rem;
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
