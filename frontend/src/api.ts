const analyses = '/api/v1/analyses'

export const modes = {
  LOCKED: 'Manifest ve kilit dosyası',
  LOCK_ONLY: 'Yalnız kilit dosyası',
  MANIFEST_ONLY: 'Yalnız manifest',
  INPUT_CONFLICT: 'Dosyalar uyuşmuyor',
}

export type RecordItem = {
  analysisId: string
  createdAt: string
  rootName: string | null
  inputMode: keyof typeof modes
  completeness: 'AVAILABLE' | 'PARTIAL' | 'CONFLICT'
}

export type HistoryPage = {items: RecordItem[], nextCursor: string | null}

export async function historyPage(signal: AbortSignal, cursor?: string, limit = 10): Promise<HistoryPage> {
  const query = new URLSearchParams({limit: String(limit)})
  if (cursor) query.set('cursor', cursor)
  const response = await fetch(analyses + '?' + query, { signal })
  if (!response.ok) throw new Error()
  const page = await response.json()
  if (!Array.isArray(page.items)) throw new Error()
  return page
}

export async function recent(signal: AbortSignal): Promise<RecordItem[]> {
  return (await historyPage(signal, undefined, 5)).items
}

export function createPayload(form: FormData) {
  const data = new FormData()
  for (const key of ['manifest', 'lockfile']) {
    const file = form.get(key)
    if (file instanceof File && file.name) data.set(key, file)
  }
  const distribution = String(form.get('distributionMode') ?? '').split(',').filter(Boolean)
  data.set('options', JSON.stringify({
    registryEnrichment: form.has('registry'),
    usageContext: {
      targetLicenseExpression: String(form.get('target') ?? '').trim() || null,
      integration: form.get('integration') || null,
      distribution: distribution.length ? distribution : null,
      modified: form.get('modified') ? form.get('modified') === 'yes' : null,
    },
  }))
  return data
}

export function errorMessage(status: number) {
  switch (status) {
    case 400: return 'Yükleme biçimi okunamadı. Dosyaları yeniden seçin.'
    case 413: return 'Dosya boyutu sunucu sınırını aşıyor.'
    case 415: return 'Desteklenmeyen yükleme biçimi.'
    case 422: return 'Dosyaları ve hedef SPDX ifadesini kontrol edin.'
    default: return 'Kayıt doğrulanamadı. Yeniden göndermeden önce son analizleri kontrol edin.'
  }
}

export type SavedAnalysis = RecordItem & {
  fileStatuses: {
    file: 'MANIFEST' | 'LOCKFILE'
    reasonCode: string | null
    status: 'VALID' | 'INVALID' | 'UNSUPPORTED' | 'NOT_PROVIDED'
  }[]
}

export async function submit(data: FormData) {
  const response = await fetch(analyses, { method: 'POST', body: data })
  const result = await response.json().catch(() => null)
  if (response.status === 201 && result?.analysisId && Array.isArray(result.fileStatuses)) {
    return { record: result as SavedAnalysis }
  }
  if (result?.error?.code === 'INVALID_OPTIONS') {
    return { field: 'target', message: 'Hedef lisans için geçerli bir SPDX ifadesi girin.' }
  }
  const invalid = result?.error?.files?.find(
    (item: {status: string}) => item.status === 'INVALID' || item.status === 'UNSUPPORTED',
  )
  if (invalid) {
    const field = invalid.file === 'LOCKFILE' ? 'lockfile' : 'manifest'
    const message = invalid.status === 'UNSUPPORTED'
      ? 'Kilit dosyası sürümü 2 veya 3 olmalıdır.'
      : fileNames[field] + ' içeriği geçersiz. JSON biçimini ve alanları kontrol edin.'
    return { field, message }
  }
  return { message: errorMessage(response.status) }
}

export const fileNames = { manifest: 'package.json', lockfile: 'package-lock.json' } as const

export function validateFiles(data: FormData) {
  for (const [key, name] of Object.entries(fileNames)) {
    const file = data.get(key)
    if (!(file instanceof File)) continue
    if (file.name !== name) return { field: key, message: name + ' dosyasını seçin.' }
    if (!file.size) return { field: key, message: 'Seçilen dosya boş.' }
  }
  if (!data.has('manifest') && !data.has('lockfile')) {
    return { field: 'manifest', message: 'En az bir npm dosyası seçin.' }
  }
}
