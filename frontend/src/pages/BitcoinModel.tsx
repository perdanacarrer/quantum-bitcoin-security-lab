import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function BitcoinModel() {
  const [scenario, setScenario] = useState('hidden_pubkey')
  const [label, setLabel] = useState('synthetic-wallet-001')
  const [out, setOut] = useState<any>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.exposure({ scenario, synthetic_label: label })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  return (
    <>
      <h1>Bitcoin Security Model</h1>
      <div className="badge">THEORETICAL / SYNTHETIC</div>
      <Card title="Transaction pipeline">
        <pre className="out">{`PRIVATE KEY
     ↓
SIGNATURE
     ↓
BITCOIN TRANSACTION
     ↓
NETWORK
     ↓
BLOCKCHAIN`}</pre>
      </Card>
      <Card title="Theoretical quantum threat">
        <pre className="out">{`PUBLIC KEY
     ↓
ECDLP
     ↓
Potential private-key recovery
     ↓
Forged signature
     ↓
Potential unauthorized spend`}</pre>
        <p style={{ color: '#f6ad55' }}>
          A theoretical future threat. No current machine can perform this.
        </p>
      </Card>
      <Card title="Public key exposure scenarios">
        <div className="row">
          <label>Scenario</label>
          <select className="select" value={scenario}
            onChange={(e) => setScenario(e.target.value)}>
            <option value="hidden_pubkey">A. Public key hidden</option>
            <option value="revealed_after_spend">B. Revealed after spending</option>
            <option value="reused">C. Reused public key</option>
            <option value="taproot_synthetic">D. Taproot-style (synthetic)</option>
          </select>
        </div>
        <div className="row">
          <label>Synthetic label</label>
          <input className="input" value={label}
            onChange={(e) => setLabel(e.target.value)} />
        </div>
        <button className="btn" onClick={run}>Evaluate</button>
      </Card>
      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <div className="kv">
            <div>Scenario</div><div>{out.scenario}</div>
            <div>Public key exposed</div><div>{String(out.pubkey_exposed)}</div>
            <div>Quantum risk</div><div>{out.theoretical_quantum_risk}</div>
          </div>
          <p style={{ color: '#8a9bb8' }}>{out.explanation}</p>
        </Card>
      )}
    </>
  )
}