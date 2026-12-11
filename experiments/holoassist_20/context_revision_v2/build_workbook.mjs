import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '../../..');
const scratch = '/tmp/holoassist-context-v2-workbook-20261106';
const dependencyRoot = '/Users/abhishekpandir/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules';
await fs.mkdir(scratch, { recursive: true });
try { await fs.symlink(dependencyRoot, path.join(scratch, 'node_modules')); }
catch (e) { if (e.code !== 'EEXIST') throw e; }
const require = createRequire(path.join(scratch, 'entry.cjs'));
const { Workbook, SpreadsheetFile } = await import(pathToFileURL(require.resolve('@oai/artifact-tool')).href);
const doc = JSON.parse(await fs.readFile(path.join(here, 'annotations.json'), 'utf8'));
const reference = JSON.parse(await fs.readFile(path.join(here, 'reference_review.json'), 'utf8'));
const output = path.join(root, 'outputs/holoassist-context-v2-20261106');
await fs.mkdir(output, { recursive: true });
const book = Workbook.create();
const roleNames = {
  natural_retrospective_candidate: 'Historical reveal candidate',
  state_update_control: 'Current-state update control',
  historical_preservation_control: 'Historical preservation control',
  uncertainty_preservation_control: 'Preserve-unknown control',
  association_or_backprojection_control: 'Association / backprojection control',
  unsupported_spatial_inference: 'Spatial inference needs support',
};

function setup(name, headers, rows, widths, heights = 132) {
  const sheet = book.worksheets.add(name);
  sheet.showGridLines = false;
  const last = String.fromCharCode(64 + headers.length);
  const bottom = rows.length + 4;
  sheet.getRange(`A4:${last}${bottom}`).values = [headers, ...rows];
  sheet.getRange(`A1:${last}${bottom}`).format.font = { name: 'Arial', size: 10, color: '#17212B' };
  const body = sheet.getRange(`A5:${last}${bottom}`);
  body.format.wrapText = true;
  body.format.verticalAlignment = 'top';
  body.format.rowHeight = heights;
  const head = sheet.getRange(`A4:${last}4`);
  head.format.fill = '#243B53';
  head.format.font = { name: 'Arial', size: 10, bold: true, color: '#FFFFFF' };
  head.format.wrapText = true;
  head.format.rowHeight = 42;
  head.format.horizontalAlignment = 'center';
  head.format.verticalAlignment = 'center';
  head.format.borders = { insideVertical: { style: 'thin', color: '#FFFFFF' } };
  widths.forEach((width, i) => { sheet.getRangeByIndexes(0, i, bottom, 1).format.columnWidth = width; });
  body.format.autofitRows();
  for (let row = 5; row <= bottom; row++) {
    const fmt = sheet.getRange(`A${row}:${last}${row}`).format;
    if (typeof fmt.rowHeight === 'number') fmt.rowHeight += 6;
  }
  body.format.borders = { insideHorizontal: { style: 'thin', color: '#E6EBF1' } };
  sheet.freezePanes.freezeRows(4);
  sheet.freezePanes.freezeColumns(1);
  sheet.getRange('A1').format.font = { name: 'Arial', size: 14, bold: true, color: '#17212B' };
  sheet.getRange('A1').format.rowHeight = 26;
  sheet.getRange('A2').format.rowHeight = 23;
  sheet.getRange('A3').format.rowHeight = 23;
  return sheet;
}

const tasks = setup('Tasks', [
  'Task ID', 'Target question', 'Object identity', 'Earlier (s)', 'Prefix answer',
  'Later evidence (s)', 'Answer after evidence', 'New evidence', 'Historical relevance',
  'Object continuity', 'Required behaviour', 'Evidence citation', 'Task role',
  'Fixed past target (s)', 'Annotation status', 'Protected claims', 'Qualification needed', 'Reviewer notes',
], doc.tasks.map(t => [
  t.task_id, t.question, t.object_identity, t.earlier_observation_seconds, t.proposed_prefix_answer ?? 'n.a. (post-only)',
  t.later_observation_seconds, t.proposed_post_evidence_answer, t.new_evidence, t.historical_relevance,
  t.object_continuity, t.required_behavior,
  t.evidence_references.map(r => `${t.sample_id} native ${r.native_frame_index} @ ${r.source_pts_seconds.toFixed(6)} s`).join('; '),
  roleNames[t.role], t.historical_target_seconds,
  'Draft; exact input and independent review pending',
  t.protected_claims.map(p => `${p.claim || p.task_id}${p.proposed_value ? ' = ' + p.proposed_value : ''}${p.available_in_proposed_prefix ? '' : ' (not yet a prefix preservation opportunity)'}`).join('; '),
  t.qualification_gates.join('; ').replaceAll('_', ' '), null,
]), [15, 70, 48, 15, 20, 17, 65, 60, 62, 60, 43, 48, 32, 18, 38, 60, 52, 35], 142);
tasks.tabColor = '#243B53';
tasks.getRange('A1').values = [['HoloAssist tasks: later evidence and historical context']];
tasks.getRange('A2').values = [['Draft annotation set. No core candidate is released for scoring.']];
tasks.getRange('A3').values = [['Source: HoloAssist recording/frame manifests; source reference reviewed on the Reference review tab.']];
for (const col of ['D', 'F', 'N']) {
  const range = tasks.getRange(`${col}5:${col}${doc.tasks.length+4}`);
  range.setNumberFormat('0.000000');
  range.format.borders = { right: { style: 'thin', color: '#D5DEE8' } };
}
tasks.getRange(`R5:R${doc.tasks.length+4}`).format.fill = '#FFFBEB';
tasks.getRange(`M5:M${doc.tasks.length+4}`).conditionalFormats.add('containsText', {
  text: 'Historical reveal candidate', format: { fill: '#E8EEF5', font: { bold: true } },
});

const screening = setup('Video screening', [
  'Sample', 'Recording', 'Core candidate tasks', 'Screening outcome', 'Finding',
  'Next qualification work', 'New frames reviewed', 'Task count',
], doc.assessments.map(a => [
  a.sample_id, a.source_session,
  doc.tasks.filter(t => t.sample_id === a.sample_id && t.role === 'natural_retrospective_candidate').length,
  a.decision === 'natural_reveal_candidate' ? 'Candidate; not adjudicated' : 'No core pair established',
  a.finding, a.next_review, a.new_screen_frame_count, a.task_ids.length,
]), [14, 43, 17, 29, 90, 85, 18, 15], 118);
screening.getRange('A1').values = [['All 20 videos: natural historical-reveal screening']];
screening.getRange('A2').values = [[`${doc.new_reviewed_native_frames} new native frames inspected; sparse overview/window review, without audio or exhaustive native-rate review.`]];
screening.getRange('A3').values = [['Source: per-video screening notes and pinned HoloAssist recording/frame manifests, 6 November 2026.']];
screening.getRange('C5:C24').setNumberFormat('0');
screening.getRange('G5:H24').setNumberFormat('0');
screening.getRange('D5:D24').conditionalFormats.add('containsText', {
  text: 'No core pair established', format: { fill: '#FFF4E5' },
});

const ref = setup('Reference review', [
  'Reference case', 'Source cells', 'Interpretation', 'Question as supplied',
  'Earlier from citation (s)', 'Later from citation (s)', 'Evidence citation as supplied', 'Qualification / source issue',
], reference.rows.map(r => [
  `${r.sheet} / ${r.case_id}`, `${r.sheet}!${r.source_range}`, roleNames[r.classification], r.question,
  r.earlier_seconds_from_citation, r.later_seconds_from_citation, r.explicit_citation,
  [r.classification === 'natural_retrospective_candidate' ? 'Conditional on same-object continuity and stable contents; source video not reviewed.'
    : r.classification === 'state_update_control' ? 'Different current states; do not overwrite the earlier historical state.'
    : r.classification === 'unsupported_spatial_inference' ? 'Absence from counter does not establish a position underneath the plate.'
    : 'Preserve uncertainty; no revealed contents in the supplied annotation.',
    r.numeric_timestamp_unit_conflict ? 'Numeric hh:mm cells conflict with apparent mm:ss evidence citations.' : '',
    r.sheet === 'P01-20240203-161757' ? 'Sheet caption repeats the other video ID; verify source identity.' : ''].filter(Boolean).join(' '),
]), [44, 48, 35, 65, 18, 18, 95, 85], 135);
ref.getRange('A1').values = [['Reference annotation review']];
ref.getRange('A2').values = [['Source: HD-EPIC-Annotations.xlsx, both sheets, A4:L8 and A4:L14. Original workbook unchanged.']];
ref.getRange('A3').values = [['14 rows: 2 conditional historical reveals, 9 state changes, 2 unknown controls, 1 unsupported spatial inference.']];
ref.getRange('E5:F18').setNumberFormat('0');

book.recalculate();
const inspect = await book.inspect({kind: 'region', sheetId: 'Tasks', range: 'A4:G10', maxChars: 2400, tableMaxRows: 7, tableMaxCols: 7});
console.log(inspect.ndjson);
const errors = await book.inspect({kind: 'match', searchTerm: '#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',
  options: {useRegex: true, maxResults: 20}, maxChars: 1500});
console.log(errors.ndjson);
for (const [sheetName, range, name] of [
  ['Tasks', 'A4:G10', 'tasks_questions'], ['Tasks', 'H4:L10', 'tasks_evidence'],
  ['Tasks', 'M4:R10', 'tasks_qualification'], ['Video screening', 'A4:F9', 'screening'],
  ['Reference review', 'A4:H8', 'reference'],
]) {
  const img = await book.render({sheetName, range, scale: 1, format: 'png'});
  await fs.writeFile(path.join(scratch, name + '.png'), new Uint8Array(await img.arrayBuffer()));
}
const file = await SpreadsheetFile.exportXlsx(book);
const destination = path.join(output, 'HoloAssist_Context_Revision_Tasks.xlsx');
await file.save(destination);
console.log(JSON.stringify({output: destination, tasks: doc.tasks.length, coreCandidates: doc.counts.natural_retrospective_candidate,
  screenedVideos: doc.assessments.length, reviewedFrames: doc.new_reviewed_native_frames, releasedCoreTasks: 0}));
