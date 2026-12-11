<!-- A brand mark (GitHub, Google Scholar, arXiv) at text size, from Simple Icons. -->
<script lang="ts">
	import { brands, type Brand } from '#lib/brands.ts';

	let { name }: { name: Brand } = $props();
</script>

<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
	<path d={brands[name].path} fill="currentColor" />
</svg>
