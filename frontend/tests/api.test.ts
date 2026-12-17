import test from 'node:test'
import assert from 'node:assert/strict'
import { createPayload, validateFiles, errorMessage, recent, submit } from '../src/api.ts'

test('empty file controls are omitted and at least one file is required', () => {
  const form = new FormData()
  form.set('manifest', new File([], ''))
  const data = createPayload(form)
  assert.equal(data.has('manifest'), false)
  assert.equal(validateFiles(data)?.field, 'manifest')
})

test('lock only keeps unknown facts null and registry disabled', () => {
  const form = new FormData()
  form.set('lockfile', new File(['{}'], 'package-lock.json'))
  const data = createPayload(form)
  assert.equal(validateFiles(data), undefined)
  assert.deepEqual(JSON.parse(String(data.get('options'))), {
    registryEnrichment: false,
    usageContext: { targetLicenseExpression: null, integration: null, distribution: null, modified: null },
  })
})

test('only the two files and approved options cross the request boundary', () => {
  const form = new FormData()
  form.set('manifest', new File(['{}'], 'package.json'))
  form.set('lockfile', new File(['{}'], 'package-lock.json'))
  form.set('registry', 'on')
  form.set('target', ' MIT ')
  form.set('integration', 'COMBINED')
  form.set('modified', 'no')
  form.set('distributionMode', 'DISTRIBUTED,NETWORK_ACCESS')
  form.set('unrelated', 'ignored')
  const data = createPayload(form)
  assert.deepEqual([...data.keys()], ['manifest', 'lockfile', 'options'])
  assert.deepEqual(JSON.parse(String(data.get('options'))), {
    registryEnrichment: true,
    usageContext: {targetLicenseExpression: 'MIT', integration: 'COMBINED',
      distribution: ['DISTRIBUTED', 'NETWORK_ACCESS'], modified: false},
  })
})

test('wrong file slot and zero-byte inputs are rejected', () => {
  const data = new FormData()
  data.set('manifest', new File(['{}'], 'package-lock.json'))
  assert.equal(validateFiles(data)?.field, 'manifest')
  data.set('manifest', new File([], 'package.json'))
  assert.match(validateFiles(data)!.message, /boş/)
})

test('unsupported lock version targets the lock field', async t => {
  t.mock.method(globalThis, 'fetch', async () => Response.json({
    error: {files: [{file: 'LOCKFILE', status: 'UNSUPPORTED'}]},
  }, {status: 422}))
  const result = await submit(new FormData())
  assert.equal(result.field, 'lockfile')
  assert.match(result.message!, /2 veya 3/)
})

test('transport failures are distinct from empty history and successful submissions', async t => {
  t.mock.method(globalThis, 'fetch', async () => new Response('', {status: 500}))
  await assert.rejects(recent(new AbortController().signal))
  assert.equal((await submit(new FormData())).record, undefined)
  assert.equal(new Set([400, 413, 415, 422, 500].map(errorMessage)).size, 5)
})

test('invalid manifest response directs focus to the file without opening an analysis', async t => {
  t.mock.method(globalThis, 'fetch', async () => Response.json({
    error: {files: [{file: 'MANIFEST', status: 'INVALID'}]},
  }, {status: 422}))
  const result = await submit(new FormData())
  assert.equal(result.field, 'manifest')
  assert.match(result.message!, /package\.json içeriği geçersiz/)
  assert.equal(result.record, undefined)
})

test('422 malformed JSON focuses the manifest only after the disabled fieldset is enabled', async t => {
  const { focusIssue } = await import('../src/focusIssue.ts')
  t.mock.method(globalThis, 'fetch', async () => Response.json({
    error: {files: [{file: 'MANIFEST', status: 'INVALID'}]},
  }, {status: 422}))
  const {field} = await submit(new FormData())
  let disabled = true
  const focused: string[] = []
  const form = {elements: {namedItem: (name: string) => ({
    matches: () => disabled, focus: () => focused.push(name),
  })}} as unknown as HTMLFormElement
  focusIssue(form, true, field)
  focusIssue(form, false, field)
  assert.deepEqual(focused, [])
  disabled = false
  focusIssue(form, false, field)
  assert.deepEqual(focused, ['manifest'])
})
