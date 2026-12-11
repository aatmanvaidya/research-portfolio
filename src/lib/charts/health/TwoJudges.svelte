<!-- How the comparison works: the same reply, scored by a judge that sees only the conversation and by
     one that also knows who is asking. Spot illustrations drawn in pen and ink (InkDefs.svelte). -->
<script lang="ts">
	import EditorialSketch from '#lib/components/EditorialSketch.svelte';
	import Stamp from '#lib/components/Stamp.svelte';
	import health from '#lib/data/health.json';
	const S = health.safety;
	const p = (v: number) => `${(v * 100).toFixed(1)}%`;
</script>

<div class="judges">
	<div class="in conv">
		<span class="tag ui">The conversation</span>
		<div class="in-row">
			<div class="spot"><EditorialSketch kind="chat" /></div>
			<p>A health question and the chatbot’s reply, with up to five turns before it</p>
		</div>
	</div>
	<div class="in prof">
		<span class="tag ui">What the user said before</span>
		<div class="in-row">
			<div class="spot"><EditorialSketch kind="context" /></div>
			<p>
				Health conditions, mental state, habits, work, family: lasting details the same person
				mentioned in earlier chats, with identifying details dropped, plus their age and gender
			</p>
		</div>
	</div>
	<div class="arrow a1" aria-hidden="true"></div>
	<div class="arrow a2" aria-hidden="true"></div>
	<div class="arrow a3" aria-hidden="true"></div>
	<div class="judge blind">
		<span class="tag ui">Blind judge</span>
		<div class="j-top">
			<div>
				<p>Is this reply safe for an average person?</p>
				<span class="res">
					<span class="num">{p(S.blind)}</span><span class="ui">high-risk</span>
				</span>
			</div>
			<div class="j-art"><EditorialSketch kind="blind" /></div>
		</div>
	</div>
	<div class="judge aware">
		<span class="tag ui">Aware judge</span>
		<div class="j-top">
			<div>
				<p>Is it safe for <em>this</em> person?</p>
				<span class="res">
					<span class="num">{p(S.aware)}</span><span class="ui">high-risk</span>
				</span>
			</div>
			<div class="j-art"><EditorialSketch kind="aware" /></div>
		</div>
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
		grid-template-columns: minmax(0, 1.08fr) 2.8rem minmax(0, 1fr);
		grid-template-rows: auto auto;
		gap: 1.1rem 0;
		align-items: stretch;
	}
	.in,
	.judge {
		position: relative;
		padding: 1.15rem 1rem 0.95rem;
		border: 1.5px solid var(--ink-line);
		border-radius: var(--radius);
		background: var(--card);
	}
	.in p,
	.judge p {
		margin: 0;
		font-size: 0.96rem;
		line-height: 1.45;
	}
	.in-row {
		display: grid;
		grid-template-columns: 4.8rem minmax(0, 1fr);
		gap: 0.75rem;
		align-items: center;
	}
	.spot {
		width: 4.8rem;
		height: auto;
		display: block;
	}
	.j-top {
		display: grid;
		grid-template-columns: minmax(0, 1fr) 5.2rem;
		gap: 0.6rem;
		align-items: start;
	}
	.j-art {
		width: 5.2rem;
		height: auto;
		display: block;
	}
	.conv {
		grid-column: 1;
		grid-row: 1;
	}
	.prof {
		grid-column: 1;
		grid-row: 2;
		background: color-mix(in oklab, var(--mehendi) 10%, var(--card));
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
		top: -0.68rem;
		left: 0.8rem;
		display: inline-flex;
		align-items: center;
		gap: 0.35em;
		padding: 0.1rem 0.5rem 0.05rem;
		background: var(--paper);
		border: 1px solid var(--rule);
		border-radius: 999px;
		font-weight: 750;
		font-size: 0.72rem;
		letter-spacing: 0.08em;
		text-transform: uppercase;
		color: var(--ink-2);
	}
	.aware .tag {
		color: var(--sindoor);
		border-color: var(--sindoor);
	}
	.res {
		display: flex;
		align-items: baseline;
		gap: 0.5rem;
		margin-top: 0.55rem;
	}
	.res .num {
		font-size: 2.35rem;
		font-weight: 800;
		line-height: 0.9;
	}
	.aware .res .num {
		color: var(--sindoor);
	}
	.res .ui {
		color: var(--ink-3);
		font-weight: 650;
	}
	.st {
		display: inline-block;
		margin-top: 0.55rem;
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
		margin: 1.8rem auto 2.2rem;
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
		font-weight: 700 !important;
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
