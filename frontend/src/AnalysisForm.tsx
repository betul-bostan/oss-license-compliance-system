import { useState, type FormEvent } from 'react'
import { createPayload, errorMessage, fileNames, submit, validateFiles, type SavedAnalysis } from './api'
import { Scope } from './Scope'
import { Icon } from './Icon'

const fileStates = {
  VALID: 'Geçerli',
  INVALID: 'Geçersiz içerik, analize alınmadı',
  UNSUPPORTED: 'Desteklenmeyen sürüm, analize alınmadı',
  NOT_PROVIDED: 'Gönderilmedi',
}

type Issue = {field?: string, message: string}

function FileField({ name, issue }: {name: keyof typeof fileNames, issue?: Issue}) {
  const [file, setFile] = useState('')
  const error = issue?.field === name
  return <div>
    <label className="file-picker">
      <input className="sr-only" type="file" accept=".json,application/json" name={name}
        aria-invalid={error} aria-describedby={error ? 'issue' : undefined}
        onChange={event => setFile(event.target.files?.[0]?.name ?? '')} />
      <Icon name="upload" size={23} />
      <strong>{fileNames[name]}</strong>
      <span>{file || (name === 'manifest' ? 'Bağımlılık beyanları' : 'Kilitli sürümler · v2 veya v3')}</span>
      <span className="text-blue-700 font-semibold">{file ? 'Dosyayı değiştir' : 'Dosya seç'}</span>
    </label>
    {file && <button type="button" className="mt-2 text-blue-700" onClick={event => {
      const input = event.currentTarget.form?.elements.namedItem(name)
      if (input instanceof HTMLInputElement) input.value = ''
      setFile('')
    }}>Seçimi kaldır</button>}
    {error && <p className="error" role="alert" id="issue">{issue.message}</p>}
  </div>
}

function UsageContext({ issue }: {issue?: Issue}) {
  return <section className="panel form-section">
    <h2>Kullanım bağlamı</h2>
    <p>Bilmediğiniz alanları boş bırakabilirsiniz.</p>
    <div className="fields">
      <label>Hedef lisans (SPDX)
        <input name="target" placeholder="Örn. MIT veya Apache-2.0" maxLength={4096}
          aria-invalid={issue?.field === 'target'} />
        {issue?.field === 'target' && <span className="error" role="alert">{issue.message}</span>}
      </label>
      <label>Birleşim türü
        <select name="integration">
          <option value="">Belirtilmedi</option>
          <option value="COMBINED">Birleşik çalışma</option>
          <option value="INDEPENDENT">Bağımsız çalışma</option>
        </select>
      </label>
      <label>Dağıtım biçimi
        <select name="distributionMode">
          <option value="">Belirtilmedi</option>
          <option value="INTERNAL">Kurum içi kullanım</option>
          <option value="DISTRIBUTED">Dağıtım</option>
          <option value="NETWORK_ACCESS">Ağ üzerinden erişim</option>
          <option value="DISTRIBUTED,NETWORK_ACCESS">Dağıtım ve ağ üzerinden erişim</option>
        </select>
      </label>
      <label>Bağımlılık değiştirildi mi?
        <select name="modified">
          <option value="">Belirtilmedi</option>
          <option value="yes">Evet</option><option value="no">Hayır</option>
        </select>
      </label>
    </div>
    <label className="flex items-start gap-3 mt-6">
      <input type="checkbox" name="registry" className="mt-1 size-4 accent-blue-700" />
      <span>Genel npm Registry üzerinden zenginleştir
        <small className="block mt-1 text-slate-600">Uygun paketlerin adı ve kilitli sürümü npm’e gönderilir.</small>
      </span>
    </label>
  </section>
}

export function AnalysisForm() {
  const [busy, setBusy] = useState(false)
  const [issue, setIssue] = useState<Issue>()
  const [record, setRecord] = useState<SavedAnalysis>()

  function showIssue(error: Issue, form: HTMLFormElement) {
    setIssue(error)
    requestAnimationFrame(() => {
      const field = form.elements.namedItem(error.field ?? '')
      if (field instanceof HTMLElement) field.focus()
    })
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    const form = event.currentTarget
    const payload = createPayload(new FormData(form))
    const error = validateFiles(payload)
    if (error) return showIssue(error, form)
    setIssue(undefined)
    setBusy(true)
    try {
      const result = await submit(payload)
      if (result.record) setRecord(result.record)
      else showIssue({ message: result.message, field: result.field }, form)
    } catch {
      showIssue({ message: errorMessage(500) }, form)
    } finally {
      setBusy(false)
    }
  }

  if (record) return <section role="status" className="panel form-section">
    <h2>Analiz kaydedildi</h2>
    <p className="wrap-anywhere">{record.analysisId}</p>
    <Scope item={record} />
    <ul className="mt-4 text-sm">
      {record.fileStatuses.map(item => <li key={item.file}>
        {item.file === 'MANIFEST' ? fileNames.manifest : fileNames.lockfile} · {fileStates[item.status]}
      </li>)}
    </ul>
    {record.inputMode === 'INPUT_CONFLICT' && <p>Dosyalar uyuşmadığı için birleşik envanter oluşturulamadı.</p>}
    {record.inputMode === 'MANIFEST_ONLY' && <p>Kilitli sürümler doğrulanamadı.</p>}
    {record.inputMode === 'LOCK_ONLY' && <p>Manifest beyanları doğrulanamadı.</p>}
    <div className="mt-6"><a className="primary" href="/">Kontrol paneline dön</a></div>
  </section>

  return <form onSubmit={handleSubmit} onChange={() => setIssue(undefined)}>
    <fieldset disabled={busy}>
      <section className="panel form-section">
        <h2>Proje dosyaları</h2>
        <p>En az bir dosya seçin. Sürümleri karşılaştırmak için ikisini de ekleyin.</p>
        <div className="fields">
          <FileField name="manifest" issue={issue} />
          <FileField name="lockfile" issue={issue} />
        </div>
      </section>
      <UsageContext issue={issue} />
      {issue && !issue.field && <p role="alert" className="error">{issue.message}</p>}
      <div className="flex justify-end items-center gap-6 mt-6">
        {!busy && <a href="/">İptal</a>}
        <button className="primary">{busy ? 'Analiz sürüyor…' : 'Analizi başlat'}<Icon name="arrow" /></button>
      </div>
    </fieldset>
  </form>
}
