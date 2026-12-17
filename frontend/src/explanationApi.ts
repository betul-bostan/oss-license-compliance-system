import { read } from './analysis.ts'

export const states = {
  NOT_REQUESTED: 'Henüz açıklama istenmedi',
  PENDING: 'Açıklama hazırlanıyor',
  BLOCKED: 'Açıklama isteği başlatılamadı',
  UNAVAILABLE: 'AI hizmetine ulaşılamadı',
  REJECTED: 'Açıklama doğrulamadan geçemedi',
  SUCCEEDED: 'Kaynaklı açıklama hazır',
}

type Citation = {
  sectionId: string, spdxId: string, documentVersion: string, sectionKey: string, officialUrl: string
}
type Content = { text: string, claims: {text: string, citations: Citation[]}[] }
export type Attempt = {
  analysisId: string, attemptId: string | null, status: keyof typeof states,
  reasonCode: string | null, requestedAt: string | null, explanation: Content | null
}

const sources = new Set(['opensource.org', 'spdx.org', 'www.apache.org', 'www.mozilla.org', 'www.eclipse.org'])
function validCitation(item: Citation) {
  const url = URL.parse(item?.officialUrl)
  return url && url.protocol === 'https:' && !url.username && !url.password && sources.has(url.host)
    && [item.sectionId, item.spdxId, item.documentVersion, item.sectionKey].every(nonempty)
}

function nonempty(text: unknown) {
  return typeof text === 'string' && text.trim().length > 0
}

// Publication is authorized by the backend. Never expose partial or rejected payloads.
export function published(attempt: Attempt, id: string) {
  const content = attempt.explanation
  if (attempt.analysisId !== id || attempt.status !== 'SUCCEEDED' || !attempt.attemptId ||
      !nonempty(content?.text) || !Array.isArray(content?.claims) || !content.claims.length) return null
  return content.claims.every(claim => nonempty(claim?.text) && Array.isArray(claim.citations)
    && claim.citations.length && claim.citations.every(validCitation)) ? content : null
}

const reasons: Record<string, string> = {
  PROVIDER_NOT_ENABLED: 'AI sağlayıcısı sunucuda kapalı.',
  PROVIDER_APPROVAL_REQUIRED: 'Sağlayıcı erişimi ve maliyet onayı bekleniyor.',
  PROVIDER_ACCESS_UNAVAILABLE: 'Model erişimi doğrulanamadı.',
  PROVIDER_BUDGET_UNVERIFIED: 'Bütçe ayarları doğrulanamadı.',
  BUDGET_PERIOD_UNVERIFIED: 'Geçerli bir bütçe dönemi bulunamadı.',
  BUDGET_EXCEEDED: 'Açıklama için ayrılan bütçe yetersiz.',
  LOCAL_REQUEST_LIMIT: 'Yerel ücretsiz deneme sınırına ulaşıldı.',
  PROVIDER_INVALID_RESPONSE: 'Sağlayıcının yanıtı doğrulanamadı.',
  PROVIDER_QUOTA: 'Sağlayıcı kotası doldu.',
  PROVIDER_TIMEOUT: 'Sağlayıcının yanıt süresi aşıldı.',
  PROVIDER_NETWORK_ERROR: 'Sağlayıcı bağlantısı kesildi.',
  ATTEMPT_INTERRUPTED: 'Önceki deneme yarıda kaldı.',
  CONTEXT_LIMIT: 'Gerekli maddeler bağlam sınırını aşıyor.',
  SOURCE_UNAVAILABLE: 'Gerekli lisans maddeleri bulunamadı.',
  INSUFFICIENT_SOURCE_PASSAGE: 'Kaynak metni açıklama için yetersiz.',
  SOURCE_INTEGRITY_FAILURE: 'Kaynak bütünlüğü doğrulanamadı.',
  INVALID_CITATION: 'Kaynak atfı doğrulanamadı.',
  UNSUPPORTED_CLAIM: 'İddia, kaynak maddeleriyle doğrulanamadı.',
  DECISION_MISMATCH: 'Açıklama kayıtlı sonuçlarla tutarsız.',
  INVALID_OUTPUT_SCHEMA: 'Yanıt biçimi doğrulanamadı.',
}

export function reasonText(code: string) {
  return Object.hasOwn(reasons, code) ? reasons[code] : 'Deneme tamamlanamadı.'
}

export function latest(id: string, signal: AbortSignal) {
  return read<Attempt>(id, '/explanations/latest', signal)
}

export async function requestExplanation(id: string, signal: AbortSignal, previousId?: string | null) {
  try {
    const response = await fetch('/api/v1/analyses/' + encodeURIComponent(id) + '/explanations', {
      method: 'POST', signal: AbortSignal.any([signal, AbortSignal.timeout(65000)]),
    })
    if (response.status === 201) return await response.json() as Attempt
    if (response.status !== 409 && response.status < 500) throw new Error('İstek kabul edilmedi.')
  } catch (error) {
    if (signal.aborted || !(error instanceof TypeError || error instanceof SyntaxError ||
        error instanceof DOMException)) throw error
  }
  const result = await latest(id, signal)
  if (result.status === 'NOT_REQUESTED' || (previousId && previousId === result.attemptId)) {
    throw new Error('Yeni deneme doğrulanamadı.')
  }
  return result
}
