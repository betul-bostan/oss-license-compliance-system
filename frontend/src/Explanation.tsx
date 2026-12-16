import { useEffect, useRef, useState } from 'react'
import { latest, published, reasonText, requestExplanation, states, type Attempt } from './explanationApi'

export function ExplanationStatus({attempt, id}: {attempt: Attempt, id: string}) {
  if (!attempt || attempt.analysisId !== id || !Object.hasOwn(states, attempt.status)) {
    return <p role="alert">Açıklama durumu doğrulanamadı.</p>
  }
  const content = published(attempt, id)
  const invalid = attempt.status === 'SUCCEEDED' && !content
  return <>
    <div className="flex flex-wrap gap-3 items-center" role="status">
      <strong className={'scope ' + (invalid ? 'REJECTED' : attempt.status)}>
        {invalid ? 'Açıklama verisi doğrulanamadı' : states[attempt.status]}
      </strong>
      {attempt.requestedAt && <time dateTime={attempt.requestedAt}>
        {new Date(attempt.requestedAt).toLocaleString('tr-TR')}
      </time>}
    </div>
    {attempt.reasonCode && <p>{reasonText(attempt.reasonCode)} <code>{attempt.reasonCode}</code></p>}
    {content && <div className="claims">
      <p>{content.text}</p>
      <ol>{content.claims.map((claim, index) => <li key={index}>
        <p>{claim.text}</p>
        {claim.citations.map(source => <a className="source block" key={source.sectionId}
          target="_blank" rel="noreferrer" href={source.officialUrl}>
          {source.spdxId} · {source.documentVersion} · Madde {source.sectionKey} ↗
        </a>)}
      </li>)}</ol>
    </div>}
  </>
}

export function Explanation({id}: {id: string}) {
  const [attempt, setAttempt] = useState<Attempt>()
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState(false)
  const [refresh, setRefresh] = useState(0)
  const active = useRef<AbortController | null>(null)

  useEffect(() => {
    const controller = new AbortController()
    active.current = controller
    setError(false)
    let timer: number
    async function check() {
      try {
        const result = await latest(id, controller.signal)
        if (controller.signal.aborted) return
        setAttempt(result)
        if (result.status === 'PENDING') timer = window.setTimeout(check, 3000)
      } catch {
        if (!controller.signal.aborted) setError(true)
      }
    }
    void check()
    return () => {
      controller.abort()
      window.clearTimeout(timer)
    }
  }, [id, refresh])

  async function request() {
    const signal = active.current?.signal
    if (!signal || busy || attempt?.status === 'PENDING') return
    setBusy(true)
    try {
      const result = await requestExplanation(id, signal, attempt?.attemptId)
      if (signal.aborted) return
      setAttempt(result)
      if (result.status === 'PENDING') setRefresh(value => value + 1)
    } catch {
      if (!signal.aborted) setError(true)
    } finally {
      if (!signal.aborted) setBusy(false)
    }
  }

  return <section className="panel form-section explanation">
    <h2>AI açıklaması</h2>
    <p>Kaynaklara dayalı açıklama, kayıtlı teknik sonucu ve kurum kararını değiştirmez.</p>
    {error ? <p role="alert">Son deneme okunamadı. Temel raporu görüntüleyebilirsiniz.</p> :
      busy ? <p role="status">Açıklama hazırlanıyor…</p> :
      attempt ? <ExplanationStatus attempt={attempt} id={id} /> : <p role="status">Son durum yükleniyor…</p>}
    <div className="flex flex-wrap items-center gap-5 mt-6">
      {error ? <button className="primary" onClick={() => {
        setAttempt(undefined)
        setRefresh(value => value + 1)
      }}>Durumu yenile</button> :
        attempt && <button className="primary" disabled={busy || attempt.status === 'PENDING'} onClick={request}>
          {attempt.status === 'NOT_REQUESTED' ? 'Açıklama iste' : 'Yeni açıklama iste'}
        </button>}
      <a className="source" href="#rapor">Rapora git</a>
    </div>
  </section>
}
