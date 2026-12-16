import { useEffect, useState, type ReactNode } from 'react'
import { getSummary, reasons, type Analysis } from './analysis'
import { Scope } from './Scope'
import { fileNames } from './api'
import { Results } from './Results'

const fileStates = {
  VALID: 'Geçerli',
  INVALID: 'Geçersiz içerik, analize alınmadı',
  UNSUPPORTED: 'Desteklenmeyen sürüm, analize alınmadı',
  NOT_PROVIDED: 'Gönderilmedi',
}

const distributionLabels = {
  INTERNAL: 'Kurum içi', DISTRIBUTED: 'Dağıtım', NETWORK_ACCESS: 'Ağ üzerinden erişim',
}

function Facts({title, values}: {title: string, values: Record<string, ReactNode>}) {
  return <section className="panel form-section">
    <h2>{title}</h2>
    <dl className="facts">{Object.entries(values).map(([name, value]) =>
      <div key={name}><dt>{name}</dt><dd>{value ?? 'Belirtilmedi'}</dd></div>)}</dl>
  </section>
}

function Overview({analysis}: {analysis: Analysis}) {
  const {usageContext: usage, versions, fileStatuses} = analysis
  return <div className="overview">
    <Facts title="Proje dosyaları" values={Object.fromEntries(fileStatuses.map(file => [
      file.file === 'MANIFEST' ? fileNames.manifest : fileNames.lockfile,
      <>{fileStates[file.status]} {file.file === 'LOCKFILE' && analysis.lockfileVersion && '· v' + analysis.lockfileVersion}
        {file.reasonCode && <small className="block">{file.reasonCode}</small>}</>,
    ]))} />
    <Facts title="Kullanım bağlamı" values={{
      'Hedef lisans': usage.targetLicenseExpression,
      'Birleşim': usage.integration && (usage.integration === 'COMBINED' ? 'Birleşik çalışma' : 'Bağımsız çalışma'),
      'Dağıtım biçimi': usage.distribution?.map(value => distributionLabels[value]).join(', '),
      'Değişiklik': usage.modified === null ? null : usage.modified ? 'Evet' : 'Hayır',
    }} />
    <Facts title="Analiz sürümleri" values={{
      'SPDX listesi': versions.spdxList, 'Bilgi tabanı': versions.knowledgeBase,
      'Kural kümesi': versions.ruleSet, 'Kurum politikası': versions.policy,
    }} />
  </div>
}

function ScopeNotice({analysis}: {analysis: Analysis}) {
  const conflict = analysis.inputMode === 'INPUT_CONFLICT'
  const warnings = reasons(analysis.diagnostics)
  if (!warnings.length && analysis.completeness === 'AVAILABLE') return null
  return <section className={conflict ? 'notice CONFLICT' : 'notice PARTIAL'}>
    <strong>{conflict ? 'Dosyalar uyuşmadığı için birleşik envanter oluşturulamadı.' : 'Kısmi analiz nedenleri'}</strong>
    {!warnings.length && <p>Bu kayıt için ayrıntılı neden iletilmedi.</p>}
    {warnings.map(([code, message]) => <p key={code}>{message} <code>{code}</code></p>)}
  </section>
}

const tabs = [
  ['ozet', 'Özet'], ['bagimliliklar', 'Bağımlılıklar ve Lisanslar'], ['politika', 'Kurum Politikası'],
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
  if (error) return <div className="notice CONFLICT" role="alert">{error} <a href="/" className="underline">Kontrol paneline dön</a></div>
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
        <span aria-disabled="true">AI Açıklaması · Planlandı</span>
        <span aria-disabled="true">Rapor · Planlandı</span>
      </nav>
    </section>
    <ScopeNotice analysis={analysis} />
    {active === 'ozet' ? <Overview analysis={analysis} /> :
      <Results key={active} analysis={analysis} withPolicy={active === 'politika'} />}
  </>
}
