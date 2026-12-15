import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function Research() {
  const [year, setYear] = useState(2035)
  const [logical, setLogical] = useState(2330)
  const [perLogical, setPerLogical] = useState(1000)
  const [out, setOut] = useState<any>(null)

  async function run() {
    const r = await api.timeline({
      year,
      logical_qubits: logical,
      physical_per_logical: perLogical,
    })
    setOut(r)
  }

  return (
    <>
      <h1>Attack Timeline Simulator</h1>
      <div className="badge">HYPOTHETICAL SCENARIOS — NOT PREDICTIONS</div>
      <Card title="Configure a hypothetical machine">
        <div className="row"><label>Year</label>
          <input className="input" type="number" value={year}
            onChange={(e) => setYear(Number(e.target.value))} /></div>
        <div className="row"><label>Logical qubits</label>
          <input className="input" type="number" value={logical}
            onChange={(e) => setLogical(Number(e.target.value))} /></div>
        <div className="row"><label>Physical per logical</label>
          <input className="input" type="number" value={perLogical}
            onChange={(e) => setPerLogical(Number(e.target.value))} /></div>
        <button className="btn" onClick={run}>Evaluate scenario</button>
      </Card>
      {out && (
        <Card title="Scenario result">
          <div className="kv">
            <div>Year</div><div>{out.year}</div>
            <div>Required logical qubits</div><div>{out.required_logical_qubits}</div>
            <div>Provided physical qubits</div><div>{out.provided_physical_qubits.toLocaleString()}</div>
            <div>Feasible</div><div>{String(out.feasible)}</div>
          </div>
          <p style={{ color: '#8a9bb8' }}>{out.explanation}</p>
        </Card>
      )}
      <Card title="Research notes">
        <p>
          See <code>docs/QUANTUM_ATTACK.md</code>, <code>docs/BITCOIN_CRYPTOGRAPHY.md</code>,
          and <code>docs/POST_QUANTUM_MIGRATION.md</code> for discussion of the
          open research questions and literature references.
        </p>
      </Card>
    </>
  )
}