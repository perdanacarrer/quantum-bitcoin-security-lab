import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function ToyECC() {
  const [priv, setPriv] = useState(7)
  const [out, setOut] = useState<unknown>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.toyKeypair({ private_key: priv })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  return (
    <>
      <h1>Toy Elliptic Curve</h1>
      <div className="badge">TOY PARAMETER ONLY — NOT BITCOIN</div>
      <Card title="Curve: y² = x³ + ax + b (mod p)" subtitle="Defaults: p=17, a=2, b=2">
        <div className="row">
          <label>Private key (small integer)</label>
          <input className="input" type="number" value={priv}
            onChange={(e) => setPriv(Number(e.target.value))} />
        </div>
        <button className="btn" onClick={run}>Compute public key</button>
      </Card>

      <Card title="Key relationship">
        <pre className="out">{`PRIVATE KEY
      ↓ scalar multiplication
PUBLIC KEY`}</pre>
        <p>
          Reversing this is the Elliptic Curve Discrete Logarithm Problem
          (ECDLP). No classical polynomial-time algorithm is known.
        </p>
      </Card>

      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <pre className="out">{JSON.stringify(out, null, 2)}</pre>
        </Card>
      )}
    </>
  )
}