<script lang="ts">
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import ScanSearch from '@lucide/svelte/icons/scan-search';
	import MessageSquareWarning from '@lucide/svelte/icons/message-square-warning';
	import Tags from '@lucide/svelte/icons/tags';
	import Inbox from '@lucide/svelte/icons/inbox';
	import ListChecks from '@lucide/svelte/icons/list-checks';
	import FileSearch from '@lucide/svelte/icons/file-search';
	import Send from '@lucide/svelte/icons/send';
	import Operators from '#lib/charts/tools/Operators.svelte';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import Img from '#lib/components/Img.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import StepFlow from '#lib/components/StepFlow.svelte';
	import StoryEnd from '#lib/components/StoryEnd.svelte';
	import StoryHead from '#lib/components/StoryHead.svelte';
	import { link, media } from '#lib/paths.ts';

	const credit = 'Tattle Civic Tech, CC BY 4.0';

	const tipline = [
		{
			icon: Inbox,
			title: 'Forward',
			text: 'Anyone sends a suspicious video or audio clip to a WhatsApp number.'
		},
		{
			icon: ListChecks,
			title: 'Triage',
			text: 'The team triages and prioritises incoming clips on a dashboard, with Feluda processing the media.'
		},
		{
			icon: FileSearch,
			title: 'Analyse',
			text: 'Fact-checkers and forensic experts examine the clip with detection tools.'
		},
		{
			icon: Send,
			title: 'Report back',
			text: 'The sender gets a report on whether and how the clip was manipulated.'
		}
	];
</script>

<svelte:head>
	<title>Tools to respond to online harms · Tattle Civic Tech · Aatman Vaidya</title>
	<meta
		name="description"
		content="Open-source tools built at Tattle Civic Tech: Uli, a browser plugin that hides slurs in Indian languages; Feluda, a tool to analyse multilingual and multimodal content; and the platform behind a deepfake tipline."
	/>
</svelte:head>

<div class="t-tattle">
	<StoryHead
		kicker="Tools to respond to online harms"
		title="Things we built at Tattle"
		dek="Before I measured online harm, I spent two years building against it. Tattle is a small civic-tech group in India that makes open-source tools for the people on the receiving end: a plugin that hides slurs, a tool to analyse multilingual and multimodal content, and the platform behind a deepfake tipline."
		byline="Research engineer at Tattle Civic Tech, Aug 2023 to Sep 2025 · with Tarunima Prabhakar, Denny George and the Tattle team"
		stamps={[
			{ text: '2 Digital Public Goods', tone: 'ink' },
			{ text: 'Open source', tone: 'ink' }
		]}
	>
		{#snippet art()}
			<ul class="kit" aria-label="The tools on this page">
				<li>
					<a href="#uli" class="uli">
						<img src={media('media/tools/uli-logo.webp')} alt="Uli" class="logo" />
						<span class="ui">Hides slurs in English, Hindi and Tamil</span>
					</a>
				</li>
				<li>
					<a href="#feluda">
						<span class="ic"><ScanSearch class="icon" aria-hidden="true" /></span>
						<b class="ui">Feluda</b>
						<span class="ui">Analyses multilingual and multimodal content</span>
					</a>
				</li>
				<li>
					<a href="#tipline">
						<span class="ic"><MessageSquareWarning class="icon" aria-hidden="true" /></span>
						<b class="ui">Deepfake tipline</b>
						<span class="ui">India’s 2024 general election</span>
					</a>
				</li>
			</ul>
		{/snippet}
	</StoryHead>

	<section class="flow" id="uli">
		<div class="prose">
			<header class="section-head">
				<img src={media('media/tools/uli-logo.webp')} alt="Uli" class="sec-logo" />
				<h2>A plugin that hides the slurs</h2>
			</header>
			<p>
				People of marginalised genders in India meet abuse online every day, much of it in Hindi,
				Tamil or a mix of languages that platform moderation handles poorly. Uli is a browser
				extension that works on the user’s side of the screen. It hides slurs from a list
				crowdsourced from gender-rights activists and researchers, lets people archive abuse aimed
				at them, and flags abusive posts with a machine-learning model.
			</p>
			<p>
				Hiding a word sounds small. Slurs are so common that people stop registering them; replacing
				them interrupts the scroll and makes the abuse visible again. Newer versions explain a word
				on hover: how severe it is, and why it is a problem.
			</p>
		</div>
		<figure class="fig wide shots">
			<Img
				src="media/tools/uli-metadata.webp"
				alt="Uli's hover card on a highlighted word, showing its severity, whether it is casual or appropriated, why it is a problem and its categories"
				caption="Hover for metadata: Uli explains a flagged word in place. Screenshot, {credit}."
			/>
			<Img
				src="media/tools/uli-settings.webp"
				alt="Uli settings: language, slur replacement or metadata, a personal block list and a button to download new crowdsourced slurs"
				caption="Uli’s settings: replace slurs, show metadata, keep a personal block list. Screenshot, {credit}."
			/>
			<Img
				src="media/tools/uli-quilting.webp"
				alt="Embroidered illustration of two women stitching a quilt together"
				caption="From Uli’s illustrations, which borrow the image of a quilt pieced together by many hands. {credit}."
			/>
		</figure>
		<div class="prose">
			<p class="aside-line ui">
				<Stamp size="sm" tone="ink">Digital Public Good · 2024</Stamp>
				<a href="https://github.com/tattle-made/Uli"><BrandIcon name="github" /> tattle-made/Uli</a>
			</p>
			<a class="xlink" href={link('uli-dataset/')}>
				<span class="ic"><Tags class="icon" aria-hidden="true" /></span>
				<span>
					<b class="ui">The Uli dataset</b>
					<span>
						Built for Uli’s machine-learning feature: 23,266 posts labelled by activists and
						researchers who face gendered abuse. Outstanding Paper, WOAH 2024.
					</span>
				</span>
				<ArrowRight class="icon go" aria-hidden="true" />
			</a>
		</div>
	</section>

	<section class="flow" id="feluda">
		<div class="prose">
			<header class="section-head">
				<span class="kicker"><ScanSearch class="icon" aria-hidden="true" /> Feluda</span>
				<h2>A tool to analyse multilingual and multimodal content</h2>
			</header>
			<p>
				Misinformation and abuse in India travel as forwarded images, screenshots, voice notes and
				short videos, in many languages at once. Feluda, which shares its name with Satyajit Ray’s
				detective, is Tattle’s configurable engine for analysing that kind of content at scale. Its
				parts are “operators”, plugins you mix and match: embed a video, hash an image, read the
				text in a meme, cluster what looks alike. A newsroom on a budget can pick a cheap hash where
				a lab would run a neural network.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Pick a job, see the operators it uses</p>
			<Operators />
		</figure>
		<figure class="fig wide sim">
			<Img
				src="media/tools/feluda-similarity.webp"
				alt="Two query images, each with arrows to the copies Feluda found: a fake breaking-news graphic about cannabis and the coronavirus, and a photo reused in a doctored ad and in news stories"
				caption="Similarity search with Feluda. Left: a fake “breaking news” graphic and the posts that reused it. Right: one photo found in a doctored ad marked fake and in two news stories; the doctored ad reads “Patanjali Ayurvedic chicken masala” (translated from Hindi). {credit}."
			/>
			<figcaption class="fig-note">
				Two images and the copies Feluda found of each. The doctored ad on the right reads
				“Patanjali Ayurvedic chicken masala” (translated from Hindi).
			</figcaption>
		</figure>
		<div class="prose">
			<p>
				I was one of Feluda’s maintainers. Among other things, I built the release tooling that lets
				each operator ship as its own Python package, versioned automatically from commit messages,
				so outside contributors can add operators without breaking anyone else’s.
			</p>
			<p class="aside-line ui">
				<Stamp size="sm" tone="ink">Digital Public Good · 2023</Stamp>
				<a href="https://github.com/tattle-made/feluda">
					<BrandIcon name="github" /> tattle-made/feluda
				</a>
			</p>
		</div>
	</section>

	<section class="flow" id="tipline">
		<div class="prose">
			<header class="section-head">
				<span class="kicker">
					<MessageSquareWarning class="icon" aria-hidden="true" /> The tipline
				</span>
				<h2>Deepfakes during the world’s largest election</h2>
			</header>
			<p>
				In March 2024, weeks before India’s general election, the Misinformation Combat Alliance
				launched a Deepfakes Analysis Unit. Anyone could forward a suspicious video or audio clip to
				a WhatsApp number. Tattle built the platform behind it, with Feluda doing the media
				processing.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">What happened to a forwarded clip</p>
			<StepFlow steps={tipline} />
		</figure>
		<div class="prose">
			<p>
				By the end of 2024 the tipline worked in seven languages, and the media it analysed has
				since been released as a dataset for research. Alongside the platform, I helped review
				open-source deepfake detectors, to see what newsrooms could run without a paid service.
			</p>
		</div>
		<figure class="fig wide split">
			<Img
				src="media/tools/dau-illustration.webp"
				alt="Illustration of four people floating among screens of video, audio and charts, tracing links between them"
				caption="Illustration for the Deepfakes Analysis Unit. {credit}."
			/>
			<div>
				<Img
					src="media/tools/dau-types.webp"
					alt="Diagram: deepfake types split into image and video (face swapping and reenactment, attribute editing, lip sync, talking face generation), audio (voice cloning, text-to-speech, emotion and scene fake) and multimodal (combinations of real and AI video and voice)"
					caption="The kinds of deepfake a detector has to tell apart, from our review of open-source detection. {credit}."
				/>
				<p class="fig-note">
					The kinds of deepfake a detector has to tell apart, from our review of open-source
					detectors. The tipline was covered by The New York Times in June 2024.
				</p>
			</div>
		</figure>
	</section>

	<article class="flow prose">
		<header class="section-head">
			<span class="kicker">What carried over</span>
			<h2>Measurement starts with the people the harm lands on</h2>
		</header>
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

	<StoryEnd next={['uliDataset', 'benchmark', 'betting']} />
</div>

<style>
	section.flow {
		margin: 0;
		scroll-margin-top: 1rem;
	}
	.kit {
		list-style: none;
		margin: 0 auto;
		padding: 0;
		display: grid;
		gap: 0.7rem;
		width: min(100%, 24rem);
	}
	.kit a {
		display: grid;
		grid-template-columns: 2.4rem 1fr;
		align-items: center;
		gap: 0.1rem 0.8rem;
		padding: 0.85rem 1rem;
		border: 1px solid var(--rule);
		border-radius: 12px;
		background: var(--card);
		text-decoration: none;
		box-shadow: var(--shadow);
		transition: transform 0.15s;
	}
	.kit a:hover {
		transform: translateX(3px);
		color: inherit;
	}
	.kit a.uli {
		grid-template-columns: 5.6rem 1fr;
	}
	.kit .logo {
		height: 2.3rem;
		width: auto;
	}
	.kit .ic {
		grid-row: span 2;
		display: grid;
		place-items: center;
		width: 2.4rem;
		height: 2.4rem;
		border-radius: 50%;
		background: var(--accent-soft);
		color: var(--accent);
		font-size: 1.2rem;
	}
	.kit b {
		font-weight: 800;
	}
	.kit span.ui {
		font-size: 0.85rem;
		color: var(--ink-2);
	}
	.sec-logo {
		display: block;
		height: 2.4rem;
		width: auto;
		margin-bottom: 0.6rem;
	}
	.section-head .kicker {
		display: inline-flex;
		align-items: center;
		gap: 0.4em;
	}
	.shots {
		display: grid;
		grid-template-columns: 1.4fr 1fr 1.2fr;
		gap: 1.2rem;
		align-items: center;
	}
	.shots :global(img),
	.split :global(img),
	.sim :global(img) {
		border-radius: var(--radius);
		box-shadow: var(--shadow);
	}
	@media (max-width: 46rem) {
		.shots {
			grid-template-columns: 1fr 1fr;
		}
	}
	.sim {
		max-width: 48rem;
		margin-inline: auto;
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
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
		font-weight: 650;
	}
	.xlink {
		display: grid;
		grid-template-columns: auto 1fr auto;
		gap: 0.9rem;
		align-items: center;
		margin: 1.4rem 0 0;
		padding: 0.9rem 1rem;
		border: 1px solid var(--rule);
		border-left: 4px solid var(--accent);
		border-radius: var(--radius);
		text-decoration: none;
		background: var(--accent-soft);
	}
	.xlink:hover {
		color: inherit;
		border-color: var(--accent);
	}
	.xlink .ic {
		display: grid;
		place-items: center;
		width: 2.4rem;
		height: 2.4rem;
		border-radius: 50%;
		background: white;
		color: var(--accent);
		font-size: 1.2rem;
	}
	.xlink b {
		display: block;
		font-size: 1.02rem;
	}
	.xlink span span {
		font-size: 0.92rem;
		line-height: 1.45;
		color: var(--ink-2);
	}
	.xlink :global(.go) {
		color: var(--accent);
	}
	.split {
		display: grid;
		grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
		gap: 1.5rem;
		align-items: center;
	}
	@media (max-width: 46rem) {
		.split {
			grid-template-columns: minmax(0, 1fr);
		}
	}
	.small {
		font-size: 0.95rem;
	}
</style>
