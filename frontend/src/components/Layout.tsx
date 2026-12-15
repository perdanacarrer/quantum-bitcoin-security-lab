import { ReactNode } from 'react'
import Nav from './Nav'

export default function Layout({ children }: { children: ReactNode }) {
  return (
    <div className="layout">
      <aside className="sidebar">
        <h1>⚛ QBSL</h1>
        <div className="badge">EDUCATIONAL ONLY</div>
        <div style={{ marginTop: 16 }}>
          <Nav />
        </div>
        <p style={{ marginTop: 24, fontSize: 11, color: '#5a6b88' }}>
          Toy parameters only. Never interacts with Bitcoin mainnet.
        </p>
      </aside>
      <main className="main">{children}</main>
    </div>
  )
}