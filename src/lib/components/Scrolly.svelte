<!--
	Sticky-graphic scrollytelling. Children are the steps; `value` is the index of the step crossing
	the middle of the viewport (or undefined before the first one).
-->
<script lang="ts">
	import type { Snippet } from 'svelte';

	let { value = $bindable(), children }: { value?: number; children: Snippet } = $props();
	let el: HTMLElement;

	$effect(() => {
		const steps = Array.from(el.children) as HTMLElement[];
		let current: number | undefined;
		const set = (i: number | undefined) => {
			current = i;
			value = i;
			steps.forEach((s, j) => s.classList.toggle('active', j === i));
		};
		const io = new IntersectionObserver(
			(entries) => {
				for (const e of entries) {
					const i = steps.indexOf(e.target as HTMLElement);
					if (e.isIntersecting) set(i);
					else if (i === 0 && current === 0 && e.boundingClientRect.top > 0) set(undefined);
				}
			},
			{ rootMargin: '-48% 0px -48% 0px' }
		);
		steps.forEach((s) => io.observe(s));
		return () => io.disconnect();
	});
</script>

<div class="scrolly-steps" bind:this={el}>
	{@render children()}
</div>
