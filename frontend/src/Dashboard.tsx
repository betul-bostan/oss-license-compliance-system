import { AnalysisList } from './History'
import { useEffect, useState } from 'react'
import { recent, type RecordItem } from './api'
import { Icon } from './Icon'

function RecentAnalyses() {
  const [items, setItems] = useState<RecordItem[] | null>()
  const [attempt, setAttempt] = useState(0)
  useEffect(() => {
    const controller = new AbortController()
    recent(controller.signal).then(setItems).catch(() => {
      if (!controller.signal.aborted) setItems(null)
    })
    return () => controller.abort()
  }, [attempt])
  return <section className="panel">
    <div className="section-title">
      <Icon name="clock" size={22} /><h2>Son analizler</h2>
      <button className="refresh" disabled={items === undefined} onClick={() => {
        setItems(undefined)
        setAttempt(attempt + 1)
      }}><Icon name="refresh" size={16} />Yenile</button>
    </div>
    <div aria-live="polite">
      {items === undefined ? <p className="empty">Analizler yükleniyor…</p> :
        items === null ? <div className="empty"><b>Analizler yüklenemedi</b>API bağlantısını kontrol edip Yenile’yi seçin.</div> :
        !items.length ? <div className="empty">
          <span className="folder"><Icon name="folder" size={30} /></span>
          <b>Henüz analiz yok</b>
          <p>İlk analizinizi başlattığınızda sonuçlar burada görünecek.</p>
        </div> :
        <AnalysisList items={items} />}
    </div>
  </section>
}

export function Dashboard() {
  return <>
    <section className="hero">
      <div className="relative z-10">
        <h2>Lisans uyumluluğunu kontrol edin</h2>
        <p>npm bağımlılıklarınızın lisanslarını inceleyin, uyumluluk risklerini ve yükümlülükleri belirleyin.</p>
        <a className="primary" href="/analiz/yeni"><Icon name="plus" />Yeni analiz başlat</a>
      </div>
      <div className="blueprint" aria-hidden="true">
        <div className="layer base" /><div className="layer mid" /><div className="layer top" />
        <div className="emblem"><Icon name="shield" size={110} /></div>
        <span className="node node-a">{'{ }'}</span><span className="node node-b">&lt;/&gt;</span>
      </div>
    </section>
    <RecentAnalyses />
  </>
}
