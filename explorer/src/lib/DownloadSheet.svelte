<script lang="ts">
	import { base } from '$app/paths';
	import { onMount } from 'svelte';
	import { t } from './locale.svelte';

	// One click, one PDF: a page of freshly drawn problems from this set and a
	// page of answers, made by the sheets server (otk.tools.explorer_pdf). The
	// server allows each visitor one sheet every 30 seconds, for every set, so the
	// wait is kept here across sets and reloads and the button counts it down.
	// `compact`: one icon button for a header, the wait shown as seconds left.
	let { setKey, compact = false }: { setKey: string; compact?: boolean } = $props();
	const COOLDOWN_MS = 30_000;
	const STORE = 'otk-explorer-sheet-wait-until';

	let waitUntil = $state(0);
	let now = $state(Date.now());
	let busy = $state(false);
	let failed = $state(false);
	let left = $derived(Math.max(0, Math.ceil((waitUntil - now) / 1000)));

	onMount(() => {
		try {
			waitUntil = Number(localStorage.getItem(STORE)) || 0;
		} catch {
			// Blocked storage: the wait just is not remembered across reloads.
		}
		const timer = setInterval(() => (now = Date.now()), 500);
		return () => clearInterval(timer);
	});

	function hold(ms: number) {
		waitUntil = Date.now() + ms;
		now = Date.now();
		try {
			localStorage.setItem(STORE, String(waitUntil));
		} catch {
			// As above.
		}
	}

	async function download() {
		if (busy || left > 0) return;
		busy = true;
		failed = false;
		try {
			const response = await fetch(`${base}/api/sheet?key=${encodeURIComponent(setKey)}`);
			if (response.status === 429) {
				hold((Number(response.headers.get('Retry-After')) || 30) * 1000);
				return;
			}
			if (!response.ok) throw new Error(`sheet ${response.status}`);
			const url = URL.createObjectURL(await response.blob());
			const link = document.createElement('a');
			link.href = url;
			link.download = `otk-${setKey}.pdf`;
			document.body.append(link);
			link.click();
			link.remove();
			setTimeout(() => URL.revokeObjectURL(url), 10_000);
			hold(COOLDOWN_MS);
		} catch {
			failed = true;
		} finally {
			busy = false;
		}
	}
</script>

{#if compact}<button
		class="compact"
		class:failed
		onclick={download}
		disabled={busy || left > 0}
		aria-label={t('ดาวน์โหลดใบงาน PDF', 'Download worksheet PDF')}
		title={failed
			? t('สร้าง PDF ไม่สำเร็จ ลองใหม่อีกครั้ง', 'Could not make the PDF. Please try again.')
			: left > 0
				? t(`ดาวน์โหลดได้อีกครั้งใน ${left} วินาที`, `Download again in ${left}s`)
				: t('ดาวน์โหลดใบงาน PDF (โจทย์ 1 หน้า และเฉลย 1 หน้า)', 'Download worksheet PDF (a page of problems and a page of answers)')}
		>{#if busy}<span class="spin" aria-hidden="true">◌</span>{:else if failed}<span
				aria-hidden="true">!</span
			>{:else if left > 0}<small>{left}</small
			>{:else}<span aria-hidden="true">⤓</span>{/if}</button
	>{:else}<div class="download">
	<button onclick={download} disabled={busy || left > 0} aria-live="polite">
		<span class="icon" aria-hidden="true">⤓</span>
		<span class="label"
			>{#if busy}{t('กำลังสร้าง PDF…', 'Making the PDF…')}{:else if left > 0}{t(
					`ดาวน์โหลดได้อีกครั้งใน ${left} วินาที`,
					`Download again in ${left}s`
				)}{:else}{t('ดาวน์โหลดใบงาน PDF', 'Download worksheet PDF')}{/if}</span
		>
	</button>
	<p class="note">
		{#if failed}{t(
				'สร้าง PDF ไม่สำเร็จ ลองใหม่อีกครั้ง',
				'Could not make the PDF. Please try again.'
			)}{:else}{t(
				'โจทย์ชุดใหม่ 1 หน้า และเฉลย 1 หน้า ทุกครั้งที่กด',
				'A new page of problems and a page of answers each time'
			)}{/if}
	</p>
</div>{/if}

<style>
	.compact {
		display: grid;
		place-items: center;
		width: 34px;
		height: 34px;
		padding: 0;
		border: 0;
		border-radius: 10px;
		background: #18766f;
		color: #fff;
		font-size: 17px;
		cursor: pointer;
	}
	.compact.failed {
		background: #c94a45;
		font-weight: 700;
	}
	.compact:hover:not(:disabled) {
		background: #136159;
	}
	.compact:disabled {
		background: #8aa9a6;
		cursor: default;
	}
	.compact small {
		font-size: 12px;
		font-weight: 600;
	}
	.spin {
		display: inline-block;
		animation: spin 1s linear infinite;
	}
	@keyframes spin {
		to {
			transform: rotate(360deg);
		}
	}
	.download {
		margin: 10px 0 14px;
	}
	button {
		display: flex;
		align-items: center;
		gap: 10px;
		width: 100%;
		padding: 11px 15px;
		background: #18766f;
		color: white;
		border: 0;
		border-radius: 10px;
		font: inherit;
		font-size: 13px;
		font-weight: 600;
		cursor: pointer;
	}
	button:hover:not(:disabled) {
		background: #136159;
	}
	button:disabled {
		background: #8aa9a6;
		cursor: default;
	}
	.icon {
		font-size: 16px;
		line-height: 1;
	}
	.note {
		margin: 6px 2px 0;
		font-size: 11px;
		color: #6b6b7b;
	}
</style>
