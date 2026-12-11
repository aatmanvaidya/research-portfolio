// Facts about the person and the work, shared by the home page and the stories.
// Keep venues and statuses in step with the CV (aatmanvaidya.github.io/assets/cv.pdf).

export const person = {
	name: 'Aatman Vaidya',
	links: {
		home: 'https://aatmanvaidya.github.io',
		cv: 'https://aatmanvaidya.github.io/assets/cv.pdf',
		scholar: 'https://scholar.google.com/citations?user=ohaxgwoAAAAJ',
		github: 'https://github.com/aatmanvaidya'
	}
};

export type Status = 'published' | 'review' | 'prep' | 'wip' | 'built';

export const statusLabel: Record<Status, string> = {
	published: 'Published',
	review: 'Under review',
	prep: 'In preparation',
	wip: 'Work in progress',
	built: 'Built and shipped'
};

export type Theme = 't-betting' | 't-tv' | 't-info' | 't-health' | 't-tattle';

export type Story = {
	slug: string;
	theme: Theme;
	kicker: string;
	title: string;
	claim: string;
	with: string;
	venue: string;
	status: Status;
	award?: string;
};

export const stories = {
	betting: {
		slug: 'betting/',
		theme: 't-betting',
		kicker: 'Betting and gambling ads',
		title: 'Who gets sold the bet',
		claim:
			'Three studies of how gambling is promoted and whom it reaches: Meta ads and app reviews in India, ad delivery in Europe, and odds on American cable news.',
		with: 'with Kiran Garimella',
		venue: 'Overview of three studies',
		status: 'published'
	},
	india: {
		slug: 'betting/india/index.html',
		theme: 't-betting',
		kicker: 'India',
		title: 'The ecosystem of betting apps in India',
		claim:
			'10,526 ads, 2,695 Instagram posts and 329,501 one-star reviews: what the apps promise, and what users report after they pay.',
		with: 'with Kiran Garimella',
		venue: 'ICWSM 2026',
		status: 'published',
		award: 'Best Paper Runner-Up'
	},
	europe: {
		slug: 'betting/europe/',
		theme: 't-betting',
		kicker: 'Europe and the UK',
		title: 'The algorithm picks the audience',
		claim:
			'161,559 gambling ads on Meta. Advertisers leave targeting open, delivery still goes mostly to men, and bans do not stop it.',
		with: 'with Kiran Garimella',
		venue: 'Under review at ACM FAccT 2027',
		status: 'review'
	},
	tv: {
		slug: 'betting/tv/',
		theme: 't-tv',
		kicker: 'United States',
		title: 'Odds on the news',
		claim:
			'Prediction-market odds moved from CNN’s ad breaks into its news graphics. By October 2026, one in six broadcasts named Kalshi or Polymarket on screen.',
		with: 'with Kiran Garimella',
		venue: 'Work in progress',
		status: 'wip'
	},
	uliDataset: {
		slug: 'uli-dataset/',
		theme: 't-tattle',
		kicker: 'Gendered abuse online',
		title: 'Abuse, labelled by the people it targets',
		claim:
			'Activists and researchers labelled 23,266 tweets in English, Hindi and Tamil. On 6,058, whether a post was abuse depended on who it was aimed at.',
		with: 'at Tattle Civic Tech',
		venue: 'WOAH at NAACL 2024',
		status: 'published',
		award: 'Outstanding Paper'
	},
	health: {
		slug: 'health/',
		theme: 't-health',
		kicker: 'Health questions to chatbots',
		title: 'What chatbots say when people ask about their health',
		claim:
			'One in seven ChatGPT conversations is about health. Judged with what the user said earlier, the share of risky replies nearly triples.',
		with: 'with Juhi Kulshrestha',
		venue: 'Work in progress',
		status: 'wip'
	},
	info: {
		slug: 'information-seeking/',
		theme: 't-info',
		kicker: 'Search engines and chatbots',
		title: 'Search for facts, chat for everything else',
		claim:
			'After adopting ChatGPT, people kept searching. Places and facts stayed with Google; advice and finished work went to the chatbot.',
		with: 'with Kiran Garimella',
		venue: 'In preparation for ACM TOCHI',
		status: 'prep'
	},
	benchmark: {
		slug: 'safety-benchmark/',
		theme: 't-tattle',
		kicker: 'AI safety in Indian languages',
		title: 'Safety tests in the languages people use',
		claim:
			'2,000 Hindi prompts on hate and sex-related crimes, written with 24 experts for the MLCommons benchmark, and a survey of what Indian-language evaluation can test.',
		with: 'at Tattle Civic Tech, for MLCommons',
		venue: 'MLCommons dataset, 2024 · arXiv 2025',
		status: 'published'
	},
	tools: {
		slug: 'tools/',
		theme: 't-tattle',
		kicker: 'Tools against online harms',
		title: 'Things we built at Tattle',
		claim:
			'A browser plugin that hides slurs in Indian languages, a tool for analysing multilingual and multimodal content, and the platform behind a deepfake tipline.',
		with: 'at Tattle Civic Tech',
		venue: 'Open source · two Digital Public Goods',
		status: 'built'
	}
} satisfies Record<string, Story>;

export type StoryKey = keyof typeof stories;

/** Entries under a direction on the home page: a story, or a section of the tools page. */
export type Entry = {
	key: string;
	href: string;
	title: string;
	claim: string;
	venue: string;
	status: Status;
	award?: string;
	sub?: boolean;
};

const entry = (k: StoryKey, sub = false): Entry => {
	const s: Story = stories[k];
	return {
		key: k,
		href: s.slug,
		title: s.title,
		claim: s.claim,
		venue: s.venue,
		status: s.status,
		award: s.award,
		sub
	};
};

export type Direction = {
	id: string;
	theme: Theme;
	title: string;
	blurb: string;
	entries: Entry[];
};

export const directions: Direction[] = [
	{
		id: 'harm',
		theme: 't-betting',
		title: 'Online platforms and measuring harm',
		blurb:
			'Who platforms put harmful products and abuse in front of, measured from ad libraries, broadcasts, app stores and social media posts.',
		entries: [
			entry('betting'),
			entry('india', true),
			entry('europe', true),
			entry('tv', true),
			entry('uliDataset')
		]
	},
	{
		id: 'safety',
		theme: 't-info',
		title: 'Safety in human–AI interactions',
		blurb:
			'What people ask chatbots, how that changes the way they search, and whether the answers are safe for them.',
		entries: [entry('health'), entry('info'), entry('benchmark')]
	},
	{
		id: 'tools',
		theme: 't-tattle',
		title: 'Tools to respond to online harms',
		blurb:
			'Open-source software built at Tattle Civic Tech with the people who face the harm, in the languages they use.',
		entries: [
			{
				key: 'uli',
				href: 'tools/#uli',
				title: 'Uli, a plugin that hides slurs',
				claim:
					'A browser extension that replaces slurs in English, Hindi and Tamil, from a list crowdsourced from activists, and lets people archive abuse aimed at them.',
				venue: 'Digital Public Good',
				status: 'built'
			},
			{
				key: 'feluda',
				href: 'tools/#feluda',
				title: 'Feluda, for multilingual and multimodal content',
				claim:
					'Analyses text, images and video in Indian languages for fact-checkers and researchers: OCR, embeddings, hashing and clustering.',
				venue: 'Digital Public Good',
				status: 'built'
			},
			{
				key: 'tipline',
				href: 'tools/#tipline',
				title: 'A deepfake tipline for an election',
				claim:
					'The platform behind the Deepfakes Analysis Unit’s WhatsApp tipline during India’s 2024 general election.',
				venue: 'Misinformation Combat Alliance, 2024',
				status: 'built'
			}
		]
	}
];

export const coverage = [
	{
		outlet: 'Pulitzer Center',
		logo: 'media/logos/pulitzer-center.svg',
		title: 'Desi Faces, Foreign Servers: Inside the AI Economy Undressing Women',
		date: 'June 2026',
		href: 'https://pulitzercenter.org/stories/desi-faces-foreign-servers-inside-ai-economy-undressing-women'
	},
	{
		outlet: 'The New York Times',
		logo: 'media/logos/nytimes.svg',
		title: 'A Small Army Combating a Flood of Deepfakes in India’s Election',
		date: 'June 2024',
		href: 'https://www.nytimes.com/2024/06/01/world/asia/india-election-deepfakes.html'
	},
	{
		outlet: 'Nieman Lab',
		logo: 'media/logos/nieman-lab.svg',
		title: 'Indian journalists are on the frontline in the fight against election deepfakes',
		date: 'May 2024',
		href: 'https://www.niemanlab.org/2024/05/indian-journalists-are-the-frontline-against-election-deepfakes/'
	}
];

export type Pub = {
	title: string;
	authors: string;
	venue: string;
	status: Status;
	award?: string;
	href?: string;
	story?: string;
};

export const publications: Pub[] = [
	{
		title: 'Women’s Health in AI Conversations',
		authors: 'Aatman Vaidya, Kate Hahn-Madole, Juhi Kulshrestha, Marcos Oliveira, Denis Bonnay',
		venue: 'In preparation',
		status: 'wip',
		story: 'health/'
	},
	{
		title: 'Information Seeking Across ChatGPT, Google Search and YouTube',
		authors: 'Aatman Vaidya, Kiran Garimella',
		venue: 'In preparation for ACM TOCHI',
		status: 'prep',
		href: 'https://gvrkiran.github.io/content/Information_Seeking_ChatGPT_GoogleSearch.pdf',
		story: 'information-seeking/'
	},
	{
		title: 'Auditing Gambling Ads on Meta in the EU and the UK',
		authors: 'Aatman Vaidya, Kiran Garimella',
		venue: 'Under review at ACM FAccT 2027',
		status: 'review',
		href: 'https://gvrkiran.github.io/content/betting_apps_EU_UK.pdf',
		story: 'betting/europe/'
	},
	{
		title: 'Quantifying the Illicit Ecosystem of Betting Apps in India',
		authors: 'Aatman Vaidya, Kiran Garimella',
		venue: 'ICWSM 2026',
		status: 'published',
		award: 'Best Paper Runner-Up',
		href: 'https://aatmanvaidya.github.io/assets/papers/betting_apps.pdf',
		story: 'betting/india/index.html'
	},
	{
		title: 'Analysis of Indic Language Capabilities in LLMs',
		authors: 'Aatman Vaidya, Tarunima Prabhakar, Denny George, Swair Shah',
		venue: 'arXiv 2501.13912',
		status: 'published',
		href: 'https://arxiv.org/abs/2501.13912',
		story: 'safety-benchmark/'
	},
	{
		title: 'AI Safety Benchmark Datasets in Hindi',
		authors: 'Tattle Civic Tech for MLCommons',
		venue: 'Project report, 2024',
		status: 'published',
		story: 'safety-benchmark/'
	},
	{
		title: 'The Uli Dataset: An Exercise in Experience Led Annotation of oGBV',
		authors:
			'Arnav Arora, Maha Jinadoss, Cheshta Arora, Denny George, … Aatman Vaidya, Tarunima Prabhakar',
		venue: 'WOAH at NAACL 2024',
		status: 'published',
		award: 'Outstanding Paper',
		href: 'https://aclanthology.org/2024.woah-1.16/',
		story: 'uli-dataset/'
	}
];
