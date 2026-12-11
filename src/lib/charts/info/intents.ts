// The paper's eight intents, in its order, with the short names used on the site.
export const intents = [
	{
		k: 'Concrete fact',
		emoji: '📌',
		family: 'Knowledge',
		paper: 'Knowledge: Concrete',
		gloss: 'a fact to look up'
	},
	{
		k: 'Concept',
		emoji: '💡',
		family: 'Knowledge',
		paper: 'Knowledge: Conceptual',
		gloss: 'an explanation'
	},
	{
		k: 'Local context',
		emoji: '📍',
		family: 'Knowledge',
		paper: 'Knowledge: Contextual',
		gloss: 'something here and now'
	},
	{
		k: 'How-to',
		emoji: '🛠️',
		family: 'Guidance',
		paper: 'Guidance: Instructional',
		gloss: 'steps to follow'
	},
	{
		k: 'Comparison',
		emoji: '⚖️',
		family: 'Guidance',
		paper: 'Guidance: Evaluative',
		gloss: 'which is better'
	},
	{
		k: 'Personal advice',
		emoji: '🧭',
		family: 'Guidance',
		paper: 'Guidance: Strategic',
		gloss: 'what should I do'
	},
	{
		k: 'Go to a site',
		emoji: '🔗',
		family: 'Output',
		paper: 'Output: Access',
		gloss: 'take me somewhere'
	},
	{
		k: 'Make me a thing',
		emoji: '✍️',
		family: 'Output',
		paper: 'Output: Deliverable',
		gloss: 'write, code or draw it'
	}
] as const;

// Topic labels from the paper's classifier, with an emoji for each.
export const topicEmoji: Record<string, string> = {
	'Technology & Computing': '💻',
	'Education & Learning': '🎓',
	Entertainment: '🎬',
	'Finance & Business': '💰',
	'Health & Wellness': '🩺',
	'Content & Social Media': '📱',
	'Personal & Lifestyle': '🏠',
	'News & Society': '📰',
	'Writing & Language': '📝'
};

export const intentEmoji = (k: string): string => intents.find((i) => i.k === k)?.emoji ?? '';

export const platforms = [
	{ k: 'chatgpt', label: 'ChatGPT', ai: true },
	{ k: 'gemini', label: 'Gemini', ai: true },
	{ k: 'google_search', label: 'Google Search', ai: false },
	{ k: 'youtube_search', label: 'YouTube Search', ai: false }
] as const;
