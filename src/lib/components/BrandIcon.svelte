<!-- A brand mark at text size, from Simple Icons. In the text colour, or with `tint` in the brand's own. -->
<script lang="ts">
	import { brands, type Brand } from '#lib/brands.ts';

	let { name, tint = false }: { name: Brand; tint?: boolean } = $props();
</script>

<svg class="icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false">
	<path d={brands[name].path} fill={tint ? brands[name].color : 'currentColor'} />
</svg>
