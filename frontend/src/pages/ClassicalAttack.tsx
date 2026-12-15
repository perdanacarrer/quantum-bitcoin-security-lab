import { useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function ClassicalAttack() {
  const [priv, setPriv] = useState(7)
  const [alg, setAlg] = useState<'brute_force' | 'bsgs'>('bsgs')
  const [out, setOut] = useState<any>(null)
  const [err, setErr] = useState<string | null>(null)

  async function run() {
    setErr(null)
    try {
      const r = await api.classicalDlog({ private_key: priv, algorithm: alg })
      setOut(r)
    } catch (e: any) {
      setErr(e.message)
    }
  }

  return (
    <>
      <h1>Classical Discrete Logarithm</h1>
      <div className="badge">TOY PARAMETER ONLY — NOT BITCOIN</div>
      <Card title="Solve k*G = Q on a tiny curve">
        <div className="row">
          <label>Secret scalar</label>
          <input className="input" type="number" value={priv}
            onChange={(e) => setPriv(Number(e.target.value))} />
        </div>
        <div className="row">
          <label>Algorithm</label>
          <select className="select" value={alg}
            onChange={(e) => setAlg(e.target.value as any)}>
            <option value="bsgs">Baby-Step Giant-Step</option>
            <option value="brute_force">Brute Force</option>
          </select>
        </div>
        <button className="btn" onClick={run}>Run</button>
      </Card>

      {err && <Card title="Error"><p style={{ color: '#f56565' }}>{err}</p></Card>}
      {out && (
        <Card title="Result">
          <div className="kv">
            <div>Group size</div><div>{out.group_size}</div>
            <div>Recovered secret</div><div>{String(out.recovered_secret)}</div>
            <div>Operations</div><div>{out.operations}</div>
            <div>Elapsed</div><div>{out.elapsed_ms.toFixed(3)} ms</div>
          </div>
        </Card>
      )}
    </>
  )
}