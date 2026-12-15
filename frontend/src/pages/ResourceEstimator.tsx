import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function ResourceEstimator() {
  const [logical, setLogical] = useState(2330)
  const [perLogical, setPerLogical] = useState(1000)
  const [gateErr, setGateErr] = useState(0.001)
  const [gates, setGates] = useState(1e9)
  const [clock, setClock] = useState(1e6)
  const [out, setOut] = useState<any>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.resourceEstimate({
        logical_qubits: logical,
        physical_per_logical: perLogical,
        gate_error_rate: gateErr,
        logical_gate_count: gates,
        clock_hz: clock,
      })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  return (
    <>
      <h1>secp256k1 Resource Estimator</h1>
      <div className="badge">THEORETICAL MODEL</div>
      <Card title="Configurable parameters">
        <div className="row"><label>Logical qubits</label>
          <input className="input" type="number" value={logical}
            onChange={(e) => setLogical(Number(e.target.value))} /></div>
        <div className="row"><label>Physical / logical</label>
          <input className="input" type="number" value={perLogical}
            onChange={(e) => setPerLogical(Number(e.target.value))} /></div>
        <div className="row"><label>Gate error rate</label>
          <input className="input" type="number" step="0.0001" value={gateErr}
            onChange={(e) => setGateErr(Number(e.target.value))} /></div>
        <div className="row"><label>Logical gate count</label>
          <input className="input" type="number" value={gates}
            onChange={(e) => setGates(Number(e.target.value))} /></div>
        <div className="row"><label>Clock speed (Hz)</label>
          <input className="input" type="number" value={clock}
            onChange={(e) => setClock(Number(e.target.value))} /></div>
        <button className="btn" onClick={run}>Estimate</button>
      </Card>
      <Card title="Disclaimer">
        <p style={{ color: '#f6ad55' }}>
          Theoretical resource model only. This is NOT an operational Bitcoin
          attack and makes no prediction about future hardware.
        </p>
      </Card>
      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <div className="kv">
            <div>Physical qubits</div><div>{out.physical_qubits.toLocaleString()}</div>
            <div>Runtime (days)</div><div>{out.estimated_runtime_days.toExponential(2)}</div>
            <div>Runtime (years)</div>
            <div>{(out.estimated_runtime_days / 365).toExponential(2)}</div>
          </div>
          <pre className="out">{out.assumptions.join('\n')}</pre>
        </Card>
      )}
    </>
  )
}