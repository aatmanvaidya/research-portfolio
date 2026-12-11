import type { Component } from 'svelte';
import Clapperboard from '@lucide/svelte/icons/clapperboard';
import Compass from '@lucide/svelte/icons/compass';
import GraduationCap from '@lucide/svelte/icons/graduation-cap';
import House from '@lucide/svelte/icons/house';
import Laptop from '@lucide/svelte/icons/laptop';
import Lightbulb from '@lucide/svelte/icons/lightbulb';
import Link from '@lucide/svelte/icons/link';
import ListChecks from '@lucide/svelte/icons/list-checks';
import MapPin from '@lucide/svelte/icons/map-pin';
import Newspaper from '@lucide/svelte/icons/newspaper';
import NotebookPen from '@lucide/svelte/icons/notebook-pen';
import PenLine from '@lucide/svelte/icons/pen-line';
import Pin from '@lucide/svelte/icons/pin';
import Scale from '@lucide/svelte/icons/scale';
import Smartphone from '@lucide/svelte/icons/smartphone';
import Stethoscope from '@lucide/svelte/icons/stethoscope';
import Wallet from '@lucide/svelte/icons/wallet';

// The paper's eight intents, in its order, with the short names used on the site.
export const intents = [
	{
		k: 'Concrete fact',
		icon: Pin,
		family: 'Knowledge',
		paper: 'Knowledge: Concrete',
		gloss: 'a fact to look up'
	},
	{
		k: 'Concept',
		icon: Lightbulb,
		family: 'Knowledge',
		paper: 'Knowledge: Conceptual',
		gloss: 'an explanation'
	},
	{
		k: 'Local context',
		icon: MapPin,
		family: 'Knowledge',
		paper: 'Knowledge: Contextual',
		gloss: 'something here and now'
	},
	{
		k: 'How-to',
		icon: ListChecks,
		family: 'Guidance',
		paper: 'Guidance: Instructional',
		gloss: 'steps to follow'
	},
	{
		k: 'Comparison',
		icon: Scale,
		family: 'Guidance',
		paper: 'Guidance: Evaluative',
		gloss: 'which is better'
	},
	{
		k: 'Personal advice',
		icon: Compass,
		family: 'Guidance',
		paper: 'Guidance: Strategic',
		gloss: 'what should I do'
	},
	{
		k: 'Go to a site',
		icon: Link,
		family: 'Output',
		paper: 'Output: Access',
		gloss: 'take me somewhere'
	},
	{
		k: 'Make me a thing',
		icon: PenLine,
		family: 'Output',
		paper: 'Output: Deliverable',
		gloss: 'write, code or draw it'
	}
] as const;

// Topic labels from the paper's classifier, each with a Lucide icon.
export const topicIcon: Record<string, Component> = {
	'Technology & Computing': Laptop,
	'Education & Learning': GraduationCap,
	Entertainment: Clapperboard,
	'Finance & Business': Wallet,
	'Health & Wellness': Stethoscope,
	'Content & Social Media': Smartphone,
	'Personal & Lifestyle': House,
	'News & Society': Newspaper,
	'Writing & Language': NotebookPen
};

export const intentIcon = (k: string): Component | undefined =>
	intents.find((i) => i.k === k)?.icon;

export const platforms = [
	{ k: 'chatgpt', label: 'ChatGPT', ai: true, brand: 'chatgpt' },
	{ k: 'gemini', label: 'Gemini', ai: true, brand: 'gemini' },
	{ k: 'google_search', label: 'Google Search', ai: false, brand: 'google' },
	{ k: 'youtube_search', label: 'YouTube Search', ai: false, brand: 'youtube' }
] as const;
