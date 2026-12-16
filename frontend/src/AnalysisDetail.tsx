import { useEffect, useState } from 'react'
import { getSummary, type Analysis } from './analysis'
import { Scope } from './Scope'
import { Overview, ScopeNotice } from './Overview'
import { Explanation } from './Explanation.tsx'
import { Report } from './Report'
import { Results } from './Results'

const tabs = [
  ['ozet', 'Özet'], ['bagimliliklar', 'Bağımlılıklar ve Lisanslar'], ['politika', 'Kurum Politikası'],
  ['aciklama', 'AI Açıklaması'], ['rapor', 'Rapor'],
]

export function AnalysisDetail({id}: {id: string}) {
  const [analysis, setAnalysis] = useState<Analysis>()
  const [error, setError] = useState('')
  const [hash, setHash] = useState(location.hash.slice(1))
  const active = tabs.some(([key]) => key === hash) ? hash : 'ozet'
  useEffect(() => {
    const controller = new AbortController()
    const change = () => setHash(location.hash.slice(1))
    window.addEventListener('hashchange', change)
    getSummary(id, controller.signal).then(setAnalysis).catch(reason => {
      if (!controller.signal.aborted) setError(reason instanceof TypeError ? 'API bağlantısı kurulamadı.' : reason.message)
    })
    return () => {
      controller.abort()
      window.removeEventListener('hashchange', change)
    }
  }, [id])
  if (error) return <div className="notice CONFLICT" role="alert">{error} <a href="/gecmis" className="underline">Analiz geçmişine dön</a></div>
  if (!analysis) return <p role="status">Analiz yükleniyor…</p>
  return <>
    <section className="panel detail-heading">
      <div className="flex flex-wrap items-center gap-3">
        <h2>{analysis.rootName || 'İsimsiz proje'}</h2>
        <Scope item={analysis} />
      </div>
      <div className="metadata"><span>Analiz kimliği · <code>{analysis.analysisId}</code></span>
        <time dateTime={analysis.createdAt}>{new Date(analysis.createdAt).toLocaleString('tr-TR')}</time>
      </div>
      <nav className="analysis-nav" aria-label="Analiz bölümleri">
        {tabs.map(([key, label]) => <a key={key} href={'#' + key} aria-current={active === key ? 'page' : undefined}>{label}</a>)}
      </nav>
    </section>
    {active !== 'rapor' && <ScopeNotice analysis={analysis} />}
    {active === 'aciklama' ? <Explanation id={id} /> :
      active === 'rapor' ? <Report id={id} /> :
      active === 'ozet' ? <Overview analysis={analysis} /> :
      <Results key={active} analysis={analysis} withPolicy={active === 'politika'} />}
  </>
}
