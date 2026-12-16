import test from 'node:test'
import assert from 'node:assert/strict'
import { historyPage } from '../src/api.ts'
import { read } from '../src/analysis.ts'
import { latest, published, requestExplanation, states, type Attempt } from '../src/explanationApi.ts'

const id = '11111111-1111-4111-8111-111111111111'
const signal = new AbortController().signal
const citation = {
  sectionId: '22222222-2222-4222-8222-222222222222', spdxId: 'MIT',
  documentVersion: 'unversioned-v3.29.0', sectionKey: 'notice', officialUrl: 'https://opensource.org/license/mit',
}
const verified: Attempt = {
  analysisId: id, status: 'SUCCEEDED', attemptId: id, reasonCode: null, requestedAt: null,
  explanation: {text: 'Test özeti', claims: [{text: 'Test iddiası', citations: [citation]}]},
}

test('only the successful attempt for this analysis can publish', () => {
  assert.equal(published(verified, id), verified.explanation)
  assert.equal(published(verified, 'other'), null)
  for (const status of Object.keys(states) as Attempt['status'][]) {
    if (status !== 'SUCCEEDED') assert.equal(published({...verified, status}, id), null)
  }
})

test('rejects missing citations and untrusted links for the entire response', () => {
  for (const citations of [[], ...['javascript:alert(1)', 'https://opensource.org.invalid/', 'http://spdx.org/']
    .map(officialUrl => [{...citation, officialUrl}])]) {
    const explanation = {text: 'Test', claims: [{text: 'Test', citations}]}
    assert.equal(published({...verified, explanation}, id), null)
  }
})

test('request is a single bodyless POST with no model settings', async t => {
  const fetch = t.mock.method(globalThis, 'fetch', async (url, init) => {
    assert.equal(url, '/api/v1/analyses/' + id + '/explanations')
    assert.equal(init.method, 'POST')
    assert.equal(init.body, undefined)
    return Response.json(verified, {status:201})
  })
  assert.deepEqual(await requestExplanation(id, signal), verified)
  assert.equal(fetch.mock.callCount(), 1)
})

for (const failure of [409, 500, 'offline']) {
  test('reconciles ' + failure + ' using latest without retrying POST', async t => {
    const methods: string[] = []
    t.mock.method(globalThis, 'fetch', async (url, init) => {
      methods.push(init.method ?? 'GET')
      if (init.method === 'POST') {
        if (failure === 'offline') throw new TypeError('network')
        return new Response(null, {status: Number(failure)})
      }
      assert.ok(url.endsWith('/explanations/latest'))
      return Response.json({analysisId:id, status:'PENDING', explanation:null})
    })
    assert.equal((await requestExplanation(id, signal)).status, 'PENDING')
    assert.deepEqual(methods, ['POST', 'GET'])
  })
}

test('report remains readable when latest fails and stored provider is unavailable', async t => {
  t.mock.method(globalThis, 'fetch', async url => url.endsWith('/report')
    ? Response.json({analysis:{analysisId:id}, explanation:{status:'UNAVAILABLE'}, dependencies:[]})
    : new Response(null, {status:503}))
  await assert.rejects(latest(id, signal))
  const report = await read<{analysis:{analysisId:string}}>(id, '/report', signal)
  assert.equal(report.analysis.analysisId, id)
})

test('history cursor is opaque and empty page is a successful response', async t => {
  const cursor = 'x+/=='
  t.mock.method(globalThis, 'fetch', async path => {
    const url = new URL(path, 'http://localhost')
    assert.equal(url.pathname, '/api/v1/analyses')
    assert.equal(url.searchParams.get('cursor'), cursor)
    return Response.json({items:[], nextCursor:null})
  })
  assert.deepEqual(await historyPage(signal, cursor), {items:[], nextCursor:null})
})

test('unavailable history is not an empty page', async t => {
  t.mock.method(globalThis, 'fetch', async () => new Response(null, {status:503}))
  await assert.rejects(historyPage(signal))
})

test('a failed request cannot claim a previous success or a missing attempt', async t => {
  let last = verified
  t.mock.method(globalThis, 'fetch', async (_, init) => init.method === 'POST'
    ? new Response(null, {status:500}) : Response.json(last))
  await assert.rejects(requestExplanation(id, signal, id))
  last = {...verified, status:'NOT_REQUESTED', attemptId:null, explanation:null}
  await assert.rejects(requestExplanation(id, signal))
})

test('history advances with the returned cursor and reopens the first page without it', async t => {
  const ids = Array.from({length: 12}, (_, i) => ({analysisId: String(i)}))
  const cursor = 'next+/='
  const calls: (string | null)[] = []
  t.mock.method(globalThis, 'fetch', async path => {
    const params = new URL(path, 'http://localhost').searchParams
    assert.equal(params.get('limit'), '10')
    calls.push(params.get('cursor'))
    return Response.json(params.get('cursor') === cursor
      ? {items: ids.slice(10), nextCursor: null}
      : {items: ids.slice(0, 10), nextCursor: cursor})
  })
  const first = await historyPage(signal)
  const second = await historyPage(signal, first.nextCursor!)
  assert.deepEqual([...first.items, ...second.items], ids)
  assert.equal(second.nextCursor, null)
  assert.deepEqual(await historyPage(signal), first)
  assert.deepEqual(calls, [null, cursor, null])
})

test('an absent analysis produces a distinct error without fetching another record', async t => {
  const fetch = t.mock.method(globalThis, 'fetch', async () => new Response(null, {status:404}))
  await assert.rejects(read(id, '', signal), /Analiz bulunamadı/)
  assert.equal(fetch.mock.callCount(), 1)
})
