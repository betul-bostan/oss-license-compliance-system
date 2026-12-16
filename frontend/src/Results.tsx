import { useEffect, useRef, useState } from 'react'
import {
  declaredVersions, evidenceLabels, getRows, policyLabels, technicalLabels,
  type Analysis, type Cursors, type Dependency, type Policy,
} from './analysis'

const roles = { DIRECT: 'Doğrudan', TRANSITIVE: 'Dolaylı', UNKNOWN: 'Rol belirsiz' }
const fulfillment = { VERIFIED: 'Doğrulandı', UNVERIFIED: 'Doğrulanmadı', NOT_FULFILLED: 'Yerine getirilmedi' }

const dutyLabels: Record<string, string> = {
  KEEP_MIT_NOTICE: 'MIT telif ve izin bildirimlerini koruma',
  KEEP_APACHE_TERMS: 'Apache lisans koşullarını koruma',
  KEEP_APACHE_NOTICE: 'Geçerli NOTICE atıflarını koruma',
  KEEP_GPL_TERMS: 'GPL koşullarını koruma',
  KEEP_GPL_NOTICES: 'GPL bildirimlerini koruma',
  PROVIDE_GPL_SOURCE: 'Nesne kodu dağıtımında karşılık gelen kaynağı sağlama',
  KEEP_LGPL_NOTICES: 'LGPL bildirimlerini koruma',
  PROVIDE_RELINK_MATERIAL: 'Yeniden bağlama için gerekli malzemeleri sağlama',
  PRESERVE_REPLACEABLE_LIBRARY: 'Kütüphanenin değiştirilebilirliğini koruma',
  PROVIDE_INSTALLATION_INFORMATION: 'Gerektiğinde kurulum bilgilerini sağlama',
  KEEP_MPL_SOURCE: 'Kapsanan kaynak dosyalarında MPL koşullarını koruma',
  PROVIDE_MPL_SOURCE_ACCESS: 'MPL kapsamındaki kaynak koduna erişim sağlama',
  PRESERVE_MPL_RECIPIENT_CHOICE: 'Alıcının lisans seçimini koruma',
  OFFER_AGPL_NETWORK_SOURCE: 'Ağ üzerinden etkileşenlere kaynak kodunu sunma',
}

function Sources({dependency, policy}: {dependency: Dependency, policy?: Policy}) {
  const basis = policy?.basis ?? dependency.technicalResult
  return <>
    <h3>{policy ? 'Kurum kararının dayanakları' : 'Teknik dayanaklar'}</h3>
    {!basis.evidenceIds.length && !basis.sourceSectionIds.length && <p>Dayanak kaydı yok.</p>}
    {basis.evidenceIds.map(id => {
      const evidence = dependency.evidence.find(item => item.evidenceId === id)
      return <p key={id}>{evidence ? [evidence.sourceKind, evidence.sourceRef,
        evidence.normalizedExpression ?? evidence.rawDeclaration ?? 'Eksik'].join(' · ') : 'Kanıt bulunamadı · ' + id}</p>
    })}
    {basis.sourceSectionIds.map(id => {
      const ref = dependency.licenseReferences.find(item => item.sectionId === id)
      if (!ref) return <p key={id}>Kaynak doğrulanamadı · {id}</p>
      return <div key={id} className="mt-2">
        <a className="source" href={ref.officialUrl.startsWith('https://') ? ref.officialUrl : undefined}
          target="_blank" rel="noreferrer">{ref.spdxId} · {ref.documentVersion} · Madde {ref.sectionKey} ↗</a>
        {!!ref.permissions.length && <p>İzinler · {ref.permissions.join(', ')}</p>}
        {!!ref.conditions.length && <p>Koşullar · {ref.conditions.join(', ')}</p>}
      </div>
    })}
  </>
}

function Evidence({item}: {item: Dependency}) {
  return <>
    <h3>Lisans kanıtı</h3>
    {!item.evidence.length && <p>Lisans kanıtı eksik.</p>}
    {item.evidence.map(entry => <div key={entry.evidenceId} className="mb-3">
      <p>{entry.sourceKind} · {entry.sourceRef} · {entry.observedVersion ?? 'Sürüm doğrulanmadı'}</p>
      <p>Beyan · {entry.rawDeclaration ?? 'Mevcut değil'} — SPDX · {entry.normalizedExpression ?? 'Doğrulanmadı'}</p>
      <p>{evidenceLabels[entry.status]} {entry.reasonCode}</p>
    </div>)}
  </>
}

function Technical({item}: {item: Dependency}) {
  const result = item.technicalResult
  return <>
    <h3>Teknik uyumluluk · {technicalLabels[result.status]}</h3>
    <p>{result.rationale}</p>
    <p>Kural kümesi · {result.ruleSetVersion}</p>
    {result.rules.map(rule => <p key={rule.ruleId}>{rule.ruleId} · {rule.direction}</p>)}
    <h3>Yükümlülükler ve ifa</h3>
    {!result.obligations.length && <p>Kayıtlı yükümlülük yok.</p>}
    {result.obligations.map((duty, index) => {
      const ref = item.licenseReferences.find(row => row.sectionId === duty.sectionId)
      return <p key={index}>{dutyLabels[duty.action] ?? 'Yükümlülük'} <code>({duty.action})</code> · {ref ? ref.spdxId + ' / ' + ref.sectionKey : duty.sectionId}
        {' · İfa '}{fulfillment[duty.fulfillmentStatus]} {duty.fulfillmentEvidenceRef}</p>
    })}
    <Sources dependency={item} />
  </>
}

export function PackageRow({item, policy, conflict, view}: {
  item: Dependency, policy?: Policy, conflict: boolean, view?: 'evidence' | 'technical'
}) {
  const tech = item.technicalResult.status
  return <details className="package">
    <summary>
      <span className="identity"><strong>{item.name}</strong><small>{item.location ?? 'Konum doğrulanmadı'}</small></span>
      <span>{roles[item.role]}<small>Kilitli · {item.resolvedVersion ?? 'Doğrulanmadı'}</small></span>
      {!policy && <span>Beyan · {declaredVersions(item)}<small>{item.evidence.map(e =>
        e.normalizedExpression ?? evidenceLabels[e.status]).join(' / ') || 'Lisans kanıtı eksik'}</small></span>}
      {view !== 'evidence' && <span>Teknik uyumluluk{conflict && <small className="scope CONFLICT">Çelişkili kanıt</small>}<small className={'scope ' + tech}>{technicalLabels[tech]}</small></span>}
      {policy && <span>Kurum kararı<small className={'scope ' + policy.status}>{policyLabels[policy.status]}</small></span>}
    </summary>
    <div className="package-body">
      {conflict && <p className="error">Lisans kanıtları çelişiyor.</p>}
      {policy ? <>
        <h3>{policyLabels[policy.status]} · {policy.status}</h3>
        <p>{policy.rationale}</p>
        <p>Politika sürümü · {policy.policyVersion}</p>
        <p>Kurallar · {policy.ruleIds.join(', ') || 'Kural kimliği bildirilmedi'}</p>
        <Sources dependency={item} policy={policy} />
      </> : <>
        {view !== 'technical' && <Evidence item={item} />}
        {view !== 'evidence' && <Technical item={item} />}
      </>}
    </div>
  </details>
}

export function Results({analysis, withPolicy}: {analysis: Analysis, withPolicy: boolean}) {
  const heading = useRef<HTMLHeadingElement>(null)
  const [pages, setPages] = useState<Cursors[]>([{}])
  const [result, setResult] = useState<Awaited<ReturnType<typeof getRows>>>()
  const [error, setError] = useState('')
  useEffect(() => {
    const controller = new AbortController()
    getRows(analysis.analysisId, pages[pages.length - 1], withPolicy, controller.signal)
      .then(rows => { if (!controller.signal.aborted) setResult(rows) })
      .catch(() => { if (!controller.signal.aborted) setError('Kayıtlar yüklenemedi. Bağlantıyı kontrol edin.') })
    return () => controller.abort()
  }, [analysis.analysisId, pages, withPolicy])

  function changePage(next: Cursors[]) {
    heading.current?.focus()
    setError('')
    setResult(undefined)
    setPages(next)
  }

  const conflicts = new Set(analysis.diagnostics.filter(row => row.code === 'LICENSE_EVIDENCE_CONFLICT')
    .map(row => row.dependencyId))
  return <section className="panel">
    <h2 ref={heading} tabIndex={-1} className="section-title">{withPolicy ? 'Kurum politikası ve riskler' : 'Bağımlılıklar ve lisanslar'}</h2>
    {error ? <div className="empty" role="alert">{error}
      <button className="source" onClick={() => changePage([...pages])}>Yeniden dene</button></div> :
      !result ? <p className="empty" role="status">Kayıtlar yükleniyor…</p> :
      !result.items.length ? <p className="empty">Bu analiz kapsamında gösterilecek paket kaydı yok.</p> :
      result.items.map(({dependency, policy}) => <PackageRow key={dependency.dependencyId}
        item={dependency} policy={policy} conflict={conflicts.has(dependency.dependencyId)} />)}
    {result && (pages.length > 1 || result.next) && <div className="pager">
      <button disabled={pages.length === 1} onClick={() => changePage(pages.slice(0, -1))}>Önceki</button>
      <span>Sayfa {pages.length}</span>
      <button disabled={!result.next} onClick={() => result.next && changePage([...pages, result.next])}>Sonraki</button>
    </div>}
  </section>
}
