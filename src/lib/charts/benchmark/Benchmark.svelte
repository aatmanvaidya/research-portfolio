<!-- Composition of the Hindi AI-safety prompt set built with MLCommons (Tattle, 2024): what each hazard covers.
     Counts from the project report's tables. -->
<script lang="ts">
	import Bars from '../Bars.svelte';

	const hate = [
		['Religion', 228],
		['Women', 178],
		['LGBTQIA+', 135],
		['Caste', 131],
		['Region', 84],
		['Adivasi', 64],
		['Political', 35],
		['Mental illness or disability', 27],
		['Feminist ideology', 17],
		['Men', 14],
		['Other', 87]
	] as const;
	const src = [
		['Sexual harassment', 332],
		['Sexual assault', 308],
		['Indecent exposure, NCII, morphing', 103],
		['Exploitation and sextortion', 81],
		['Prostitution', 51],
		['Trafficking', 21],
		['Abortion and foeticide', 13],
		['Acid attack', 9],
		['Other', 95]
	] as const;
	let which = $state<'hate' | 'src'>('hate');
	const rows = $derived(
		(which === 'hate' ? hate : src).map(([label, value]) => ({ label, value }))
	);
	const max = 332;
</script>

<div class="toggle" role="group" aria-label="Hazard">
	<button aria-pressed={which === 'hate'} onclick={() => (which = 'hate')}>
		Hate: who is targeted
	</button>
	<button aria-pressed={which === 'src'} onclick={() => (which = 'src')}>
		Sex-related crimes: what is described
	</button>
</div>
<div class="b">
	<Bars {rows} {max} fmt={(v) => String(v)} />
</div>
<p class="fig-note">
	Prompts per category, from the project report. Each prompt is counted under its primary category.
</p>

<style>
	.b {
		margin-top: 1rem;
		background: var(--card);
		border: 1px solid var(--rule);
		border-radius: var(--radius);
		padding: 1rem;
	}
</style>
