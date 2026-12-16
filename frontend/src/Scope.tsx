import { modes, type RecordItem } from './api'

export function Scope({ item }: {item: RecordItem}) {
  return <span className={'scope ' + item.completeness}>
    {modes[item.inputMode]}{item.completeness === 'PARTIAL' && ' · Kısmi'}
  </span>
}
