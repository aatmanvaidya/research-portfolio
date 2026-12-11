<script lang="ts">
	import Annotators from '#lib/charts/uli/Annotators.svelte';
	import AnnotationCard from '#lib/charts/uli/AnnotationCard.svelte';
	import UliSieve from '#lib/charts/uli/UliSieve.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'uli-dataset/')!;
	const credit = 'Tattle Civic Tech, CC BY 4.0';
</script>

<svelte:head>
	<title>Abuse, labelled by the people it targets · The Uli dataset · Aatman Vaidya</title>
	<meta
		name="description"
		content="The Uli dataset: 23,266 posts in English, Hindi and Tamil labelled for gendered abuse by activists and researchers who face it. Outstanding Paper at WOAH, NAACL 2024."
	/>
</svelte:head>

<div class="t-tattle">
	<StoryHead
		kicker="Online harm · Tattle Civic Tech"
		title="Abuse, labelled by the people it targets"
		dek="Models that detect online abuse learn from labels, and the labels usually come from crowd workers far from the harm. For the Uli dataset we asked activists and researchers who face gendered abuse in India to label it themselves, in English, Hindi and Tamil."
		byline="Arnav Arora, Maha Jinadoss, Cheshta Arora, Denny George, … Aatman Vaidya, Tarunima Prabhakar · WOAH at NAACL 2024"
		stamps={[
			{ text: 'Outstanding Paper · WOAH 2024', tone: 'award' },
			{ text: '23,266 posts', tone: 'ink' },
			{ text: 'CC BY 4.0', tone: 'ink' }
		]}
	>
		{#snippet art()}
			<figure class="hero">
				<Img
					src="media/tools/uli-silencing.webp"
					alt="Illustration: a woman covers her mouth while a phone screen fills with faces"
					caption="Illustration from Tattle’s work on the silencing effect of online abuse. {credit}."
				/>
				<figcaption class="ui">Illustration: {credit}</figcaption>
			</figure>
		{/snippet}
	</StoryHead>

	<article class="flow prose">
		<p class="lede">
			People of marginalised genders in India meet abuse online every day, much of it in Hindi,
			Tamil or a mix of languages that platform moderation handles poorly. When Tattle set out to
			build
			<a href="../tools/#uli">Uli</a>, a browser plugin that hides abuse, its model needed examples
			of gendered abuse in Indian languages. There were almost none.
		</p>
		<p>
			So instead of hiring crowd workers, we asked the people who receive it. The method, which we
			called experience-led annotation, treats the people a harm lands on as the experts on what
			that harm is.
		</p>

		<figure class="fig wide">
			<p class="fig-title">From scraped tweets to labelled posts</p>
			<UliSieve />
		</figure>

		<header class="section-head">
			<span class="kicker">1 · The annotators</span>
			<h2>Nineteen activists and researchers, three languages</h2>
		</header>
		<p>
			Nineteen people signed on: seven for English, six for Hindi, six for Tamil. All were active in
			gender and sexual rights work in India, and some identified as Dalit, trans or Muslim. They
			were paid by the post, but could stop whenever they wished. Every annotator except one, who
			asked to stay anonymous, is a co-author of the paper.
		</p>

		<figure class="fig wide">
			<p class="fig-title">Who labelled what</p>
			<p class="fig-sub">
				Annotators per language, how many of them read each post, and how often they agreed
			</p>
			<Annotators />
		</figure>

		<p>
			The plan was 8,000 posts per language, with a fifth of them read by three annotators. People
			dropped out, posts were reassigned, and some posts ended up with four, five or six readers.
			Agreement was modest everywhere, and lowest in English on two of the three questions, as you
			would expect of a task this subjective. That is why the dataset keeps every annotator’s labels
			instead of a majority vote.
		</p>

		<header class="section-head">
			<span class="kicker">2 · The questions</span>
			<h2>Whether it is abuse depends on who it is aimed at</h2>
		</header>
		<p>
			While working through the guidelines, we learnt that without context each annotator assumed
			one: who a post was addressed to, and why. That assumption decided their answer. So the
			question was split in two: is this gendered abuse on its own, and is it gendered abuse if
			aimed at a woman or queer person? A third question asked whether a post was explicit or
			aggressive.
		</p>

		<figure class="fig">
			<p class="fig-title">One post, three questions</p>
			<AnnotationCard />
		</figure>

		<p>
			The split mattered. On 6,058 posts, at least one annotator answered the first two questions
			differently: 1,342 in English, 3,094 in Hindi and 1,622 in Tamil. In Hindi that is two posts
			in five. A single “is this abuse?” label would have hidden all of them.
		</p>

		<header class="section-head">
			<span class="kicker">3 · What it is used for</span>
			<h2>A model, a plugin and an award</h2>
		</header>
		<p>
			We fine-tuned two existing abuse-detection models on the labels. The better one reached macro
			F1 between 0.70 and 0.90, depending on the language and the question. The dataset was built
			for Uli’s machine-learning feature, and the data is public, with annotator-level labels, for
			anyone building similar tools. The paper won the Outstanding Paper award at the Workshop on
			Online Abuse and Harms at NAACL 2024.
		</p>

		<figure class="fig wide pair">
			<Img
				src="media/tools/woah-award.webp"
				alt="The Uli dataset presentation on a large screen in a conference hall, with remote presenters in video tiles"
				caption="Presenting the Uli dataset at WOAH, NAACL 2024. Photo, {credit}."
			/>
			<Img
				src="media/tools/uli-workshop.webp"
				alt="A room of people at long desks with laptops during a Uli workshop"
				caption="A Uli workshop. Photo, {credit}."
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
		border-radius: 12px;
	}
	.hero figcaption {
		font-size: 0.78rem;
		color: var(--ink-3);
		margin-top: 0.4rem;
	}
	.pair {
		display: grid;
		grid-template-columns: minmax(0, 0.75fr) minmax(0, 1fr);
		gap: 1rem;
		align-items: center;
	}
	.pair :global(img) {
		border-radius: var(--radius);
	}
</style>
