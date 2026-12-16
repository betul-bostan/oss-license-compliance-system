import type { SavedAnalysis } from './api.ts'

export const technicalLabels = {
  COMPATIBLE: 'Uyumlu', CONDITIONAL: 'Koşullu', INCOMPATIBLE: 'Uyumsuz', UNKNOWN: 'Belirsiz',
}
export const policyLabels = {
  ALLOW: 'Kurum politikası izin verdi', DENY: 'Kurum politikası reddetti', REVIEW: 'İnceleme gerekli',
}
export const evidenceLabels = {
  MISSING: 'Eksik', INVALID: 'Geçersiz', REDACTED: 'Gizlendi',
  AMBIGUOUS: 'Belirsiz', UNSUPPORTED: 'Desteklenmiyor', NORMALIZED: 'Standartlaştırıldı',
}

type Diagnostic = {code: string, message: string, dependencyId?: string, file?: string}
export type Analysis = SavedAnalysis & {
  diagnostics: Diagnostic[]
  lockfileVersion: number | null
  versions: {spdxList: string, knowledgeBase: string, ruleSet: string, policy: string}
  usageContext: {
    targetLicenseExpression: string | null
    integration: 'COMBINED' | 'INDEPENDENT' | null
    distribution: ('INTERNAL' | 'DISTRIBUTED' | 'NETWORK_ACCESS')[] | null
    modified: boolean | null
  }
}

type Basis = { evidenceIds: string[], sourceSectionIds: string[] }
export type Dependency = {
  dependencyId: string
  name: string
  role: 'DIRECT' | 'TRANSITIVE' | 'UNKNOWN'
  location: string | null
  resolvedVersion: string | null
  incoming: {declaredSpec: string | null}[]
  evidence: {
    evidenceId: string, sourceRef: string, sourceKind: string, observedVersion: string | null,
    rawDeclaration: string | null, normalizedExpression: string | null,
    status: keyof typeof evidenceLabels, reasonCode: string | null
  }[]
  licenseReferences: {
    sectionId: string, spdxId: string, documentVersion: string, sectionKey: string, officialUrl: string,
    permissions: string[], conditions: string[], obligations: string[]
  }[]
  technicalResult: Basis & {
    status: keyof typeof technicalLabels, rationale: string, ruleSetVersion: string,
    rules: {ruleId: string, direction: string}[],
    obligations: {action: string, sectionId: string, fulfillmentStatus: 'VERIFIED' | 'UNVERIFIED' | 'NOT_FULFILLED',
      fulfillmentEvidenceRef: string | null}[]
  }
}
export type Policy = {
  dependencyId: string, status: keyof typeof policyLabels, policyVersion: string,
  ruleIds: string[], rationale: string, basis: Basis
}

const messages: Record<string, string> = {
  OPTIONAL_PEER_ABSENT: 'Kilit dosyasında isteğe bağlı bir eş bağımlılık bulunamadı.',
  OPTIONAL_TARGET_ABSENT: 'İsteğe bağlı bir bağımlılık kilit dosyasında bulunamadı.',
  TARGET_NOT_FOUND: 'Bağımlılık hedefi bulunamadı.',
  TARGET_VERSION_MISMATCH: 'Kilitli sürüm beyan edilen aralıkla uyuşmuyor.',
  TARGET_VERSION_UNVERIFIED: 'Hedef sürüm doğrulanamadı.',
  SPEC_NOT_VERIFIABLE: 'Beyan edilen sürüm aralığı doğrulanamadı.',
  SPEC_NOT_RETAINED: 'Sürüm beyanı saklanmadı.',
  UNSUPPORTED_SOURCE: 'Paket kaynağı desteklenmiyor.',
  UNSUPPORTED_LOCK_VERSION: 'Yalnız v2 ve v3 kilit dosyaları destekleniyor.',
  LOCK_PACKAGE_VERSION_UNVERIFIED: 'Kilit dosyasındaki paket sürümü doğrulanamadı.',
  INVALID_LICENSE_DECLARATION: 'Lisans bildirimi geçersiz.',
  DECLARATION_SHADOWED: 'Başka bir bağımlılık beyanı öncelik aldı.',
}

export function reasons(diagnostics: Diagnostic[]) {
  return [...new Map(diagnostics.map(item => [
    item.code, Object.hasOwn(messages, item.code) ? messages[item.code] : item.message,
  ]))]
}

export function declaredVersions(dependency: Pick<Dependency, 'incoming'>) {
  return [...new Set(dependency.incoming.map(edge => edge.declaredSpec ?? 'Doğrulanmadı'))].join(', ') || 'Doğrulanmadı'
}

export function analysisPath(id: string) {
  return '/analiz/' + encodeURIComponent(id)
}

export async function read<T>(id: string, suffix: string, signal: AbortSignal): Promise<T> {
  if (!/^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i.test(id)) throw new Error('Analiz kimliği geçersiz.')
  const response = await fetch('/api/v1/analyses/' + id + suffix, {signal})
  if (response.status === 404) throw new Error('Analiz bulunamadı.')
  if (!response.ok) throw new Error('Analiz verileri alınamadı.')
  return response.json()
}

export function getSummary(id: string, signal: AbortSignal) {
  return read<Analysis>(id, '', signal)
}

type Page<T> = { items: T[], nextCursor: string | null }
export type Cursors = {dependencies?: string, policy?: string}

export async function getRows(id: string, cursors: Cursors, withPolicy: boolean, signal: AbortSignal) {
  function page<T>(name: keyof Cursors) {
    const query = new URLSearchParams({limit: '20'})
    if (cursors[name]) query.set('cursor', cursors[name])
    return read<Page<T>>(id, '/' + name + '?' + query, signal)
  }
  const [dependencies, policies] = await Promise.all([
    page<Dependency>('dependencies'), withPolicy ? page<Policy>('policy') : undefined,
  ])
  const decisions = new Map(policies?.items.map(item => [item.dependencyId, item]))
  if (policies && (policies.items.length !== dependencies.items.length ||
      Boolean(policies.nextCursor) !== Boolean(dependencies.nextCursor) ||
      dependencies.items.some(item => !decisions.has(item.dependencyId)))) {
    throw new Error('Paket ve politika kayıtları eşleştirilemedi.')
  }
  return {
    items: dependencies.items.map(dependency => ({dependency, policy: decisions.get(dependency.dependencyId)})),
    next: dependencies.nextCursor ? {dependencies: dependencies.nextCursor, policy: policies?.nextCursor ?? undefined} : null,
  }
}
