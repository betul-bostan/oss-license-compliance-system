import type { ReactNode } from 'react'
import { reasons, type Analysis } from './analysis'
import { fileNames } from './api'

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

export function Overview({analysis}: {analysis: Analysis}) {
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

export function ScopeNotice({analysis}: {analysis: Analysis}) {
  const conflict = analysis.inputMode === 'INPUT_CONFLICT'
  const warnings = reasons(analysis.diagnostics)
  if (!warnings.length && analysis.completeness === 'AVAILABLE') return null
  return <section className={conflict ? 'notice CONFLICT' : 'notice PARTIAL'}>
    <strong>{conflict ? 'Dosyalar uyuşmadığı için birleşik envanter oluşturulamadı.' : 'Kısmi analiz nedenleri'}</strong>
    {!warnings.length && <p>Bu kayıt için ayrıntılı neden iletilmedi.</p>}
    {warnings.map(([code, message]) => <p key={code}>{message} <code>{code}</code></p>)}
  </section>
}
