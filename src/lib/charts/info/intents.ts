// The paper's eight intents, in its order, with the short names used on the site.
export const intents = [
	{
		k: 'Concrete fact',
		family: 'Knowledge',
		paper: 'Knowledge: Concrete',
		gloss: 'a fact to look up'
	},
	{ k: 'Concept', family: 'Knowledge', paper: 'Knowledge: Conceptual', gloss: 'an explanation' },
	{
		k: 'Local context',
		family: 'Knowledge',
		paper: 'Knowledge: Contextual',
		gloss: 'something here and now'
	},
	{ k: 'How-to', family: 'Guidance', paper: 'Guidance: Instructional', gloss: 'steps to follow' },
	{ k: 'Comparison', family: 'Guidance', paper: 'Guidance: Evaluative', gloss: 'which is better' },
	{
		k: 'Personal advice',
		family: 'Guidance',
		paper: 'Guidance: Strategic',
		gloss: 'what should I do'
	},
	{ k: 'Go to a site', family: 'Output', paper: 'Output: Access', gloss: 'take me somewhere' },
	{
		k: 'Make me a thing',
		family: 'Output',
		paper: 'Output: Deliverable',
		gloss: 'write, code or draw it'
	}
] as const;

export const platforms = [
	{ k: 'chatgpt', label: 'ChatGPT', ai: true },
	{ k: 'gemini', label: 'Gemini', ai: true },
	{ k: 'google_search', label: 'Google Search', ai: false },
	{ k: 'youtube_search', label: 'YouTube Search', ai: false }
] as const;
