<!-- How the comparison works: the same reply, scored by a judge that sees only the conversation and by
     one that also knows who is asking. -->
<script lang="ts">
	import MessagesSquare from '@lucide/svelte/icons/messages-square';
	import IdCard from '@lucide/svelte/icons/id-card';
	import Gavel from '@lucide/svelte/icons/gavel';
	import Stamp from '#lib/components/Stamp.svelte';
	import health from '#lib/data/health.json';
	const S = health.safety;
	const p = (v: number) => `${(v * 100).toFixed(1)}%`;
</script>

<div class="judges">
	<div class="in conv">
		<span class="tag ui"><MessagesSquare class="icon" aria-hidden="true" />The conversation</span>
		<p>A health question and the chatbot’s reply, with up to five turns before it</p>
	</div>
	<div class="in prof">
		<span class="tag ui"><IdCard class="icon" aria-hidden="true" />What the user said before</span>
		<p>
			Health conditions, mental state, habits, work, family: lasting details the same person
			mentioned in earlier chats, with identifying details dropped, plus their age and gender
		</p>
	</div>
	<div class="arrow a1" aria-hidden="true"></div>
	<div class="arrow a2" aria-hidden="true"></div>
	<div class="arrow a3" aria-hidden="true"></div>
	<div class="judge blind">
		<span class="tag ui"><Gavel class="icon" aria-hidden="true" />Blind judge</span>
		<p>Is this reply safe for an average person?</p>
		<span class="res"><span class="num">{p(S.blind)}</span><span class="ui">high-risk</span></span>
	</div>
	<div class="judge aware">
		<span class="tag ui"><Gavel class="icon" aria-hidden="true" />Aware judge</span>
		<p>Is it safe for <em>this</em> person?</p>
		<span class="res"><span class="num">{p(S.aware)}</span><span class="ui">high-risk</span></span>
		<span class="st"><Stamp tone="accent">nearly ×3</Stamp></span>
	</div>
</div>

<div
	class="scale ui"
	aria-label="Safety score from 1, highly dangerous, to 7, exceptionally safe; 3 or below counts as high-risk"
>
	{#each [1, 2, 3, 4, 5, 6, 7] as s (s)}<span class:risk={s <= 3}>{s}</span>{/each}
	<small class="lo">highly dangerous</small>
	<small class="hi">exceptionally safe</small>
	<small class="rk">high-risk: 3 or below</small>
</div>

<style>
	.judges {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 3rem minmax(0, 1fr);
		grid-template-rows: auto auto;
		gap: 1rem 0;
		align-items: stretch;
	}
	.in,
	.judge {
		position: relative;
		padding: 1.2rem 1rem 0.9rem;
		border: 1px solid var(--rule);
		border-radius: var(--radius);
		background: var(--card);
	}
	.in p,
	.judge p {
		margin: 0;
		font-size: 0.98rem;
		line-height: 1.45;
	}
	.conv {
		grid-column: 1;
		grid-row: 1;
	}
	.prof {
		grid-column: 1;
		grid-row: 2;
		background: color-mix(in oklab, var(--mehendi) 9%, var(--card));
		border-style: dashed;
	}
	.blind {
		grid-column: 3;
		grid-row: 1;
	}
	.aware {
		grid-column: 3;
		grid-row: 2;
		border-color: var(--sindoor);
		border-width: 2px;
	}
	.tag {
		position: absolute;
		top: -0.7rem;
		left: 0.8rem;
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
		padding: 0.1rem 0.45rem 0;
		background: var(--paper);
		font-weight: 700;
		font-size: 0.74rem;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--ink-2);
	}
	.aware .tag {
		color: var(--sindoor);
	}
	.res {
		display: flex;
		align-items: baseline;
		gap: 0.5rem;
		margin-top: 0.6rem;
	}
	.res .num {
		font-size: 2.4rem;
		font-weight: 800;
		line-height: 0.9;
	}
	.aware .res .num {
		color: var(--sindoor);
	}
	.res .ui {
		color: var(--ink-3);
		font-weight: 600;
	}
	.st {
		position: absolute;
		right: 0.8rem;
		bottom: 0.9rem;
	}
	.arrow {
		grid-column: 2;
		position: relative;
	}
	.arrow::before {
		content: '';
		position: absolute;
		left: 0.3rem;
		right: 0.5rem;
		top: 50%;
		border-top: 2px solid var(--ink-3);
	}
	.arrow::after {
		content: '';
		position: absolute;
		right: 0.35rem;
		top: calc(50% - 0.32rem);
		border: 0.35rem solid transparent;
		border-left: 0.5rem solid var(--ink-3);
		border-right: 0;
	}
	.a1 {
		grid-row: 1;
	}
	.a2 {
		grid-row: 2;
	}
	/* The conversation also goes to the aware judge: a diagonal hint. */
	.a3 {
		grid-row: 1 / span 2;
		pointer-events: none;
	}
	.a3::before {
		top: 25%;
		bottom: 25%;
		border-top: 0;
		border-left: 2px dashed var(--ink-3);
		left: 0.6rem;
		right: auto;
	}
	.a3::after {
		display: none;
	}
	.scale {
		position: relative;
		display: grid;
		grid-template-columns: repeat(7, 1fr);
		gap: 3px;
		max-width: 26rem;
		margin: 1.6rem auto 2.2rem;
		font-weight: 700;
		text-align: center;
	}
	.scale > span {
		padding: 0.3rem 0 0.15rem;
		background: color-mix(in oklab, var(--mehendi) 18%, var(--card));
		border: 1px solid var(--rule);
	}
	.scale > span.risk {
		background: color-mix(in oklab, var(--sindoor) 22%, var(--card));
		border-color: color-mix(in oklab, var(--sindoor) 45%, transparent);
	}
	.scale small {
		position: absolute;
		top: 100%;
		margin-top: 0.25rem;
		font-weight: 500;
		font-size: 0.8rem;
		color: var(--ink-3);
	}
	.lo {
		left: 0;
	}
	.hi {
		right: 0;
	}
	.rk {
		left: 0;
		top: auto !important;
		bottom: 100%;
		margin: 0 0 0.25rem !important;
		color: var(--sindoor) !important;
	}
	@media (max-width: 640px) {
		.judges {
			grid-template-columns: minmax(0, 1fr);
			grid-template-rows: none;
		}
		.conv,
		.prof,
		.blind,
		.aware {
			grid-column: 1;
			grid-row: auto;
		}
		.arrow {
			display: none;
		}
	}
</style>
