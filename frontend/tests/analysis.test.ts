import { test } from 'node:test'
import assert from 'node:assert/strict'
import { declaredVersions, getRows, getSummary, policyLabels, reasons, technicalLabels } from '../src/analysis.ts'

const id = '11111111-1111-4111-8111-111111111111'
const signal = new AbortController().signal

test('malformed identifiers never reach the API', async t => {
  const fetch = t.mock.method(globalThis, 'fetch')
  await assert.rejects(getSummary('../policy', signal), /geçersiz/)
  assert.equal(fetch.mock.callCount(), 0)
})

test('missing analysis is distinct from an empty result', async t => {
  t.mock.method(globalThis, 'fetch', async () => new Response(null, {status:404}))
  await assert.rejects(getSummary(id, signal), /bulunamadı/)
})

test('warnings use only returned codes and preserve unknown messages', () => {
  const issue = {code: 'OPTIONAL_PEER_ABSENT', message: 'Uyarı'}
  const warnings = reasons([issue, issue, {code:'NEW', message:'Yeni neden'}])
  assert.equal(warnings.length, 2)
  assert.match(warnings[0][1], /eş bağımlılık/)
  assert.equal(warnings[1][1], 'Yeni neden')
  assert.deepEqual(reasons([]), [])
})

test('keeps distinct declared ranges and missing versions', () => {
  assert.equal(declaredVersions({incoming: []}), 'Doğrulanmadı')
  assert.equal(declaredVersions({incoming: ['^1', '^1', null, '~1'].map(declaredSpec => ({declaredSpec}))}),
    '^1, Doğrulanmadı, ~1')
})

test('policy joins use dependency IDs and independent cursors', async t => {
  const paths: string[] = []
  t.mock.method(globalThis, 'fetch', async (path: string) => {
    paths.push(path)
    const policy = path.includes('/policy?')
    return Response.json({
      items: policy ? [{dependencyId:'b', status:'DENY'}, {dependencyId:'a', status:'REVIEW'}] :
        [{dependencyId:'a'}, {dependencyId:'b'}],
      nextCursor: policy ? 'p2' : 'd2',
    })
  })
  const result = await getRows(id, {dependencies:'d+',policy:'p/'}, true, signal)
  assert.deepEqual(result.items.map(item => item.policy?.status), ['REVIEW','DENY'])
  assert.deepEqual(result.next, {dependencies:'d2', policy:'p2'})
  assert.match(paths[0], /dependencies.*cursor=d%2B/)
  assert.match(paths[1], /policy.*cursor=p%2F/)
})

test('mismatched decisions fail closed', async t => {
  t.mock.method(globalThis, 'fetch', async (path: string) => Response.json({
    items:[{dependencyId:path.includes('/policy?') ? 'other' : 'expected'}], nextCursor:null,
  }))
  await assert.rejects(getRows(id, {}, true, signal), /eşleştirilemedi/)
})

test('technical and institutional vocabularies remain separate', () => {
  assert.equal(technicalLabels.UNKNOWN, 'Belirsiz')
  assert.equal(policyLabels.REVIEW, 'İnceleme gerekli')
  assert.equal(policyLabels.ALLOW, 'Kurum politikası izin verdi')
  assert.equal(policyLabels.DENY, 'Kurum politikası reddetti')
})

test('empty dependency page requests no policy endpoint', async t => {
  const fetch = t.mock.method(globalThis, 'fetch', async () => Response.json({items:[], nextCursor:null}))
  assert.deepEqual(await getRows(id, {}, false, signal), {items:[], next:null})
  assert.equal(fetch.mock.callCount(), 1)
})

test('failed page cannot be displayed as an empty inventory', async t => {
  t.mock.method(globalThis, 'fetch', async () => new Response(null, {status:500}))
  await assert.rejects(getRows(id, {}, false, signal), /alınamadı/)
})
