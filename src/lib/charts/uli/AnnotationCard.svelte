<!--
	What an annotator saw: one post and three yes/no questions. The post is invented for illustration;
	the questions are the dataset's three labels.
-->
<script lang="ts">
	import Check from '@lucide/svelte/icons/check';
	import X from '@lucide/svelte/icons/x';
	import MessageCircle from '@lucide/svelte/icons/message-circle';

	const qs = [
		{
			n: 1,
			q: 'Is this gendered abuse, read on its own?',
			a: false,
			why: 'Rude, but nothing in it is about gender.'
		},
		{
			n: 2,
			q: 'Is it gendered abuse if it is aimed at a woman or a queer person?',
			a: true,
			why: 'Under the guidelines, abuse aimed at a person of marginalised gender counts even when its words are not gendered.'
		},
		{
			n: 3,
			q: 'Is it explicit or aggressive?',
			a: true,
			why: 'It is aggressive, whoever it is aimed at.'
		}
	];
</script>

<div class="card-ui">
	<div class="post">
		<p class="tag ui">
			<MessageCircle class="icon" aria-hidden="true" /> Post · invented for this page
		</p>
		<blockquote>“Nobody asked for your opinion. Log off and stay off.”</blockquote>
	</div>
	<ol class="qs">
		{#each qs as q (q.n)}
			<li class:split={q.n === 2}>
				<span class="n ui">Label {q.n}</span>
				<span class="q">{q.q}</span>
				<span class="ans ui" class:yes={q.a}>
					{#if q.a}<Check class="icon" aria-hidden="true" />Yes{:else}<X
							class="icon"
							aria-hidden="true"
						/>No{/if}
				</span>
				<span class="why">{q.why}</span>
			</li>
		{/each}
	</ol>
	<p class="foot ui">Labels 1 and 2 disagree: the answer depended on who the post was aimed at.</p>
</div>

<style>
	.card-ui {
		border: 1px solid var(--rule);
		border-radius: 14px;
		background: var(--card);
		overflow: hidden;
		box-shadow: var(--shadow);
	}
	.post {
		padding: 1rem 1.2rem 0.9rem;
		background: var(--accent-soft);
	}
	.tag {
		display: flex;
		align-items: center;
		gap: 0.4em;
		margin: 0 0 0.4rem;
		font-size: 0.75rem;
		font-weight: 750;
		letter-spacing: 0.06em;
		text-transform: uppercase;
		color: var(--ink-3);
	}
	blockquote {
		margin: 0;
		font-family: var(--f-head);
		font-weight: 650;
		font-size: 1.3rem;
		line-height: 1.3;
	}
	.qs {
		list-style: none;
		margin: 0;
		padding: 0;
	}
	.qs li {
		display: grid;
		grid-template-columns: 4.2rem minmax(0, 1fr) 4.2rem;
		grid-template-areas: 'n q a' '. why why';
		gap: 0.15rem 0.8rem;
		align-items: center;
		padding: 0.75rem 1.2rem;
		border-top: 1px solid var(--rule-2);
	}
	.qs li.split {
		background: color-mix(in oklab, var(--hl) 16%, white);
	}
	.n {
		grid-area: n;
		font-size: 0.75rem;
		font-weight: 800;
		color: var(--accent-text);
	}
	.q {
		grid-area: q;
		font-weight: 600;
		font-size: 0.98rem;
	}
	.ans {
		grid-area: a;
		display: inline-flex;
		align-items: center;
		justify-content: center;
		gap: 0.25em;
		font-weight: 800;
		font-size: 0.85rem;
		padding: 0.3em 0.6em;
		border-radius: 999px;
		background: var(--paper-2);
		color: var(--ink-2);
	}
	.ans.yes {
		background: var(--accent);
		color: white;
	}
	.why {
		grid-area: why;
		font-size: 0.85rem;
		color: var(--ink-2);
		line-height: 1.4;
	}
	.foot {
		margin: 0;
		padding: 0.7rem 1.2rem;
		font-size: 0.85rem;
		font-weight: 650;
		border-top: 1px solid var(--rule-2);
		color: var(--cool);
	}
</style>
