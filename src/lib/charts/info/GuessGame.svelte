<!-- Reader guesses where each request was typed. Requests are the paper's rephrased examples. -->
<script lang="ts">
	type Where = 'google' | 'chatgpt';
	const cards: { q: string; where: Where; intent: string; note: string; tr?: boolean }[] = [
		{
			q: 'gold rate today',
			where: 'google',
			intent: 'Concrete fact',
			note: 'A quick lookup. The median participant sent about 1 percent of these to ChatGPT.'
		},
		{
			q: 'can you make this resume professional for me',
			where: 'chatgpt',
			intent: 'Make me a thing',
			note: 'Finished work goes to the assistant: on average, 44 percent of a person’s ChatGPT requests asked for something to be made.'
		},
		{
			q: 'career options after 12th science pcb with high salary in goa',
			where: 'google',
			intent: 'Personal advice',
			note: 'Advice, squeezed into search syntax. Even so, personal advice is what people most often take to ChatGPT: a median of 49 percent.'
		},
		{
			q: 'disney plus hotstar',
			where: 'google',
			intent: 'Go to a site',
			note: 'Navigation is what search is for. About half of all Google queries simply name a destination.'
		},
		{
			q: 'can i eat pizza my cold cough is 70% gone',
			where: 'chatgpt',
			intent: 'Personal advice',
			note: 'A situation, told in full sentences. Prompts like this often address the model as “bhai” or “yaar”: brother, friend.'
		},
		{
			q: 'how to earn money online using a mobile phone in India',
			where: 'chatgpt',
			intent: 'Personal advice',
			note: 'Shown in translation. Searches are short and keyword-like; prompts are conversational, and often in Hinglish, a mix of Hindi and English.',
			tr: true
		}
	];
	let picks = $state<(Where | null)[]>(cards.map(() => null));
	const answered = $derived(picks.filter((p) => p !== null).length);
	const right = $derived(picks.filter((p, i) => p === cards[i].where).length);
	const label = { google: 'Google Search', chatgpt: 'ChatGPT' };
	function showAll() {
		picks = picks.map((p, i) => p ?? cards[i].where);
	}
</script>

<ol class="cards">
	{#each cards as c, i (c.q)}
		{@const p = picks[i]}
		<li class="card slip" class:done={p !== null}>
			{#if p === null}
				<p class="q">“{c.q}”</p>
				<p class="ui ask">Where was this typed?</p>
				<div class="btns">
					<button class="btn" onclick={() => (picks[i] = 'google')}>Google Search</button>
					<button class="btn" onclick={() => (picks[i] = 'chatgpt')}>ChatGPT</button>
				</div>
			{:else}
				<p class="ui verdict" class:ok={p === c.where} aria-live="polite">
					{p === c.where ? 'Yes,' : 'No,'}
					{label[c.where]}
				</p>
				{#if c.where === 'google'}
					<p class="searchbox"><span class="mag" aria-hidden="true"></span>{c.q}</p>
				{:else}
					<p class="bubble">{c.q}</p>
				{/if}
				<p class="ui intent"><span class="chip">{c.intent}</span></p>
				<p class="note-t">{c.note}</p>
			{/if}
		</li>
	{/each}
</ol>
<div class="score ui">
	{#if answered === cards.length}
		<p>
			<strong>{right} of {cards.length}.</strong> The pattern is easy to guess, and the people in the
			study followed it too.
		</p>
	{:else}
		<button class="linkish" onclick={showAll}>Skip the game and show every answer</button>
	{/if}
</div>
<p class="fig-note">
	Requests are rephrased versions published in the paper, so that no participant can be identified;
	none is anyone’s original text.
</p>

<style>
	.cards {
		list-style: none;
		margin: 0;
		padding: 0;
		display: grid;
		grid-template-columns: repeat(auto-fill, minmax(16.5rem, 1fr));
		gap: 1rem;
	}
	.slip {
		padding: 1rem 1.1rem 1rem;
		display: flex;
		flex-direction: column;
		min-height: 13rem;
	}
	.q {
		font-family: var(--f-body);
		font-size: 1.12rem;
		line-height: 1.45;
		margin: 0 0 auto;
		padding-bottom: 0.8rem;
	}
	.ask {
		font-size: 0.95rem;
		color: var(--ink-3);
		margin: 0 0 0.5rem;
	}
	.btns {
		display: flex;
		gap: 0.5rem;
		flex-wrap: wrap;
	}
	.btns .btn {
		flex: 1 1 auto;
		justify-content: center;
	}
	.verdict {
		margin: 0 0 0.6rem;
		font-weight: 700;
		font-size: 0.85rem;
		letter-spacing: 0.12em;
		text-transform: uppercase;
		color: var(--sindoor);
	}
	.verdict.ok {
		color: var(--mehendi);
	}
	.searchbox {
		margin: 0 0 0.6rem;
		padding: 0.45rem 0.9rem 0.35rem 2.2rem;
		border: 1px solid var(--rule);
		border-radius: 999px;
		background: #fff;
		font-family: var(--f-ui);
		font-size: 1.05rem;
		position: relative;
		box-shadow: 0 1px 3px rgb(0 0 0 / 0.08);
	}
	.mag {
		position: absolute;
		left: 0.85rem;
		top: 50%;
		width: 0.7rem;
		height: 0.7rem;
		border: 2px solid var(--ink-3);
		border-radius: 50%;
		transform: translateY(-60%);
	}
	.mag::after {
		content: '';
		position: absolute;
		width: 0.35rem;
		height: 2px;
		background: var(--ink-3);
		right: -0.32rem;
		bottom: -0.15rem;
		transform: rotate(45deg);
	}
	.bubble {
		margin: 0 0 0.6rem auto;
		max-width: 92%;
		padding: 0.55rem 0.85rem;
		border-radius: 1rem 1rem 0.2rem 1rem;
		background: color-mix(in oklab, var(--neel) 12%, #fff);
		border: 1px solid color-mix(in oklab, var(--neel) 30%, transparent);
		font-size: 1rem;
		line-height: 1.45;
	}
	.intent {
		margin: 0 0 0.5rem;
	}
	.note-t {
		margin: 0;
		font-size: 0.95rem;
		line-height: 1.5;
		color: var(--ink-2);
	}
	.score {
		margin-top: 1rem;
		font-size: 1.05rem;
	}
	.score p {
		margin: 0;
	}
	.linkish {
		background: none;
		border: 0;
		padding: 0;
		text-decoration: underline;
		text-decoration-color: var(--accent);
		text-underline-offset: 0.2em;
		cursor: pointer;
		font-weight: 600;
	}
</style>
