import { useEffect, useState } from 'react'
import { read, type Analysis, type Dependency, type Policy } from './analysis'
import type { Attempt } from './explanationApi'
import { ExplanationStatus } from './Explanation.tsx'
import { Overview, ScopeNotice } from './Overview'
import { PackageRow } from './Results'
import { Scope } from './Scope'

type Snapshot = {
  reportId: string, schemaVersion: string, createdAt: string, analysis: Analysis,
  dependencies: Dependency[], policyDecisions: Policy[], explanation: Attempt,
  unresolvedRelations: {edgeId: string, requestedName: string, declaredSpec: string | null, reasonCode: string}[]
}

export function Report({id}: {id: string}) {
  const [report, setReport] = useState<Snapshot | null>()
  const [retry, setRetry] = useState(0)
  useEffect(() => {
    const controller = new AbortController()
    read<Snapshot>(id, '/report', controller.signal).then(data => {
      if (!controller.signal.aborted) setReport(data.analysis.analysisId === id ? data : null)
    }).catch(() => {
      if (!controller.signal.aborted) setReport(null)
    })
    return () => controller.abort()
  }, [id, retry])
  if (report === undefined) return <p role="status" className="empty">Rapor yükleniyor…</p>
  if (!report) return <div className="notice CONFLICT" role="alert">Rapor alınamadı.{' '}
    <button className="underline" onClick={() => { setReport(undefined); setRetry(retry + 1) }}>Yeniden dene</button>
  </div>

  const {analysis, dependencies, policyDecisions, unresolvedRelations} = report
  const packages = new Map(dependencies.map(item => [item.dependencyId, item]))
  const conflicts = new Set(analysis.diagnostics.filter(d => d.code === 'LICENSE_EVIDENCE_CONFLICT').map(d => d.dependencyId))
  return <article className="report">
    <section className="panel form-section">
      <h2>Analiz raporu</h2>
      <p>Rapor kimliği · {report.reportId} · Şema {report.schemaVersion}</p>
      <Scope item={analysis} />
      <ScopeNotice analysis={analysis} />
      {!!unresolvedRelations.length && <details className="mt-4">
        <summary>Çözümlenemeyen bağımlılık ilişkileri</summary>
        {unresolvedRelations.map(edge => <p key={edge.edgeId}>
          {edge.requestedName} · {edge.declaredSpec ?? 'Beyan yok'} · {edge.reasonCode}
        </p>)}
      </details>}
    </section>
    <Overview analysis={analysis} />
    <section className="panel form-section explanation">
      <h2>AI açıklaması</h2>
      <ExplanationStatus attempt={report.explanation} id={id} />
    </section>
    {(['evidence', 'technical'] as const).map(view =>
      <details className="panel report-group" key={view}>
        <summary className="section-title"><h2>{view === 'evidence' ? 'Lisans kanıtları' : 'Teknik uyumluluk'}</h2></summary>
        {!dependencies.length && <p className="p-6">Bağımlılık kaydı yok.</p>}
        {dependencies.map(item => <PackageRow key={item.dependencyId} item={item} view={view}
          conflict={conflicts.has(item.dependencyId)} />)}
      </details>)}
    <details className="panel report-group">
      <summary className="section-title"><h2>Kurum kararları</h2></summary>
      {!policyDecisions.length && <p className="p-6">Kurum kararı kaydı yok.</p>}
      {policyDecisions.map(policy => {
        const item = packages.get(policy.dependencyId)
        return item ? <PackageRow key={policy.dependencyId} item={item} policy={policy}
          conflict={conflicts.has(policy.dependencyId)} /> :
          <p className="error" key={policy.dependencyId}>Karar bir paketle eşleştirilemedi.</p>
      })}
    </details>
  </article>
}
