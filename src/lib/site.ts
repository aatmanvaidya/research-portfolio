// Facts about the person and the work, shared by the home page, the stories and the footer.
// Keep venues and statuses in step with the CV (docs/cv.pdf).

export const person = {
	name: 'Aatman Vaidya',
	tagline:
		'I audit how platforms and AI systems expose people to harm, and build tools that push back.',
	email: 'aatmanvaidya@gmail.com',
	links: {
		home: 'https://aatmanvaidya.github.io',
		cv: 'https://aatmanvaidya.github.io/assets/cv.pdf',
		scholar: 'https://scholar.google.com/citations?user=ohaxgwoAAAAJ',
		github: 'https://github.com/aatmanvaidya',
		twitter: 'https://twitter.com/aatman_vaidya',
		linkedin: 'https://www.linkedin.com/in/aatmanvaidya'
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

export type Story = {
	slug: string;
	theme: 't-betting' | 't-info' | 't-health' | 't-tools';
	kicker: string;
	title: string;
	claim: string;
	with: string;
};

export const stories = {
	betting: {
		slug: 'betting/',
		theme: 't-betting',
		kicker: 'Betting & gambling',
		title: 'Who gets sold the bet',
		claim:
			'Gambling apps reach people through ads that platforms say they police. I follow them from Indian Instagram to European feeds to American cable news.',
		with: 'with Kiran Garimella'
	},
	india: {
		slug: 'betting/india/',
		theme: 't-betting',
		kicker: 'Act one · India',
		title: 'Win guaranteed. Withdrawal pending.',
		claim:
			'10,526 ads, 2,695 Instagram posts and 329,501 one-star reviews: how betting apps sell easy money to Indian users, and what people report after they sign up.',
		with: 'with Kiran Garimella'
	},
	europe: {
		slug: 'betting/europe/',
		theme: 't-betting',
		kicker: 'Act two · Europe and the UK',
		title: 'The algorithm picks the audience',
		claim:
			'Advertisers leave targeting open; Meta still delivers gambling ads mostly to men, steered by what the picture shows.',
		with: 'with Kiran Garimella'
	},
	tv: {
		slug: 'betting/tv/',
		theme: 't-betting',
		kicker: 'Act three · United States',
		title: 'Odds on the news',
		claim:
			'Prediction-market odds moved from CNN’s ad breaks into its news graphics. By October 2026, one in six broadcasts named Kalshi or Polymarket on screen.',
		with: 'with Kiran Garimella'
	},
	info: {
		slug: 'information-seeking/',
		theme: 't-info',
		kicker: 'How people seek information',
		title: 'Search for facts, chat for everything else',
		claim:
			'People did not swap Google for ChatGPT. They split the work: places and facts go to search, advice and finished work go to the chatbot.',
		with: 'with Kiran Garimella'
	},
	health: {
		slug: 'ai-safety/',
		theme: 't-health',
		kicker: 'Health & safety in AI chatbots',
		title: 'What chatbots say when people ask about their health',
		claim:
			'One in seven chatbot conversations is about health. Read with what the user said earlier, the share of risky replies nearly triples.',
		with: 'with Juhi Kulshrestha'
	},
	tools: {
		slug: 'tools/',
		theme: 't-tools',
		kicker: 'Tools against online abuse',
		title: 'Things we built at Tattle',
		claim:
			'A browser plugin that hides slurs in Indian languages, an engine for searching images and video at scale, and the plumbing behind a deepfake tipline.',
		with: 'at Tattle Civic Tech'
	}
} satisfies Record<string, Story>;

export type Pub = {
	title: string;
	authors: string;
	venue: string;
	status: Status;
	award?: string;
	href?: string;
	story?: string;
};

// Most recent first. "Aatman Vaidya" is bolded where it appears.
export const publications: Pub[] = [
	{
		title: 'Women’s Health in AI Conversations',
		authors: 'Aatman Vaidya, Kate Hahn-Madole, Juhi Kulshrestha, Marcos Oliveira, Denis Bonnay',
		venue: 'In preparation',
		status: 'wip',
		story: 'ai-safety/'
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
		story: 'betting/india/'
	},
	{
		title: 'Transfer Learning for Multilingual Polarization Detection',
		authors: 'Aatman Vaidya',
		venue: 'SemEval at ACL 2026',
		status: 'published'
	},
	{
		title:
			'Modelling the Spread of Toxicity and Exploring its Mitigation on Online Social Networks',
		authors: 'Aatman Vaidya, Harsh Bhagat, Seema Nagar, Amit Nanavati',
		venue: 'arXiv 2511.20546',
		status: 'published',
		href: 'https://arxiv.org/abs/2511.20546'
	},
	{
		title: 'Analysis of Indic Language Capabilities in LLMs',
		authors: 'Aatman Vaidya, Tarunima Prabhakar, Denny George, Swair Shah',
		venue: 'arXiv 2501.13912',
		status: 'published',
		href: 'https://arxiv.org/abs/2501.13912',
		story: 'ai-safety/#before'
	},
	{
		title: 'AI Safety Benchmark Datasets in Hindi',
		authors: 'Tattle Civic Tech for MLCommons',
		venue: 'Project report, 2024',
		status: 'published',
		story: 'ai-safety/#before'
	},
	{
		title: 'The Uli Dataset: An Exercise in Experience Led Annotation of oGBV',
		authors:
			'Arnav Arora, Maha Jinadoss, Cheshta Arora, Denny George, … Aatman Vaidya, Tarunima Prabhakar',
		venue: 'WOAH at NAACL 2024',
		status: 'published',
		award: 'Outstanding Paper',
		href: 'https://aclanthology.org/2024.woah-1.16/',
		story: 'tools/#dataset'
	},
	{
		title: 'Analysing the Spread of Toxicity on Twitter',
		authors: 'Aatman Vaidya, Seema Nagar, Amit Nanavati',
		venue: 'CODS-COMAD 2024',
		status: 'published',
		href: 'https://doi.org/10.1145/3632410.3632436'
	}
];
