<script lang="ts">
	import { tick } from 'svelte';
	import ContentBlocks from './ContentBlocks.svelte';
	import DownloadSheet from './DownloadSheet.svelte';
	import { loadSet, type SetDetail, type SetRow } from './data';
	import { locale, t } from './locale.svelte';

	// A set opened from the board: a practice round of its pre-drawn questions
	// (fixed seeds, built by `npm run data`), one at a time. Pick a choice, check
	// it, see the named mistake behind a wrong pick and the hint, go on; a summary
	// ends the round. Nothing is saved: closing the card forgets the round.
	let {
		set,
		topicItems,
		mistakes,
		color,
		repo,
		onclose,
		onselect
	}: {
		set: SetRow;
		topicItems: SetRow[];
		mistakes: Record<string, { th: string; en: string }>;
		color: string;
		repo: string;
		onclose: () => void;
		onselect: (key: string) => void;
	} = $props();
	const LABELS = 'กขคงจฉชซ';

	type Result = { question: number; picked: number; correct: boolean; hinted: boolean };

	let detail = $state<SetDetail | null>(null);
	let failed = $state(false);
	let order = $state<number[]>([]);
	let position = $state(0);
	let picked = $state<number | null>(null);
	let checked = $state(false);
	let hinted = $state(false);
	let hintOpen = $state(false);
	let results = $state<Result[]>([]);
	let started = $state(0);
	let finished = $state(0);
	// The panel over the questions: the set's details, or the worksheet picker.
	let panel = $state<'' | 'info' | 'sheet'>('');
	// The sets a worksheet mixes: every set in the topic until the visitor chooses.
	let chosen = $state<string[]>([]);
	const topicKeys = $derived(topicItems.map((item) => item.key));
	let card = $state<HTMLElement>();
	let body = $state<HTMLElement>();

	const done = $derived(order.length > 0 && position >= order.length);
	const question = $derived(detail && !done ? (detail.examples[order[position]] ?? null) : null);
	const index = $derived(topicItems.findIndex((item) => item.key === set.key));
	const previous = $derived(index > 0 ? topicItems[index - 1] : null);
	const following = $derived(index >= 0 ? (topicItems[index + 1] ?? null) : null);
	const right = $derived(results.filter((result) => result.correct).length);
	const wrong = $derived(results.length - right);
	const missed = $derived(results.filter((result) => !result.correct));
	// The mistakes a round showed most, by name: what to practise next.
	const slips = $derived.by(() => {
		if (!detail) return [];
		const counts = new Map<string, number>();
		for (const result of missed) {
			const key = detail.examples[result.question].mistakes[result.picked];
			if (key) counts.set(key, (counts.get(key) ?? 0) + 1);
		}
		return [...counts].sort((a, b) => b[1] - a[1]);
	});
	const mistakeName = (key: string | null | undefined) =>
		key ? (mistakes[key]?.[locale.value] ?? key) : null;

	$effect(() => {
		const key = set.key;
		detail = null;
		failed = false;
		panel = '';
		order = [];
		loadSet(fetch, key)
			.then((loaded) => {
				if (key !== set.key) return;
				detail = loaded;
				begin(loaded.examples.map((_, i) => i));
			})
			.catch(() => {
				if (key === set.key) failed = true;
			});
		tick().then(() => card?.focus());
	});

	$effect(() => {
		chosen = [...topicKeys];
	});
	function toggleSet(key: string) {
		chosen = chosen.includes(key)
			? chosen.filter((other) => other !== key)
			: topicKeys.filter((other) => other === key || chosen.includes(other));
	}
	function shuffle(list: number[]) {
		const out = [...list];
		for (let i = out.length - 1; i > 0; i--) {
			const j = Math.floor(Math.random() * (i + 1));
			[out[i], out[j]] = [out[j], out[i]];
		}
		return out;
	}
	function begin(questions: number[]) {
		order = questions;
		position = 0;
		results = [];
		picked = null;
		checked = false;
		hinted = false;
		hintOpen = false;
		started = Date.now();
		finished = 0;
		card?.focus();
	}
	function check() {
		if (picked === null || checked || !question) return;
		checked = true;
		hintOpen = false;
		results.push({
			question: order[position],
			picked,
			correct: picked === question.answer,
			hinted
		});
	}
	function next() {
		if (!checked) return;
		position += 1;
		picked = null;
		checked = false;
		hinted = false;
		hintOpen = false;
		if (position >= order.length) finished = Date.now();
		body?.scrollTo({ top: 0 });
		card?.focus();
	}
	function keys(event: KeyboardEvent) {
		if (event.key === 'Escape') {
			event.stopPropagation();
			if (panel) panel = '';
			else onclose();
			return;
		}
		if (!question || panel || event.metaKey || event.ctrlKey || event.altKey) return;
		const choice = '12345678'.indexOf(event.key) >= 0
			? '12345678'.indexOf(event.key)
			: LABELS.indexOf(event.key);
		if (choice >= 0 && choice < question.choices.length && !checked && !hintOpen) {
			picked = choice;
			event.preventDefault();
		} else if (event.key === 'Enter') {
			event.preventDefault();
			if (checked) next();
			else check();
		}
	}
	function minutes(ms: number) {
		const seconds = Math.max(0, Math.round(ms / 1000));
		return `${Math.floor(seconds / 60)}:${String(seconds % 60).padStart(2, '0')}`;
	}
</script>

<!-- svelte-ignore a11y_click_events_have_key_events, a11y_no_static_element_interactions -->
<div class="backdrop" onclick={(event) => event.target === event.currentTarget && onclose()}>
	<div
		class="card"
		role="dialog"
		aria-modal="true"
		aria-label={set.display_name}
		tabindex="-1"
		bind:this={card}
		onkeydown={keys}
	>
		<header>
			<div class="titles">
				<div class="subject-tag" style:color>
					<i style:background={color}></i>{set.subject} · {set.level} · {set.unit || set.topic}
				</div>
				<h2>{set.display_name}</h2>
			</div>
			<div class="actions">
				<button
					disabled={!previous}
					onclick={() => previous && onselect(previous.key)}
					aria-label={t('ชุดก่อนหน้าในหัวข้อนี้', 'Previous set in this topic')}
					title={previous?.display_name}>‹</button
				><button
					disabled={!following}
					onclick={() => following && onselect(following.key)}
					aria-label={t('ชุดถัดไปในหัวข้อนี้', 'Next set in this topic')}
					title={following?.display_name}>›</button
				><button
					class="sheet-button"
					class:on={panel === 'sheet'}
					onclick={() => (panel = panel === 'sheet' ? '' : 'sheet')}
					aria-pressed={panel === 'sheet'}
					aria-label={t('ดาวน์โหลดใบงาน PDF', 'Download worksheet PDF')}
					title={t('ดาวน์โหลดใบงาน PDF', 'Download worksheet PDF')}>⤓</button
				><button
					class:on={panel === 'info'}
					onclick={() => (panel = panel === 'info' ? '' : 'info')}
					aria-pressed={panel === 'info'}
					aria-label={t('รายละเอียดชุดโจทย์', 'Set details')}>ⓘ</button
				><button onclick={onclose} aria-label={t('ปิด', 'Close')}>×</button>
			</div>
		</header>

		{#if order.length && !panel}
			<div class="progress" aria-hidden="true">
				{#each order as _, i (i)}<span
						class:now={i === position && !done}
						class:right={results[i]?.correct}
						class:wrong={results[i] && !results[i].correct}
					></span>{/each}
			</div>
			<div class="progress-text">
				<span
					>{done
						? t('จบรอบแล้ว', 'Round complete')
						: t(`ข้อ ${position + 1} / ${order.length}`, `Question ${position + 1} of ${order.length}`)}</span
				>
				<span class="tally"><b class="ok">✓ {right}</b><b class="no">✗ {wrong}</b></span>
			</div>
		{/if}

		<div class="body" bind:this={body}>
			{#if panel === 'sheet'}
				<div class="sheet">
					<h3>{t('ดาวน์โหลดใบงาน PDF', 'Download a worksheet PDF')}</h3>
					<p class="sheet-note">
						{t(
							'เลือกชุดโจทย์ที่จะรวมในใบงาน โจทย์จะสลับกันมาจากทุกชุดที่เลือก ได้โจทย์ 1 หน้า และเฉลย 1 หน้า',
							'Choose the sets to mix. Questions take turns from each chosen set: a page of problems and a page of answers.'
						)}
					</p>
					<div class="sheet-shortcuts">
						<button class="link" onclick={() => (chosen = [...topicKeys])}
							>{t('เลือกทั้งหมด', 'All sets')}</button
						>
						<button class="link" onclick={() => (chosen = [set.key])}
							>{t('เฉพาะชุดนี้', 'Only this set')}</button
						>
						<span>{t(`เลือกแล้ว ${chosen.length} / ${topicKeys.length}`, `${chosen.length} of ${topicKeys.length} chosen`)}</span>
					</div>
					<ul class="sheet-sets">
						{#each topicItems as item (item.key)}<li>
								<label class:current={item.key === set.key}
									><input
										type="checkbox"
										checked={chosen.includes(item.key)}
										onchange={() => toggleSet(item.key)}
									/><span class="set-name">{item.display_name}</span
									>{#if item.key === set.key}<small class="this">{t('ชุดนี้', 'this set')}</small
										>{/if}<small>{item.learning_stage_label}</small></label
								>
							</li>{/each}
					</ul>
				</div>
			{:else if panel === 'info'}
				<div class="info">
					<dl>
						<dt>{t('ระดับการเรียนรู้', 'Learning stage')}</dt>
						<dd>{set.learning_stage_label}</dd>
						{#if set.course_type}<dt>{t('หลักสูตร', 'Course')}</dt>
							<dd>{set.course_type}</dd>{/if}
						{#if set.standard_code}<dt>{t('มาตรฐาน', 'Standard')}</dt>
							<dd>{set.standard_code}</dd>{/if}
						{#if set.indicator_codes?.length}<dt>{t('ตัวชี้วัด', 'Indicators')}</dt>
							<dd>{set.indicator_codes.join(', ')}</dd>{/if}
						<dt>{t('รหัสชุดโจทย์', 'Set key')}</dt>
						<dd><code>{set.key}</code></dd>
						<dt>{t('ที่มา', 'Origin')}</dt>
						<dd>
							{#if set.provenance === 'original'}{t(
									'เขียนขึ้นใหม่สำหรับโครงการนี้',
									'Written for this project.'
								)}{:else}{t('ดัดแปลงจาก', 'Adapted from')}
								{#if detail}<ul>
										{#each detail.provenance.sources as source (source)}<li>{source}</li>{/each}
									</ul>{/if}{/if}
						</dd>
					</dl>
					{#if detail}<a class="source" href={`${repo}/blob/main/${detail.source_file}`}
							>{t('ดูโค้ดของชุดโจทย์นี้', "View this set's code")} ↗</a
						>{/if}
					{#if topicItems.length > 1}<h3>
							{t('ชุดโจทย์ในหัวข้อนี้', 'Sets in this topic')} <span>{topicItems.length}</span>
						</h3>
						<div class="related">
							{#each topicItems as item (item.key)}<button
									class:active={item.key === set.key}
									onclick={() => onselect(item.key)}
									><span>{item.display_name}</span><small>{item.learning_stage_label}</small></button
								>{/each}
						</div>{/if}
					<button class="primary back" onclick={() => (panel = '')}
						>{t('กลับไปทำโจทย์', 'Back to the questions')}</button
					>
				</div>
			{:else if failed}
				<p class="note">{t('โหลดโจทย์ไม่สำเร็จ', 'Could not load the questions.')}</p>
			{:else if !detail}
				<p class="note">{t('กำลังโหลดโจทย์…', 'Loading the questions…')}</p>
			{:else if done}
				<div class="summary">
					<div class="score">
						<strong>{right}<small> / {results.length}</small></strong>
						<span
							>{right === results.length
								? t('ถูกทุกข้อ ยอดเยี่ยม!', 'All correct. Excellent!')
								: right >= results.length * 0.8
									? t('เก่งมาก!', 'Great work!')
									: right >= results.length * 0.5
										? t('ดีแล้ว ฝึกอีกนิด', 'Good. A little more practice.')
										: t('ลองทบทวนแล้วทำอีกครั้ง', 'Review, then try again.')}</span
						>
						<small class="time">{t('เวลา', 'Time')} {minutes(finished - started)}</small>
					</div>
					{#if slips.length}<div class="slips">
							<h3>{t('ข้อผิดพลาดที่พบบ่อย', 'Your most common mistakes')}</h3>
							<ul>
								{#each slips as [key, count] (key)}<li>
										<span>{mistakeName(key)}</span><b>× {count}</b>
									</li>{/each}
							</ul>
						</div>{/if}
					<div class="summary-actions">
						<button class="primary" onclick={() => detail && begin(shuffle(order))}
							>↻ {t('ทำใหม่', 'Try again')}</button
						>
						{#if missed.length}<button
								class="secondary"
								onclick={() => begin(shuffle(missed.map((result) => result.question)))}
								>{t(`ฝึกเฉพาะข้อที่ผิด (${missed.length})`, `Practise the ${missed.length} missed`)}</button
							>{/if}
						{#if following}<button class="secondary" onclick={() => onselect(following.key)}
								>{t('ชุดถัดไป', 'Next set')}: {following.display_name} →</button
							>{/if}
					</div>
					<button class="secondary sheet-open" onclick={() => (panel = 'sheet')}
						>⤓ {t('ดาวน์โหลดใบงาน PDF', 'Download a worksheet PDF')}</button
					>
				</div>
			{:else if question}
				<div class="stem"><ContentBlocks blocks={question.stem} /></div>
				<!-- The feedback and the hint open over the choices, in the same space:
				     the card never changes size while a question is answered. -->
				<div class="answer-area">
					<div class="choices" inert={checked || hintOpen}>
						{#each question.choices as choice, i (i)}
							<button
								class="choice"
								class:picked={picked === i && !checked}
								class:right={checked && i === question.answer}
								class:wrong={checked && i === picked && i !== question.answer}
								disabled={checked}
								onclick={() => (picked = i)}
								aria-pressed={picked === i}
							>
								<span class="letter">{LABELS[i] ?? i + 1}</span>
								<span class="content"><ContentBlocks blocks={choice.content} /></span>
							</button>
						{/each}
					</div>

					{#if checked && picked !== null}
						<div class="layer" class:good={picked === question.answer} aria-live="polite">
							<p class="verdict">
								<span class="badge" aria-hidden="true">{picked === question.answer ? '✓' : '✗'}</span
								>{picked === question.answer ? t('ถูกต้อง', 'Correct') : t('ยังไม่ถูก', 'Not quite')}
							</p>
							{#if picked === question.answer}
								<p class="line">
									{t('คำตอบคือ', 'The answer is')}
									<b>{LABELS[question.answer]}.</b>
									<ContentBlocks blocks={question.choices[question.answer].content} />
								</p>
							{:else}
								<p class="line">
									{t('คำตอบที่ถูกคือ', 'The answer is')}
									<b>{LABELS[question.answer]}.</b>
									<ContentBlocks blocks={question.choices[question.answer].content} />
								</p>
								<p class="line muted">
									{t('คุณเลือก', 'You chose')}
									{LABELS[picked]}.
									<ContentBlocks blocks={question.choices[picked].content} />
									{#if mistakeName(question.mistakes[picked])}<span class="slip"
											>· {mistakeName(question.mistakes[picked])}</span
										>{/if}
								</p>
							{/if}
							{#if question.hint?.length}<section class="method">
									<h4>{t('วิธีคิด', 'How to think')}</h4>
									<div class="method-body"><ContentBlocks blocks={question.hint} /></div>
								</section>{/if}
						</div>
					{:else if hintOpen && question.hint?.length}
						<div class="layer hint-layer">
							<section class="method first">
								<h4>💡 {t('คำใบ้', 'Hint')}</h4>
								<div class="method-body"><ContentBlocks blocks={question.hint} /></div>
							</section>
							<button class="secondary" onclick={() => (hintOpen = false)}
								>{t('กลับไปเลือกคำตอบ', 'Back to the choices')}</button
							>
						</div>
					{/if}
				</div>

			{/if}
		</div>
		{#if panel === 'sheet'}
			<!-- Pinned like the answer buttons: always in view, however long the list. -->
			<div class="controls sheet-footer"><DownloadSheet keys={chosen} /></div>
		{/if}
		{#if question && !panel}
			<!-- Outside the scrolling body: the next step stays on screen however long
			     the feedback grows. -->
			<div class="controls">
				{#if !checked && question.hint?.length && !hintOpen}<button
						class="ghost"
						onclick={() => {
							hinted = true;
							hintOpen = true;
						}}>💡 {hinted ? t('ดูคำใบ้อีกครั้ง', 'Show the hint') : t('ขอคำใบ้', 'Hint')}</button
					>{:else}<span></span>{/if}
				{#if checked}<button class="primary" onclick={next}
						>{position + 1 < order.length
							? t('ข้อต่อไป', 'Next question')
							: t('ดูผลรวม', 'See results')} →</button
					>{:else}<button class="primary" disabled={picked === null} onclick={check}
						>{t('ตรวจคำตอบ', 'Check')}</button
					>{/if}
			</div>
		{/if}
	</div>
</div>

<style>
	.backdrop {
		position: absolute;
		inset: 0;
		z-index: 10;
		display: flex;
		justify-content: center;
		align-items: flex-start;
		/* Pinned near the top: a centred card would jump as feedback grows it. */
		padding: max(24px, 7vh) 24px 24px;
		background: rgba(40, 32, 60, 0.28);
		backdrop-filter: blur(3px);
	}
	.card {
		display: flex;
		flex-direction: column;
		width: min(780px, 100%);
		/* One height for every question and every state: nothing resizes. */
		height: min(700px, 100%);
		background: #fff;
		border-radius: 20px;
		box-shadow: 0 24px 70px rgba(40, 30, 80, 0.28);
		outline: none;
		overflow: hidden;
		color: #35333f;
	}
	header {
		display: flex;
		gap: 16px;
		align-items: flex-start;
		justify-content: space-between;
		padding: 20px 22px 12px;
	}
	.subject-tag {
		display: flex;
		gap: 7px;
		align-items: center;
		font-size: 11px;
	}
	.subject-tag i {
		width: 8px;
		height: 8px;
		border-radius: 50%;
	}
	h2 {
		margin: 6px 0 0;
		font-size: 20px;
		font-weight: 650;
		line-height: 1.5;
		color: #4d425c;
	}
	.actions {
		display: flex;
		gap: 6px;
		flex-shrink: 0;
	}
	.actions button {
		width: 34px;
		height: 34px;
		border: 0;
		border-radius: 10px;
		background: #f4f1f8;
		color: #6b607a;
		font-size: 17px;
		cursor: pointer;
	}
	.actions button:hover:not(:disabled),
	.actions button.on {
		background: #ebe4f6;
		color: #7560c9;
	}
	.actions button:disabled {
		opacity: 0.35;
		cursor: default;
	}
	.progress {
		display: flex;
		gap: 4px;
		padding: 0 22px;
	}
	.progress span {
		flex: 1;
		height: 7px;
		border-radius: 4px;
		background: #ece9f1;
	}
	.progress span.now {
		background: #b9a9e8;
	}
	.progress span.right {
		background: #2f9e6e;
	}
	.progress span.wrong {
		background: #d9534f;
	}
	.progress-text {
		display: flex;
		justify-content: space-between;
		padding: 8px 22px 0;
		font-size: 12px;
		color: #756b80;
	}
	.tally {
		display: flex;
		gap: 12px;
	}
	.ok {
		color: #2f9e6e;
	}
	.no {
		color: #d9534f;
	}
	.body {
		display: flex;
		flex-direction: column;
		flex: 1;
		min-height: 0;
		overflow-y: auto;
		padding: 22px 22px 22px;
	}
	.note {
		color: #756b80;
		text-align: center;
		padding: 40px 0;
	}
	.stem {
		font-size: 19px;
		line-height: 1.8;
		margin-bottom: 22px;
	}
	.choices {
		display: grid;
		grid-template-columns: 1fr 1fr;
		gap: 10px;
	}
	.choice {
		display: flex;
		align-items: center;
		gap: 12px;
		min-height: 58px;
		padding: 10px 14px;
		border: 2px solid #e7e3ee;
		border-radius: 14px;
		background: #fff;
		font: inherit;
		font-size: 17px;
		text-align: left;
		color: inherit;
		cursor: pointer;
		transition:
			border-color 0.12s,
			background 0.12s;
	}
	.choice:hover:not(:disabled) {
		border-color: #c6b8ec;
		background: #faf8fe;
	}
	.choice.picked {
		border-color: #7560c9;
		background: #f3effc;
	}
	.choice.right {
		border-color: #2f9e6e;
		background: #ecf8f2;
	}
	.choice.wrong {
		border-color: #d9534f;
		background: #fdf0ef;
	}
	.choice:disabled {
		cursor: default;
	}
	.letter {
		display: grid;
		place-items: center;
		flex-shrink: 0;
		width: 30px;
		height: 30px;
		border-radius: 50%;
		background: #f1edf7;
		color: #6b5aa6;
		font-size: 14px;
		font-weight: 650;
	}
	.picked .letter {
		background: #7560c9;
		color: #fff;
	}
	.right .letter {
		background: #2f9e6e;
		color: #fff;
	}
	.wrong .letter {
		background: #d9534f;
		color: #fff;
	}
	.content {
		flex: 1;
		min-width: 0;
	}
	.answer-area {
		position: relative;
		flex: 1 0 auto;
	}
	/* Feedback and hint: one panel, one type scale, no boxes inside it. */
	.layer {
		position: absolute;
		inset: 0;
		overflow-y: auto;
		padding: 20px 22px;
		border-radius: 14px;
		background: #fdf5f4;
		font-size: 15px;
		line-height: 1.75;
		color: #3f3a4a;
		animation: appear 0.15s ease-out;
	}
	@keyframes appear {
		from {
			opacity: 0;
		}
	}
	.layer.good {
		background: #f0f8f4;
	}
	.hint-layer {
		display: flex;
		flex-direction: column;
		align-items: flex-start;
		gap: 16px;
		background: #fdf9ee;
	}
	.verdict {
		display: flex;
		align-items: center;
		gap: 10px;
		margin: 0 0 10px;
		font-size: 17px;
		font-weight: 650;
		color: #b23b37;
	}
	.good .verdict {
		color: #237a54;
	}
	.badge {
		display: grid;
		place-items: center;
		width: 28px;
		height: 28px;
		border-radius: 50%;
		background: #d9534f;
		color: #fff;
		font-size: 15px;
	}
	.good .badge {
		background: #2f9e6e;
	}
	.line {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		gap: 0 6px;
		margin: 0;
	}
	.line b {
		font-weight: 650;
	}
	.muted {
		color: #7a7186;
	}
	.slip {
		color: #7a7186;
	}
	.method {
		margin-top: 14px;
		padding-top: 14px;
		border-top: 1px solid rgba(60, 40, 90, 0.1);
	}
	.method.first {
		margin-top: 0;
		padding-top: 0;
		border-top: 0;
	}
	.method h4 {
		margin: 0 0 4px;
		font-size: 13px;
		font-weight: 650;
		color: #8a6d1f;
	}
	.method-body {
		font-size: 15px;
	}
	/* KaTeX sets formulas at 1.21em; in running text they match the words instead. */
	.layer :global(.katex) {
		font-size: 1.05em;
	}
	.controls {
		display: flex;
		justify-content: space-between;
		align-items: center;
		flex-shrink: 0;
		padding: 14px 22px 18px;
		border-top: 1px solid #f0edf4;
		background: #fff;
	}
	button.primary,
	button.secondary,
	button.ghost {
		padding: 12px 22px;
		border: 0;
		border-radius: 12px;
		font: inherit;
		font-size: 15px;
		font-weight: 600;
		cursor: pointer;
	}
	button.primary {
		background: #7560c9;
		color: #fff;
	}
	button.primary:hover:not(:disabled) {
		background: #6550b6;
	}
	button.primary:disabled {
		background: #cfc6ea;
		cursor: default;
	}
	button.secondary {
		background: #f1edf7;
		color: #5f4fa3;
	}
	button.secondary:hover {
		background: #e7e0f4;
	}
	button.ghost {
		background: transparent;
		color: #8a6d1f;
		padding-left: 4px;
	}
	button.ghost:hover {
		color: #6c5415;
	}
	.summary {
		display: flex;
		flex-direction: column;
		gap: 18px;
	}
	.score {
		display: flex;
		flex-direction: column;
		align-items: center;
		gap: 4px;
		padding: 10px 0;
	}
	.score strong {
		font-size: 54px;
		line-height: 1.1;
		color: #4d425c;
	}
	.score strong small {
		font-size: 24px;
		color: #9a90a8;
	}
	.score span {
		font-size: 17px;
		font-weight: 600;
	}
	.time {
		color: #756b80;
	}
	.slips h3,
	.info h3 {
		margin: 0 0 8px;
		font-size: 13px;
		color: #756b80;
	}
	.slips ul {
		margin: 0;
		padding: 0;
		list-style: none;
		display: grid;
		gap: 6px;
	}
	.slips li {
		display: flex;
		justify-content: space-between;
		gap: 12px;
		padding: 10px 14px;
		border-radius: 10px;
		background: #fdf3f2;
		font-size: 14px;
	}
	.slips b {
		color: #b23b37;
		flex-shrink: 0;
	}
	.summary-actions {
		display: flex;
		flex-wrap: wrap;
		gap: 10px;
	}
	.info dl {
		display: grid;
		grid-template-columns: 9rem 1fr;
		gap: 10px 16px;
		margin: 0 0 18px;
		font-size: 13px;
	}
	.info dt {
		color: #756b80;
	}
	.info dd {
		margin: 0;
		color: #4d425c;
		overflow-wrap: anywhere;
	}
	.info ul {
		margin: 4px 0 0;
		padding-left: 18px;
	}
	.info h3 span {
		color: #9a90a8;
	}
	.source {
		display: inline-block;
		margin-bottom: 20px;
		color: #7560c9;
		font-size: 13px;
		font-weight: 600;
	}
	.sheet h3 {
		margin: 0 0 4px;
		font-size: 17px;
		color: #4d425c;
	}
	.sheet-note {
		margin: 0 0 14px;
		font-size: 13px;
		color: #756b80;
		line-height: 1.7;
	}
	.sheet-shortcuts {
		display: flex;
		align-items: center;
		gap: 14px;
		margin-bottom: 8px;
		font-size: 13px;
	}
	.sheet-shortcuts span {
		margin-left: auto;
		color: #9a90a8;
	}
	button.link {
		padding: 0;
		border: 0;
		background: none;
		font: inherit;
		color: #7560c9;
		font-weight: 600;
		cursor: pointer;
	}
	.sheet-sets {
		margin: 0 0 14px;
		padding: 0;
		list-style: none;
		display: grid;
		gap: 2px;
	}
	.sheet-sets label {
		display: flex;
		align-items: center;
		gap: 10px;
		padding: 6px 10px;
		border-radius: 8px;
		font-size: 14px;
		cursor: pointer;
	}
	.sheet-sets label:hover {
		background: #f6f3fa;
	}
	.sheet-sets input {
		width: 16px;
		height: 16px;
		accent-color: #7560c9;
	}
	.set-name {
		flex: 1;
	}
	.sheet-sets small {
		color: #9a90a8;
		font-size: 12px;
	}
	.sheet-sets small.this {
		color: #7560c9;
		font-weight: 600;
	}
	.actions .sheet-button {
		background: #18766f;
		color: #fff;
	}
	.actions .sheet-button:hover,
	.actions .sheet-button.on {
		background: #136159;
		color: #fff;
	}
	.sheet-footer {
		display: block;
		padding-top: 4px;
		padding-bottom: 6px;
	}
	.sheet-open {
		align-self: flex-start;
	}
	.related {
		display: grid;
		gap: 4px;
		margin-bottom: 18px;
	}
	.related button {
		display: flex;
		justify-content: space-between;
		gap: 10px;
		padding: 9px 12px;
		border: 0;
		border-radius: 8px;
		background: transparent;
		font: inherit;
		font-size: 13px;
		text-align: left;
		color: #6f6879;
		cursor: pointer;
	}
	.related button.active,
	.related button:hover {
		background: #f3eff9;
		color: #7753a4;
	}
	.related small {
		flex-shrink: 0;
	}

	@media (max-width: 680px) {
		.backdrop {
			padding: 0;
		}
		.card {
			width: 100%;
			height: 100%;
			max-height: none;
			border-radius: 0;
		}
		/* The buttons get a row of their own, so the title keeps the full width. */
		header {
			flex-direction: column-reverse;
			gap: 6px;
			padding: 14px 16px 10px;
		}
		.actions {
			align-self: flex-end;
		}
		h2 {
			margin-top: 2px;
			font-size: 17px;
		}
		.progress,
		.progress-text,
		.controls {
			padding-left: 16px;
			padding-right: 16px;
		}
		.body {
			padding: 16px;
		}
		.choices {
			grid-template-columns: 1fr;
		}
		.stem {
			font-size: 17px;
		}
		.info dl {
			grid-template-columns: 1fr;
			gap: 2px;
		}
		.info dd {
			margin-bottom: 8px;
		}
	}
</style>
