<script lang="ts">
	import StoryNav from '#lib/components/StoryNav.svelte';
	import ResearchSummary from '#lib/components/ResearchSummary.svelte';
	import '@fontsource-variable/work-sans/wght.css';
	import Annotators from '#lib/charts/uli/Annotators.svelte';
	import AnnotationCard from '#lib/charts/uli/AnnotationCard.svelte';
	import UliSieve from '#lib/charts/uli/UliSieve.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { link } from '#lib/paths.ts';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'uli-dataset/')!;
	const credit = 'Tattle Civic Tech, CC BY 4.0';
</script>

<svelte:head>
	<title>The Uli Dataset: An Exercise in Experience Led Annotation of oGBV · Aatman Vaidya</title>
	<meta
		name="description"
		content="The Uli dataset: 23,266 posts in English, Hindi and Tamil labelled for gendered abuse by activists and researchers who face it. Outstanding Paper at WOAH, NAACL 2024."
	/>
</svelte:head>

<div class="page t-uli">
	<StoryHead
		kicker="Online harm · Tattle Civic Tech"
		title="The Uli Dataset: An Exercise in Experience Led Annotation of oGBV"
		dek="A dataset on gendered abuse in three languages, Hindi, Tamil and Indian English, annotated by experts who identify as women or members of the LGBTQIA+ community in South Asia: a participatory approach to creating the datasets that drive AI systems."
		byline="Arnav Arora, Maha Jinadoss, Cheshta Arora, Denny George, … Aatman Vaidya, Tarunima Prabhakar"
		stamps={[
			{ text: 'Outstanding Paper · WOAH, NAACL 2024', tone: 'award' },
			{ text: '23,266 posts', tone: 'ink' },
			{ text: 'CC BY 4.0', tone: 'ink' }
		]}
		links={[
			{ label: 'Read the paper', href: pub.href!, kind: 'paper' },
			{ label: 'GitHub & dataset', href: 'https://github.com/tattle-made/Uli', kind: 'github' }
		]}
	>
		{#snippet art()}
			<figure class="hero">
				<div class="ink-card">
					<Img
						src="media/tools/uli-silencing.webp"
						width={1229}
						height={699}
						alt="Illustration: a woman covers her mouth while a phone screen fills with faces"
						caption="Illustration from Tattle’s work on the silencing effect of online abuse. {credit}."
					/>
				</div>
				<figcaption class="ui">Illustration: {credit}</figcaption>
			</figure>
		{/snippet}
	</StoryHead>
	<StoryNav
		items={[
			{ href: '#questions', label: 'Annotation design' },
			{ href: '#annotators', label: 'Annotators' },
			{ href: '#models', label: 'Models and tools' },
			{ href: '#method', label: 'Methodology' }
		]}
	/>

	<div class="flow">
		<div class="wide">
			<figure class="fig">
				<p class="fig-title">The same post, two different labels</p>
				<AnnotationCard />
			</figure>
		</div>
	</div>
	<div class="flow">
		<div class="wide">
			<ResearchSummary
				findings={[
					'In 6,058 of 23,266 posts, at least one expert’s label changed depending on the target of the abuse.',
					'The annotation process was redesigned to account for this context rather than averaging disagreement away.',
					'The dataset trained models used in Uli’s post-redaction feature.'
				]}

			/>
		</div>
	</div>
	<article class="flow prose">
		<p class="lede">
			Online gender-based violence has grown with the adoption of the internet and social media, and
			its effects are worse in the Global majority, where many users use social media in languages
			other than English. Tackling gendered abuse at scale needs automated detection, which depends
			<!-- prettier-ignore -->
			on    <span class="highlight">language- and context-specific datasets</span>. These are sparse
			beyond English and a few other languages.
		</p>
		<p>
			The dataset was created as part of a larger project to build
			<a href={link('tools/#uli')}>Uli</a>, a browser-based tool to help mitigate the effects of
			online gender-based violence on those at the receiving end of it. Both the definition of
			gendered abuse and the annotations came from activists and researchers who identify as a
			marginalized gender and have encountered or responded to online or offline abuse.
		</p>

		<figure class="fig wide">
			<p class="fig-title">From scraped tweets to labelled posts</p>
			<UliSieve />
		</figure>

		<header class="section-head" id="questions">
			<span class="kicker">1 · The questions</span>
			<h2>Whether a post is abuse depends on who it is directed at</h2>
		</header>
		<p>
			During onboarding, annotators were paired to label a hundred posts and discuss their
			disagreements. We learnt that absent any context to a post, such as the relationship between
			the person posting and the receiver, each annotator assumed context, and this shaped whether
			they perceived the post as gendered abuse. To reduce the ambiguity in the imagined context, we
			broke the first label into two parts: is the post gendered abuse
			<span class="highlight cool">when not directed</span> at a person of marginalized gender, and
			<span class="highlight hot">when directed</span> at one? A third question asked whether the post
			is explicit or aggressive.
		</p>

		<p>
			<!-- prettier-ignore -->
			In    <span class="highlight hot">6,058 posts</span>, at least one annotator annotated the first two
			labels differently: 1,342 in English, 3,094 in Hindi and 1,622 in Tamil. From the perspective
			of the expert annotators, any form of hate speech directed at a person of marginalized gender
			is gendered abuse, even if the terms used are not gendered.
		</p>

		<header class="section-head" id="annotators">
			<span class="kicker">2 · The annotators</span>
			<h2>Experts who have encountered or responded to online abuse</h2>
		</header>
		<p>
			At the beginning of the exercise, seven experts signed on as annotators for English, six for
			Hindi and six for Tamil. Each was actively involved in gender and sexual rights-based activism
			in India. They all situated themselves on the LGBTQIA+ spectrum, and at least a third
			identified with vulnerable religious and caste backgrounds in India, Muslim and Dalit. The
			experts were compensated per post, and their engagement could be ended whenever they wished.
			<!-- prettier-ignore -->
			<span class="highlight">All the annotators, except one who requested anonymity, are listed as co-authors</span>
			on the paper.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Who labelled what</p>
			<p class="fig-sub">
				Annotators per language, how many of them read each post, and how often they agreed
			</p>
			<Annotators />
			<p class="fig-note">
				Drawn figures are representative illustrations, not portraits of the annotators.
			</p>
		</figure>

		<p>
			The goal was 8,000 annotated posts in each language, with 20% of the posts annotated by three
			experts. To accommodate drop-outs, some posts were allocated to more than three annotators, so
			some posts have four, five or six annotations, and the final dataset has fewer than 8,000
			posts per language. The dataset keeps every annotator’s labels rather than a majority vote.
		</p>

		<header class="section-head" id="models">
			<span class="kicker">3 · What it is used for</span>
			<h2>Models trained on the dataset</h2>
		</header>
		<p>
			We fine-tuned two existing abuse-detection models on the labels, IndicBERT and XLM-T. XLM-T
			reached macro F1 between 0.70 and 0.90, depending on the language and the question.
			Machine-learning driven redaction of posts, for which this dataset was created, is one feature
			of Uli. The data is public, with annotator-level labels. The paper received the
			<span class="highlight warm">Outstanding Paper award</span> at the Workshop on Online Abuse and
			Harms at NAACL 2024.
		</p>

		<figure class="fig wide solo">
			<Img
				src="media/tools/woah-award.webp"
				width={1050}
				height={1400}
				alt="The Uli dataset presentation on a large screen in a conference hall, with remote presenters in video tiles"
				caption="Presenting the Uli dataset at WOAH, NAACL 2024. Photo, {credit}."
			/>
		</figure>

		<section class="methodology" aria-labelledby="method">
			<h2 id="method">Methodology</h2>
			<h3>Posts</h3>
			<p>
				About 1.3 million public tweets from 2018 to 2021 were collected three ways: by slurs
				crowdsourced from activists, from accounts known for abuse, and from replies to prominent
				women. Posts were sampled for annotation so that abuse would not be drowned out by ordinary
				replies.
			</p>
			<h3>Annotation</h3>
			<p>
				Annotators used a web interface that also worked on phones, in the language they were
				labelling. Every question was optional; skipping all three needed a short note. Annotators
				were onboarded on shared guidelines, and labels from those who left before onboarding was
				complete were dropped.
			</p>
			<h3>Release</h3>
			<p>
				The data is released as CSV files under CC BY 4.0, with anonymised annotator ids, so others
				can model disagreement instead of averaging it away.
			</p>
		</section>
	</article>

	<StoryEnd next={['tools', 'benchmark', 'europe']}>
		<PaperBox {pub} note="Data released as CSV files under CC BY 4.0." />
	</StoryEnd>
</div>

<style>
	.hero {
		margin: 0;
		max-width: 30rem;
		justify-self: center;
	}
	.hero :global(img) {
		border-radius: 6px;
	}
	.hero figcaption {
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.55rem;
	}
	.solo {
		width: 100%;
		max-width: 46rem;
		justify-self: center;
	}
	.solo :global(img) {
		border-radius: var(--radius);
	}
</style>
