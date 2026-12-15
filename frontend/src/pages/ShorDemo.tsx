import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function ShorDemo() {
  const [N, setN] = useState(15)
  const [a, setA] = useState(7)
  const [out, setOut] = useState<any>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.shorToy({ modulus: N, base: a })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  const pipeline = [
    'Problem', 'Superposition', 'Periodic function', 'QFT', 'Measurement', 'Classical post-processing', 'Toy DLog',
  ]

  return (
    <>
      <h1>Shor's Algorithm (Toy)</h1>
      <div className="badge">TOY PARAMETERS ONLY</div>
      <Card title="Educational pipeline">
        <div className="timeline">
          {pipeline.map((s, i) => (
            <div key={s} className={`step ${i === 0 ? 'active' : ''}`}>{s}</div>
          ))}
        </div>
        <p>
          This demonstration factorises a tiny integer using the mathematical
          idea of Shor's order-finding subroutine. It does not implement a
          quantum circuit and is not applicable to secp256k1.
        </p>
      </Card>

      <Card title="Factor N">
        <div className="row">
          <label>Modulus N</label>
          <input className="input" type="number" value={N}
            onChange={(e) => setN(Number(e.target.value))} />
        </div>
        <div className="row">
          <label>Base a</label>
          <input className="input" type="number" value={a}
            onChange={(e) => setA(Number(e.target.value))} />
        </div>
        <button className="btn" onClick={run}>Run</button>
      </Card>

      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <div className="kv">
            <div>Order</div><div>{String(out.order)}</div>
            <div>Factors</div><div>{out.factors.join(', ') || '—'}</div>
          </div>
          <pre className="out">{out.steps.join('\n')}</pre>
        </Card>
      )}
    </>
  )
}