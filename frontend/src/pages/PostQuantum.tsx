import { useEffect, useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function PostQuantum() {
  const [data, setData] = useState<any>(null)

  useEffect(() => {
    api.pqcCompare().then(setData).catch(() => setData(null))
  }, [])

  return (
    <>
      <h1>Post-Quantum Signature Comparison</h1>
      <div className="badge">EDUCATIONAL</div>
      {data && (
        <Card title="Schemes">
          <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 13 }}>
            <thead>
              <tr style={{ color: '#8a9bb8', textAlign: 'left' }}>
                <th>Name</th><th>Family</th><th>Classical</th><th>Quantum</th>
                <th>Sig bytes</th><th>PK bytes</th><th>Verify</th>
              </tr>
            </thead>
            <tbody>
              {data.schemes.map((s: any) => (
                <tr key={s.name} style={{ borderTop: '1px solid #1f2a44' }}>
                  <td>{s.name}</td><td>{s.family}</td>
                  <td>{s.classical_security_bits}</td>
                  <td>{s.quantum_security_bits}</td>
                  <td>{s.signature_bytes}</td>
                  <td>{s.public_key_bytes}</td>
                  <td>{s.verification_cost}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p style={{ marginTop: 12, color: '#8a9bb8' }}>{data.notes}</p>
        </Card>
      )}
    </>
  )
}