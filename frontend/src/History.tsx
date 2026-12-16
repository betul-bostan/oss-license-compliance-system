import { useEffect, useRef, useState } from 'react'
import { historyPage, type HistoryPage, type RecordItem } from './api'
import { analysisPath } from './analysis'
import { Icon } from './Icon'
import { Scope } from './Scope'

export function AnalysisList({items}: {items: RecordItem[]}) {
  return <ul>{items.map(item => <li className="row" key={item.analysisId}>
    <Icon name="file" />
    <div className="min-w-0 wrap-anywhere"><strong>{item.rootName || 'İsimsiz proje'}</strong>
      <div className="font-mono text-xs text-slate-500">{item.analysisId}</div></div>
    <Scope item={item} />
    <time dateTime={item.createdAt}>{new Date(item.createdAt).toLocaleString('tr-TR', {
      dateStyle: 'medium', timeStyle: 'short',
    })}</time>
    <a className="open-link" href={analysisPath(item.analysisId)} aria-label={`Analizi aç ${item.analysisId}`}>Aç <Icon name="arrow" size={16} /></a>
        </li>)}</ul>
}

export function History() {
  const heading = useRef<HTMLHeadingElement>(null)
  const [trail, setTrail] = useState<string[]>([])
  const [page, setPage] = useState<HistoryPage | null>()
  useEffect(() => {
    const controller = new AbortController()
    historyPage(controller.signal, trail.at(-1)).then(result => {
      if (!controller.signal.aborted) setPage(result)
    }).catch(() => {
      if (!controller.signal.aborted) setPage(null)
    })
    return () => controller.abort()
  }, [trail])

  function load(next: string[]) {
    heading.current?.focus()
    setPage(undefined)
    setTrail(next)
  }

  return <section className="panel">
    <div className="section-title"><Icon name="clock" /><h2 ref={heading} tabIndex={-1}>Kayıtlı analizler</h2>
      <a className="refresh" href="/analiz/yeni"><Icon name="plus" size={16} />Yeni analiz</a>
    </div>
    {page === undefined ? <p className="empty" role="status">Geçmiş yükleniyor…</p> :
      page === null ? <div className="empty" role="alert">Analiz geçmişi alınamadı.
        <button className="source" onClick={() => load([...trail])}>Yeniden dene</button></div> :
      page.items.length ? <AnalysisList items={page.items} /> :
      <div className="empty"><b>Kayıt bulunamadı</b><a className="source" href="/analiz/yeni">Yeni analiz başlat</a></div>}
    {(trail.length > 0 || page?.nextCursor) && <div className="pager">
      <button disabled={!trail.length || page === undefined} onClick={() => load(trail.slice(0,-1))}>Önceki</button>
      <span aria-live="polite">Sayfa {trail.length + 1}</span>
      <button disabled={!page?.nextCursor} onClick={() => page?.nextCursor && load([...trail, page.nextCursor])}>Sonraki</button>
    </div>}
  </section>
}
