<script lang="ts">
	import '@fontsource-variable/dm-sans/wght.css';
	import ArrowRight from '@lucide/svelte/icons/arrow-right';
	import ScanSearch from '@lucide/svelte/icons/scan-search';
	import MessageSquareWarning from '@lucide/svelte/icons/message-square-warning';
	import Tags from '@lucide/svelte/icons/tags';
	import Inbox from '@lucide/svelte/icons/inbox';
	import ListChecks from '@lucide/svelte/icons/list-checks';
	import FileSearch from '@lucide/svelte/icons/file-search';
	import Send from '@lucide/svelte/icons/send';
	import Wrench from '@lucide/svelte/icons/wrench';
	import Operators from '#lib/charts/tools/Operators.svelte';
	import BrandIcon from '#lib/components/BrandIcon.svelte';
	import Img from '#lib/components/Img.svelte';
	import InkScenes from '#lib/components/InkScenes.svelte';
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
	<title>Tools to Respond to Online Harms · Aatman Vaidya</title>
	<meta
		name="description"
		content="Open-source tools built at Tattle Civic Tech: Uli, a browser plugin that hides slurs in Indian languages; Feluda, a tool to analyse multilingual and multimodal content; and the platform behind a deepfake tipline."
	/>
</svelte:head>

<div class="page t-tools">
	<StoryHead
		kicker="Tattle Civic Tech · 2023 to 2025"
		title="Tools to Respond to Online Harms"
		dek="Open-source tools built at Tattle Civic Tech in India for people at the receiving end of online harms: a browser plugin to respond to online gender-based violence, a tool to analyse multilingual and multimodal content, and the platform behind a deepfake tipline during India’s 2024 general election."
		byline="Research engineer at Tattle Civic Tech (Aug 2023 – Sep 2025) · with Tarunima Prabhakar, Denny George and the Tattle team"
		stamps={[{ text: '2 Digital Public Goods', tone: 'ink' }, { text: 'Open source' }]}
		links={[
			{ label: 'Uli on GitHub', href: 'https://github.com/tattle-made/Uli', kind: 'github' },
			{ label: 'Feluda on GitHub', href: 'https://github.com/tattle-made/feluda', kind: 'github' },
			{
				label: 'DAU dashboard',
				href: 'https://github.com/tattle-made/dau-dashboard',
				kind: 'github'
			}
		]}
	>
		{#snippet art()}
			<ul class="kit" aria-label="The tools on this page">
				<li>
					<a href="#uli" class="uli ink-card">
						<img
							src={media('media/tools/uli-logo.webp')}
							alt="Uli"
							class="logo"
							width="574"
							height="247"
						/>
						<span class="ui">Hides slurs in English, Hindi and Tamil</span>
					</a>
				</li>
				<li>
					<a href="#feluda" class="ink-card">
						<span class="ic"><ScanSearch class="icon" aria-hidden="true" /></span>
						<b class="ui">Feluda</b>
						<span class="ui">Analyses multilingual and multimodal content</span>
					</a>
				</li>
				<li>
					<a href="#tipline" class="ink-card">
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
				<img
					src={media('media/tools/uli-logo.webp')}
					alt="Uli"
					class="sec-logo"
					width="574"
					height="247"
				/>
				<h2>A browser plugin to respond to online gender-based violence</h2>
			</header>
			<p>
				Uli is a browser-based tool to help mitigate the effects of online gender-based violence on
				those at the receiving end of it. Moderation happens at the
				<span class="highlight">user’s end</span> rather than the platform’s. It includes a machine-learning
				feature for the redaction of abusive posts, as well as the redaction of problematic words and
				tools for archiving abuse. The list of slurs and coded words in Indian languages is crowdsourced
				from researchers and feminist and gender rights organisations in India.
			</p>
			<p>
				Newer versions show metadata for a flagged word on hover: its severity, whether it is casual
				or appropriated, why it is a problem, and its categories.
			</p>
		</div>
		<figure class="fig wide shots">
			<Img
				src="media/tools/uli-metadata.webp"
				width={690}
				height={524}
				alt="Uli's hover card on a highlighted word, showing its severity, whether it is casual or appropriated, why it is a problem and its categories"
				caption="Hover for metadata: Uli explains a flagged word in place. Screenshot, {credit}."
			/>
			<Img
				src="media/tools/uli-settings.webp"
				width={468}
				height={464}
				alt="Uli settings: language, slur replacement or metadata, a personal block list and a button to download new crowdsourced slurs"
				caption="Uli’s settings: replace slurs, show metadata, keep a personal block list. Screenshot, {credit}."
			/>
			<Img
				src="media/tools/uli-quilting.webp"
				width={990}
				height={628}
				alt="Embroidered illustration of two women stitching a quilt together"
				caption="From Uli’s illustrations, which borrow the image of a quilt pieced together by many hands. {credit}."
			/>
		</figure>
		<div class="prose">
			<div class="role-box">
				<p class="role-k ui"><Wrench class="icon" aria-hidden="true" /> My contribution</p>
				<p>
					Co-created the multilingual gendered-abuse dataset and fine-tuned the transformer models
					powering Uli’s ML post-redaction across Hindi, Tamil and Indian English, and engineered
					features in the browser extension for user-end slur redaction and contextual word
					metadata.
				</p>
			</div>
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
				Feluda is a configurable engine for analysing multilingual and multimodal content at scale
				(text, images, audio and video) for fact-checkers and researchers in India. Its components
				are <span class="highlight">operators</span>, plugins that are combined for a task: video
				embeddings, perceptual hashing, optical character recognition and clustering. A newsroom
				with limited compute can choose a perceptual hash where a lab would run a neural network.
			</p>
		</div>
		<figure class="fig wide">
			<p class="fig-title">Pick a job, see the operators it uses</p>
			<Operators />
		</figure>
		<figure class="fig wide sim">
			<Img
				src="media/tools/feluda-similarity.webp"
				width={1200}
				height={630}
				alt="Two query images, each with arrows to the copies Feluda found: a fake breaking-news graphic about cannabis and the coronavirus, and a photo reused in a doctored ad and in news stories"
				caption="Similarity search with Feluda. Left: a fake “breaking news” graphic and the posts that reused it. Right: one photo found in a doctored ad marked fake and in two news stories; the doctored ad reads “Patanjali Ayurvedic chicken masala” (translated from Hindi). {credit}."
			/>
			<figcaption class="fig-note">
				Two images and the copies Feluda found of each. The doctored ad on the right reads
				“Patanjali Ayurvedic chicken masala” (translated from Hindi).
			</figcaption>
		</figure>
		<div class="prose">
			<div class="role-box">
				<p class="role-k ui"><Wrench class="icon" aria-hidden="true" /> My contribution</p>
				<p>
					Core maintainer of Feluda; architected the modular packaging and automated release tooling
					that publishes each multimodal operator as an independent, commit-versioned Python package
					on PyPI, enabling external contributors and low-compute deployments to install only the
					operators they need.
				</p>
			</div>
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
				<h2>The Deepfakes Analysis Unit tipline</h2>
			</header>
			<p>
				In March 2024, ahead of India’s general election, the Misinformation Combat Alliance
				launched the Deepfakes Analysis Unit, with a WhatsApp tipline to which the public could
				forward suspicious video and audio. Tattle built the platform behind the tipline, with
				Feluda processing the media.
			</p>
		</div>
		<div class="wide">
			<InkScenes scene="whatsapp-tipline" />
		</div>
		<figure class="fig wide">
			<p class="fig-title">What happened to a forwarded clip</p>
			<StepFlow steps={tipline} />
		</figure>
		<div class="prose">
			<p>
				By the end of 2024 the tipline worked in seven languages, and the media it analysed has
				since been released as a dataset for research.
			</p>
			<div class="role-box">
				<p class="role-k ui"><Wrench class="icon" aria-hidden="true" /> My contribution</p>
				<p>
					Helped build and maintain the tipline triage dashboard and Feluda media-clustering backend
					supporting fact-checkers across seven languages during the 2024 election, and evaluated
					open-source audio/video deepfake detectors for newsrooms operating without paid commercial
					APIs.
				</p>
			</div>
			<p class="aside-line ui">
				<Stamp size="sm" tone="ink">India’s 2024 election · 7 languages</Stamp>
				<a href="https://github.com/tattle-made/dau-dashboard">
					<BrandIcon name="github" /> tattle-made/dau-dashboard
				</a>
			</p>
		</div>
		<figure class="fig wide split">
			<Img
				src="media/tools/dau-illustration.webp"
				width={1400}
				height={930}
				alt="Illustration of four people floating among screens of video, audio and charts, tracing links between them"
				caption="Illustration for the Deepfakes Analysis Unit. {credit}."
			/>
			<div>
				<Img
					src="media/tools/dau-types.webp"
					width={1260}
					height={506}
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
			<span class="kicker">Related research</span>
			<h2>Datasets built with the people who face the harm</h2>
		</header>
		<p>
			The datasets behind these tools followed a participatory approach. For the
			<a href={link('uli-dataset/')}>Uli dataset</a> and the
			<a href={link('safety-benchmark/')}>Hindi AI safety benchmark prompts</a>, definitions and
			labels came from activists, researchers and practitioners with lived or professional
			experience of the harm, in the languages they use.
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
		scroll-margin-top: 1.5rem;
	}
	.wide {
		grid-column: wide;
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
		text-decoration: none;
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
	.role-box {
		margin: 1.1rem 0 1rem;
		padding: 0.85rem 1rem;
		background: var(--card);
		border: 1.5px solid var(--ink-line);
		border-left: 4px solid var(--cool);
		border-radius: var(--radius);
	}
	.role-k {
		display: flex;
		align-items: center;
		gap: 0.4em;
		margin: 0 0 0.3rem !important;
		font-size: 0.75rem;
		font-weight: 800;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--cool);
	}
	.role-box p:last-child {
		margin: 0;
		font-size: 0.96rem;
		line-height: 1.5;
		color: var(--ink-2);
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
