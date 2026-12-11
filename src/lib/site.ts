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

export type Theme =
	| 't-betting'
	| 't-india'
	| 't-europe'
	| 't-tv'
	| 't-info'
	| 't-health'
	| 't-uli'
	| 't-bench'
	| 't-tools';

export type Story = {
	slug: string;
	theme: Theme;
	kicker: string;
	title: string;
	claim: string;
	scale?: string;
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
		title: 'Gambling Ads in India, Europe and on US Television',
		claim:
			'Three studies of how gambling is promoted and whom it reaches: Meta ads and app reviews in India, ad delivery in Europe, and odds on American cable news.',
		scale: '3 markets · ads, reviews, TV',
		with: 'with Kiran Garimella',
		venue: 'Overview of three studies',
		status: 'published'
	},
	india: {
		slug: 'betting/india/index.html',
		theme: 't-india',
		kicker: 'India',
		title: 'Quantifying the Illicit Ecosystem of Betting Apps in India',
		claim:
			'Paid ads frame betting as simple, quick and highly winnable, while reviews describe difficulty winning, blocked or delayed withdrawals, unclear rules and extractive design.',
		scale: '10,526 relevant ads · 329,501 reviews',
		with: 'with Kiran Garimella',
		venue: 'ICWSM 2026',
		status: 'published',
		award: 'Best Paper Runner-Up'
	},
	europe: {
		slug: 'betting/europe/',
		theme: 't-europe',
		kicker: 'Europe and the UK',
		title: 'Auditing Gambling Ads on Meta in the EU and the UK',
		claim:
			'Gambling ads reach mostly young men (73% in the EU and 67% in the UK), even when advertisers leave targeting open to all genders and adult ages.',
		scale: '161.6K ads · 1.43B exposures',
		with: 'with Kiran Garimella',
		venue: 'Under review at ACM FAccT 2027',
		status: 'review'
	},
	tv: {
		slug: 'betting/tv/',
		theme: 't-tv',
		kicker: 'United States',
		title: 'Prediction Markets on US Cable News',
		claim:
			'Prediction-market odds moved from CNN’s ad breaks into its news graphics. By October 2026, one in six broadcasts named Kalshi or Polymarket on screen.',
		scale: '33.3K broadcasts · 4.1M frames',
		with: 'with Kiran Garimella',
		venue: 'Work in progress',
		status: 'wip'
	},
	uliDataset: {
		slug: 'uli-dataset/',
		theme: 't-uli',
		kicker: 'Gendered abuse online',
		title: 'The Uli Dataset: An Exercise in Experience Led Annotation of oGBV',
		claim:
			'Tweets in Hindi, Tamil and Indian English, annotated for gendered abuse by experts who identify as women or members of the LGBTQIA+ community in South Asia.',
		scale: '23.3K posts · 3 languages',
		with: 'at Tattle Civic Tech',
		venue: 'WOAH at NAACL 2024',
		status: 'published',
		award: 'Outstanding Paper'
	},
	health: {
		slug: 'health/',
		theme: 't-health',
		kicker: 'Health questions to chatbots',
		title: 'Women’s Health in AI Conversations',
		claim:
			'In the Spanish multi-chatbot panel, one in seven conversations concerns health. Giving the same safety judge earlier user context raises the share rated high-risk from 6.4% to 17.2% (preliminary).',
		scale: '316,269 chats · Spain panel',
		with: 'with Juhi Kulshrestha',
		venue: 'In preparation',
		status: 'wip'
	},
	info: {
		slug: 'information-seeking/',
		theme: 't-info',
		kicker: 'Search engines and chatbots',
		title: 'Information Seeking Across ChatGPT, Google Search and YouTube',
		claim:
			'People use assistants for advice and creating artifacts, and traditional search for navigation and facts. The event study estimates an uncertain decline in search volume after adoption, with little change in composition.',
		scale: '209 paired donors · 468K requests in routing analysis',
		with: 'with Kiran Garimella',
		venue: 'In preparation',
		status: 'prep'
	},
	benchmark: {
		slug: 'safety-benchmark/',
		theme: 't-bench',
		kicker: 'AI safety in Indian languages',
		title: 'AI Safety Benchmark Datasets in Hindi',
		claim:
			'2,000 Hindi prompts on hate and sex-related crimes, written in workshops with Hindi-speaking experts for the MLCommons AI Safety Benchmark.',
		scale: '2,000 Hindi prompts · 24 experts',
		with: 'at Tattle Civic Tech, for MLCommons',
		venue: 'MLCommons project report, 2024',
		status: 'published'
	},
	tools: {
		slug: 'tools/',
		theme: 't-tools',
		kicker: 'Tools against online harms',
		title: 'Tools to Respond to Online Harms',
		claim:
			'A browser plugin that hides slurs in Indian languages, a tool for analysing multilingual and multimodal content, and the platform behind a deepfake tipline.',
		scale: '3 open-source systems',
		with: 'at Tattle Civic Tech',
		venue: 'Open source · two Digital Public Goods',
		status: 'built'
	}
} satisfies Record<string, Story>;

export type StoryKey = keyof typeof stories;

/** Entries under a direction on the home page: a story, a paper or a section of the tools page. */
export type Entry = {
	key: string;
	href: string;
	title: string;
	venue: string;
	scale?: string;
	status: Status;
	award?: string;
	theme: Theme;
	sub?: boolean;
};

const entry = (k: StoryKey, sub = false): Entry => {
	const s: Story = stories[k];
	return {
		key: k,
		href: s.slug,
		title: s.title,
		venue: s.venue,
		scale: s.scale,
		status: s.status,
		award: s.award,
		theme: s.theme,
		sub
	};
};

export type Direction = {
	id: string;
	theme: Theme;
	title: string;
	entries: Entry[];
};

export const directions: Direction[] = [
	{
		id: 'harm',
		theme: 't-europe',
		title: 'Online platforms and measuring harm',
		entries: [entry('india'), entry('europe'), entry('tv'), entry('uliDataset')]
	},
	{
		id: 'safety',
		theme: 't-info',
		title: 'Safety in human–AI interactions',
		entries: [
			entry('health'),
			entry('info'),
			entry('benchmark'),
			{
				key: 'indic',
				href: 'safety-benchmark/#indic',
				title: 'Analysis of Indic Language Capabilities in LLMs',
				venue: 'arXiv 2025',
				scale: '28 LLMs · 12 languages',
				status: 'published',
				theme: 't-bench'
			}
		]
	},
	{
		id: 'tools',
		theme: 't-tools',
		title: 'Tools to respond to online harms',
		entries: [
			{
				key: 'uli',
				href: 'tools/#uli',
				title: 'Uli, a browser plugin against online gender-based violence',
				venue: 'Digital Public Good',
				scale: 'Hindi, Tamil & English',
				status: 'built',
				theme: 't-tools'
			},
			{
				key: 'feluda',
				href: 'tools/#feluda',
				title: 'Feluda, for multilingual and multimodal content',
				venue: 'Digital Public Good',
				scale: 'Text, image, audio, video',
				status: 'built',
				theme: 't-tools'
			},
			{
				key: 'tipline',
				href: 'tools/#tipline',
				title: 'The Deepfakes Analysis Unit tipline',
				venue: 'India’s 2024 general election',
				scale: 'WhatsApp tipline · 7 languages',
				status: 'built',
				theme: 't-tools'
			}
		]
	}
];

export type Coverage = {
	outlet: string;
	/** Wordmark in static/; without one the outlet's name is set in type. */
	logo?: string;
	title: string;
	date: string;
	href: string;
};

export const coverage: Coverage[] = [
	{
		outlet: 'Pulitzer Center',
		logo: 'media/logos/pulitzer-center.svg',
		title: 'Desi Faces, Foreign Servers: Inside the AI Economy Undressing Women',
		date: 'June 2026',
		href: 'https://pulitzercenter.org/stories/desi-faces-foreign-servers-inside-ai-economy-undressing-women'
	},
	{
		outlet: 'Center for Democracy & Technology',
		logo: 'media/logos/cdt.svg',
		title: 'Moderating Tamil Content on Social Media',
		date: 'May 2025',
		href: 'https://cdt.org/insights/moderating-tamil-content-on-social-media/'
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
	code?: string;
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
		code: 'https://huggingface.co/datasets/aatman/gambling-ads',
		story: 'betting/europe/'
	},
	{
		title: 'Quantifying the Illicit Ecosystem of Betting Apps in India',
		authors: 'Aatman Vaidya, Kiran Garimella',
		venue: 'ICWSM 2026',
		status: 'published',
		award: 'Best Paper Runner-Up',
		href: 'https://aatmanvaidya.github.io/assets/papers/betting_apps.pdf',
		code: 'https://github.com/aatmanvaidya/Quantifying-the-Illicit-Ecosystem-of-Betting-Apps-in-India',
		story: 'betting/india/index.html'
	},
	{
		title: 'Transfer Learning for Multilingual Polarization Detection',
		authors: 'Aatman Vaidya',
		venue: 'Workshop on Semantic Evaluation at ACL 2026',
		status: 'published'
	},
	{
		title: 'Modelling the Spread of Toxicity',
		authors: 'Aatman Vaidya, Harsh Bhagat, Seema Nagar, Amit Nanavati',
		venue: 'arXiv 2511.20546 (extended from ACM CODS-COMAD 2024)',
		status: 'published',
		href: 'https://arxiv.org/abs/2511.20546'
	},
	{
		title: 'Analysis of Indic Language Capabilities in LLMs',
		authors: 'Aatman Vaidya, Tarunima Prabhakar, Denny George, Swair Shah',
		venue: 'arXiv 2501.13912',
		status: 'published',
		href: 'https://arxiv.org/abs/2501.13912',
		story: 'safety-benchmark/#indic'
	},
	{
		title: 'AI Safety Benchmark Datasets in Hindi',
		authors: 'Tattle Civic Tech for MLCommons',
		venue: 'MLCommons project report, 2024',
		status: 'published',
		href: 'https://tattle.co.in/products/ml-commons-safety-benchmark/',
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
		code: 'https://github.com/tattle-made/Uli',
		story: 'uli-dataset/'
	}
];
