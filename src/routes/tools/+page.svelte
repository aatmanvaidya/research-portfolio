<script lang="ts">
	import Operators from '#lib/charts/tools/Operators.svelte';
	import UliSieve from '#lib/charts/tools/UliSieve.svelte';
	import Img from '#lib/components/Img.svelte';
	import PaperBox from '#lib/components/PaperBox.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import Stitch from '#lib/components/Stitch.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { media } from '#lib/paths.ts';
	import { publications } from '#lib/site.ts';

	const pub = publications.find((p) => p.story === 'tools/#dataset')!;
	const credit = 'Tattle Civic Tech, CC BY 4.0';
</script>

<svelte:head>
	<title>Things we built at Tattle · Aatman Vaidya</title>
	<meta
		name="description"
		content="Uli, a browser plugin that blurs slurs in Indian languages; the Uli dataset of gendered abuse; Feluda, an engine for searching images and video; and the deepfake tipline it serves."
	/>
</svelte:head>

<div class="t-tools">
	<StoryHead
		kicker="Tools against online abuse"
		title="Things we built at Tattle"
		dek="Before I measured online harm, I spent two years building against it. Tattle is a small civic-tech group in India that makes open-source tools for people on the receiving end: a plugin that blurs slurs, an engine that finds where a forwarded image came from, the plumbing behind a deepfake tipline."
		byline="Research engineer at Tattle Civic Tech, Aug 2023 to Sep 2025 · with Tarunima Prabhakar, Denny George and the Tattle team"
		stamps={[
			{ text: 'Outstanding Paper · WOAH 2024' },
			{ text: '2 Digital Public Goods', tone: 'ink' }
		]}
	>
		{#snippet art()}
			<div class="quilt" aria-hidden="true">
				<span class="patch p1" style="background-image:url({media('media/tools/uli-quilt.webp')})"
				></span>
				<span
					class="patch p2"
					style="background-image:url({media('media/tools/feluda-similarity.webp')})"
				></span>
				<span
					class="patch p3"
					style="background-image:url({media('media/tools/dau-illustration.webp')})"
				></span>
				<span class="label l1 ui">Uli</span>
				<span class="label l2 ui">Feluda</span>
				<span class="label l3 ui">Tipline</span>
			</div>
		{/snippet}
	</StoryHead>

	<nav class="toc flow" aria-label="On this page">
		<ol class="ui">
			<li><a href="#uli"><b>Uli</b> a plugin that blurs slurs</a></li>
			<li>
				<a href="#dataset"><b>The Uli dataset</b> abuse, labelled by the people it targets</a>
			</li>
			<li><a href="#feluda"><b>Feluda</b> search for images and video</a></li>
			<li><a href="#tipline"><b>The tipline</b> deepfakes during an election</a></li>
		</ol>
	</nav>

	<section class="flow" id="uli">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">1 · Uli</span>
				<h2>A plugin that blurs the slurs</h2>
			</header>
			<p>
				People of marginalised genders in India meet abuse online every day, much of it in Hindi,
				Tamil or a mix of languages that platform moderation handles poorly. Uli is a browser
				extension that works on the user’s side of the screen. It blurs slurs from a list
				crowdsourced from gender-rights activists and researchers, lets people archive abuse aimed
				at them, and flags abusive posts with a machine-learning model.
			</p>
			<p>
				Blurring sounds small. The point, as the team put it, is that slurs are so common people
				stop registering them; hiding them interrupts the scroll and makes the abuse visible again.
				Newer versions explain a word on hover: how severe it is, and why it is a problem.
			</p>
		</div>
		<figure class="fig wide shots">
			<div class="shot s1">
				<Img
					src="media/tools/uli-metadata.webp"
					alt="Uli's hover card on a highlighted word, showing its severity, whether it is casual or appropriated, why it is a problem and its categories"
					caption="Hover for metadata: Uli explains a flagged word in place. Screenshot, {credit}."
				/>
			</div>
			<div class="shot s2">
				<Img
					src="media/tools/uli-settings.webp"
					alt="Uli settings: language, slur replacement or metadata, a personal block list and a button to download new crowdsourced slurs"
					caption="Uli’s settings: replace slurs, show metadata, keep a personal block list. Screenshot, {credit}."
				/>
			</div>
			<div class="shot s3">
				<Img
					src="media/tools/uli-quilting.webp"
					alt="Embroidered illustration of two women stitching a quilt together"
					caption="From Uli’s illustrations, which borrow the image of a quilt pieced together by many hands. {credit}."
				/>
			</div>
		</figure>
		<div class="prose">
			<p class="aside-line ui">
				<Stamp size="sm" tone="ink" tilt={-2}>Digital Public Good · 2024</Stamp>
				<span>
					Open source; the slur list is open data. I worked on the plugin and on the dataset behind
					its model.
				</span>
			</p>
		</div>
	</section>

	<section class="flow" id="dataset">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">2 · The Uli dataset</span>
				<h2>Whether it is abuse depends on who it is aimed at</h2>
			</header>
			<p>
				To train that model we needed examples of gendered abuse in Indian languages, and there were
				almost none. So instead of hiring crowd workers, we asked the people who receive it.
				Activists and researchers, all women or queer people in South Asia, labelled tweets in
				English, Hindi and Tamil.
			</p>
		</div>
		<figure class="fig wide">
			<UliSieve />
		</figure>
		<div class="prose">
			<p>
				Early rounds kept breaking down over the same thing. Without context, each annotator
				imagined who a post was addressed to, and that decided their answer. So we split the
				question in two: is this gendered abuse on its own, and is it gendered abuse if aimed at a
				woman or queer person? On {(6058).toLocaleString('en-GB')} posts the answers differed for at least
				one annotator, and in Hindi on two posts in five.
			</p>
		</div>
		<figure class="fig two-q">
			<p class="ex ui">An invented post, for illustration</p>
			<blockquote>“Nobody asked for your opinion. Log off and stay off.”</blockquote>
			<div class="qs">
				<div>
					<span class="ui">Gendered abuse on its own?</span>
					<b class="num no">No</b>
					<small>rude, but nothing about gender</small>
				</div>
				<div>
					<span class="ui">Aimed at a woman journalist?</span>
					<b class="num yes">Yes</b>
					<small>
						by the annotators’ guideline, abuse aimed at a person of marginalised gender counts even
						when its words are not gendered
					</small>
				</div>
			</div>
		</figure>
		<div class="prose">
			<p>
				A third question asked whether a post was explicit or aggressive. The better of two models
				we fine-tuned on the labels reached macro F1 between 0.70 and 0.90 across languages and
				questions. The paper won the Outstanding Paper award at the Workshop on Online Abuse and
				Harms at NAACL 2024.
			</p>
		</div>
		<figure class="fig wide award">
			<div class="pic">
				<Img
					src="media/tools/woah-award.webp"
					alt="The Uli dataset presentation on a large screen in a conference hall, with remote presenters in video tiles"
					caption="Presenting the Uli dataset at WOAH, NAACL 2024. Photo, {credit}."
				/>
			</div>
			<PaperBox {pub} note="Data released as CSV files under CC BY 4.0." />
		</figure>
	</section>

	<section class="flow" id="feluda">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">3 · Feluda</span>
				<h2>An engine for searching images and video</h2>
			</header>
			<p>
				Misinformation in India travels as forwarded images, screenshots and short videos, in many
				languages. Feluda, which shares its name with Satyajit Ray’s detective, is Tattle’s engine
				for searching and grouping that kind of media at scale. Its parts are “operators”, plugins
				you mix and match: embed a video, hash an image, read the text in a meme. A newsroom on a
				budget can pick a cheap hash where a lab would run a neural network.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Pick a job</p>
			<Operators />
		</figure>
		<div class="prose">
			<p>
				I was one of Feluda’s maintainers. Among other things, I built the release tooling that lets
				each operator ship as its own Python package, versioned automatically from commit messages,
				so outside contributors can add operators without breaking anyone else’s.
			</p>
			<p class="aside-line ui">
				<Stamp size="sm" tone="ink" tilt={2}>Digital Public Good · 2023</Stamp>
				<a href="https://github.com/tattle-made/feluda">github.com/tattle-made/feluda →</a>
			</p>
		</div>
	</section>

	<section class="flow" id="tipline">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">4 · The tipline</span>
				<h2>Deepfakes during the world’s largest election</h2>
			</header>
			<p>
				In March 2024, weeks before India’s general election, the Misinformation Combat Alliance
				launched a Deepfakes Analysis Unit. Anyone could forward a suspicious video or audio clip to
				a WhatsApp number. Tattle built the platform behind it: a dashboard where the team triages
				and prioritises what comes in, escalates it to fact-checkers and forensic experts, and sends
				the person back a report on how the clip was manipulated. Feluda does the media processing.
			</p>
			<p>
				By the end of 2024 the tipline worked in seven languages, and the media it analysed has
				since been released as a dataset for research. Alongside the platform, I helped review
				open-source deepfake detectors, to see what newsrooms could run without a paid service.
			</p>
		</div>
		<figure class="fig wide split">
			<div class="pic">
				<Img
					src="media/tools/dau-illustration.webp"
					alt="Illustration of four people floating among screens of video, audio and charts, tracing links between them"
					caption="Illustration for the Deepfakes Analysis Unit. {credit}."
				/>
			</div>
			<div>
				<Img
					src="media/tools/dau-types.webp"
					alt="Diagram: deepfake types split into image and video (face swapping and reenactment, attribute editing, lip sync, talking face generation), audio (voice cloning, text-to-speech, emotion and scene fake) and multimodal (combinations of real and AI video and voice)"
					caption="The kinds of deepfake a detector has to tell apart, from our review of open-source detection. {credit}."
				/>
				<p class="fig-note">
					Coverage: The New York Times, “A Small Army Combating a Flood of Deepfakes in India’s
					Election”, June 2024.
				</p>
			</div>
		</figure>
	</section>

	<article class="flow prose">
		<Stitch label="What carried over" />
		<p>
			Building these tools taught me where measurement has to start: with the people the harm lands
			on, in their languages, and with the context a label can hide. The research on the other pages
			grew from that, from who betting ads reach to what chatbots tell people about their health.
		</p>
		<p class="muted small">
			I also contributed to a Pulitzer Center investigation of AI “nudifier” apps, tracing their
			websites, models and shared hosting.
		</p>
	</article>

	<StoryEnd next={['betting', 'info', 'health']} />
</div>

<style>
	.wide {
		grid-column: wide;
	}
	section {
		margin: 3rem 0;
		scroll-margin-top: 5rem;
	}
	.toc {
		margin: 0.5rem 0 1rem;
	}
	.toc ol {
		grid-column: wide;
		list-style: none;
		padding: 0;
		margin: 0;
		display: grid;
		grid-template-columns: repeat(4, minmax(0, 1fr));
		border-top: 2px solid var(--ink);
		border-bottom: 1px solid var(--rule);
		counter-reset: t;
	}
	.toc li {
		counter-increment: t;
		border-left: 1px solid var(--rule);
	}
	.toc li:first-child {
		border-left: 0;
	}
	.toc a {
		display: block;
		height: 100%;
		padding: 0.7rem 0.9rem 0.8rem;
		text-decoration: none;
		color: var(--ink-2);
		font-size: 0.92rem;
		line-height: 1.3;
	}
	.toc a::before {
		content: counter(t);
		display: block;
		font-family: var(--f-num);
		font-size: 1.6rem;
		line-height: 1;
		color: var(--accent);
	}
	.toc a:hover {
		background: var(--accent-soft);
	}
	.toc b {
		display: block;
		color: var(--ink);
		font-size: 1.02rem;
	}

	.shots {
		display: grid;
		grid-template-columns: 1.4fr 1fr 1.2fr;
		gap: 1.6rem;
		align-items: center;
	}
	.shot {
		background: var(--card);
		padding: 0.55rem;
		box-shadow: var(--shadow);
	}
	.s1 {
		transform: rotate(-1.2deg);
	}
	.s2 {
		transform: rotate(1deg);
	}
	.s3 {
		transform: rotate(-0.6deg);
	}
	.aside-line {
		display: flex;
		align-items: center;
		flex-wrap: wrap;
		gap: 0.6rem 1rem;
		font-size: 0.95rem;
		color: var(--ink-2);
	}
	.aside-line a {
		font-weight: 600;
	}

	.two-q {
		margin: 1.6rem 0;
		padding: 1.2rem 1.3rem 1.1rem;
		background: var(--card);
		border: 1px solid var(--rule);
		border-left: 4px solid var(--accent);
	}
	.ex {
		margin: 0;
		font-size: 0.78rem;
		font-weight: 700;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	.two-q blockquote {
		margin: 0.4rem 0 1rem;
		font-family: var(--f-display);
		font-size: 1.45rem;
		line-height: 1.25;
	}
	.qs {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 1rem;
	}
	.qs div {
		display: flex;
		flex-direction: column;
		gap: 0.15rem;
		padding-top: 0.6rem;
		border-top: 1px dotted var(--rule);
	}
	.qs span {
		font-weight: 600;
	}
	.qs b {
		font-size: 2rem;
		line-height: 1;
		font-weight: 500;
	}
	.qs .no {
		color: var(--ink-3);
	}
	.qs .yes {
		color: var(--sindoor);
	}
	.qs small {
		font-size: 0.88rem;
		color: var(--ink-2);
	}

	.award,
	.split {
		display: grid;
		grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
		gap: 2rem;
		align-items: center;
	}
	.award .pic {
		max-width: 20rem;
		justify-self: center;
	}
	.pic {
		background: var(--card);
		padding: 0.55rem;
		box-shadow: var(--shadow);
		transform: rotate(-1deg);
	}
	.small {
		font-size: 0.95rem;
	}

	/* Hero: three patches stitched together, kantha style, like Uli's quilt. */
	.quilt {
		position: relative;
		width: min(100%, 24rem);
		aspect-ratio: 1 / 1.02;
		margin: 0 auto;
	}
	.patch {
		position: absolute;
		background-size: cover;
		background-position: center;
		border: 6px solid #fffbf2;
		outline: 2px dashed color-mix(in oklab, var(--accent) 80%, transparent);
		outline-offset: -11px;
		box-shadow: var(--shadow);
	}
	.p1 {
		left: 0;
		top: 0;
		width: 62%;
		height: 58%;
		transform: rotate(-3deg);
	}
	.p2 {
		right: 0;
		top: 12%;
		width: 52%;
		height: 38%;
		transform: rotate(4deg);
		background-color: #fff;
		background-size: contain;
		background-repeat: no-repeat;
	}
	.p3 {
		left: 14%;
		bottom: 0;
		width: 70%;
		height: 44%;
		transform: rotate(1.5deg);
	}
	.label {
		position: absolute;
		padding: 0.15rem 0.5rem 0;
		background: var(--ink);
		color: var(--paper);
		font-weight: 700;
		font-size: 0.85rem;
		letter-spacing: 0.08em;
		text-transform: uppercase;
	}
	.l1 {
		left: 4%;
		top: 50%;
		transform: rotate(-3deg);
	}
	.l2 {
		right: 6%;
		top: 46%;
		transform: rotate(4deg);
	}
	.l3 {
		right: 10%;
		bottom: 5%;
		transform: rotate(1.5deg);
	}

	@media (max-width: 760px) {
		.toc ol {
			grid-template-columns: 1fr 1fr;
		}
		.toc li:nth-child(3) {
			border-left: 0;
		}
		.shots,
		.award,
		.split,
		.qs {
			grid-template-columns: minmax(0, 1fr);
		}
	}
</style>
