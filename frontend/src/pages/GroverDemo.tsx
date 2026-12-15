import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function GroverDemo() {
  const [bits, setBits] = useState(16)
  const [out, setOut] = useState<any>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.groverAnalyze({ n_bits: bits })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  return (
    <>
      <h1>Grover's Algorithm (Toy Analysis)</h1>
      <div className="badge">TOY SEARCH SPACE</div>
      <Card title="Quadratic speedup">
        <div className="row">
          <label>Search space width (bits)</label>
          <input className="input" type="number" value={bits}
            onChange={(e) => setBits(Number(e.target.value))} />
        </div>
        <button className="btn" onClick={run}>Analyze</button>
      </Card>
      <Card title="Why Grover does not break SHA-256">
        <p>
          Grover's algorithm speeds up unstructured search from O(N) to
          O(√N). For a 256-bit preimage this is still 2^128 work — far
          beyond practical resources. It does not break SHA-256's collision
          resistance or the Bitcoin protocol.
        </p>
      </Card>
      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <div className="kv">
            <div>Space size</div><div>2^{out.n_bits} = {out.space_size}</div>
            <div>Classical expected</div><div>{out.classical_expected}</div>
            <div>Grover expected</div><div>{out.grover_expected}</div>
            <div>Speedup</div><div>{out.speedup.toFixed(1)}×</div>
          </div>
          <p style={{ color: '#8a9bb8' }}>{out.explanation}</p>
        </Card>
      )}
    </>
  )
}