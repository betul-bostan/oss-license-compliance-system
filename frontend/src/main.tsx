import { History } from './History'
import { AnalysisDetail } from './AnalysisDetail'
import { createRoot } from 'react-dom/client'
import { useEffect, useState } from 'react'
import { Dashboard } from './Dashboard'
import { AnalysisForm } from './AnalysisForm'
import { Icon } from './Icon'
import './style.css'

function ServiceStatus() {
  const [ready, setReady] = useState<boolean>()
  useEffect(() => {
    const controller = new AbortController()
    async function check() {
      try {
        const response = await fetch('/health', { signal: controller.signal })
        setReady(response.ok && (await response.json()).status === 'ok')
      } catch {
        if (!controller.signal.aborted) setReady(false)
      }
    }
    void check()
    const timer = setInterval(check, 30000)
    return () => {
      clearInterval(timer)
      controller.abort()
    }
  }, [])
  return <span className="service" role="status">
    <span className={ready ? 'bg-emerald-500' : ready === false ? 'bg-amber-500' : 'bg-slate-400'} />
    {ready ? 'API bağlı' : ready === false ? 'API çevrimdışı' : 'Bağlanıyor'}
  </span>
}

function App() {
  const uploading = location.pathname === '/analiz/yeni'
  const id = !uploading && location.pathname.match(/^\/analiz\/([^/]+)\/?$/)?.[1]
  const history = location.pathname === '/gecmis'
  const title = history ? 'Analiz Geçmişi' : uploading ? 'Yeni Analiz' : id ? 'Analiz ayrıntıları' : 'Kontrol Paneli'
  document.title = title + ' · Lisans Analizi'
  return <>
    <header>
      <div className="wrap flex flex-wrap items-center">
        <a className="brand" href="/"><span><Icon name="shield" size={24} /></span>Lisans Analizi</a>
        <nav aria-label="Ana menü">
          <a href="/" aria-current={!history && !uploading && !id ? 'page' : undefined}><Icon name="grid" size={17} />Kontrol Paneli</a>
          <a href="/analiz/yeni" aria-current={uploading ? 'page' : undefined}><Icon name="plus" />Yeni Analiz</a>
          <a href="/gecmis" aria-current={history ? 'page' : undefined}><Icon name="clock" size={17} />Analiz Geçmişi</a>
        </nav>
        <ServiceStatus />
      </div>
    </header>
    <main className="wrap">
      <h1>{title}</h1>
      {history ? <History /> : uploading ? <AnalysisForm /> : id ? <AnalysisDetail id={id} /> : <Dashboard />}
    </main>
  </>
}

createRoot(document.getElementById('root')!).render(<App />)
