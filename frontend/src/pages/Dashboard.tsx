import { useEffect, useState } from 'react'
import { api } from '../services/api'
import Card from '../components/Card'

export default function Dashboard() {
  const [health, setHealth] = useState<{ status: string; security_mode: string } | null>(null)

  useEffect(() => {
    api.health().then(setHealth).catch(() => setHealth(null))
  }, [])

  return (
    <>
      <h1>Quantum Bitcoin Security Research Lab</h1>
      <div className="badge">SYNTHETIC / TOY PARAMETERS ONLY</div>
      <p style={{ color: '#8a9bb8', marginTop: 12, maxWidth: 720 }}>
        An educational laboratory for exploring how classical and quantum
        algorithms interact with elliptic-curve and hash-based cryptography,
        using deliberately small parameters. It never touches Bitcoin mainnet
        or real keys.
      </p>

      <div className="grid" style={{ marginTop: 20 }}>
        <Card title="ECDSA Quantum Risk" subtitle="Theoretical ECDLP break by Shor">
          <p style={{ color: '#f6ad55' }}>Theoretical: HIGH</p>
          <p style={{ fontSize: 13 }}>Requires a large fault-tolerant quantum computer.</p>
        </Card>
        <Card title="SHA-256 Quantum Risk" subtitle="Grover preimage speedup">
          <p style={{ color: '#48bb78' }}>Practical: LOW</p>
          <p style={{ fontSize: 13 }}>2^128 Grover work remains infeasible.</p>
        </Card>
        <Card title="Public Key Exposure" subtitle="Timing matters">
          <p style={{ color: '#4fd1c5' }}>Model</p>
          <p style={{ fontSize: 13 }}>Unspent outputs with hidden pubkeys are safer.</p>
        </Card>
        <Card title="Shor's Algorithm" subtitle="Period finding on toy N">
          <p style={{ color: '#7f9cf5' }}>Demonstration</p>
          <p style={{ fontSize: 13 }}>Factor toy numbers with the classical simulation.</p>
        </Card>
        <Card title="Grover's Algorithm" subtitle="Unstructured search">
          <p style={{ color: '#4fd1c5' }}>Analysis</p>
          <p style={{ fontSize: 13 }}>Quadratic speedup on toy search spaces.</p>
        </Card>
        <Card title="Post-Quantum Migration" subtitle="Signature trade-offs">
          <p style={{ color: '#f6ad55' }}>Ongoing</p>
          <p style={{ fontSize: 13 }}>Larger signatures, new assumptions.</p>
        </Card>
      </div>

      {health && (
        <Card title="Backend status">
          <div className="kv">
            <div>status</div><div>{health.status}</div>
            <div>security_mode</div><div>{health.security_mode}</div>
          </div>
        </Card>
      )}
    </>
  )
}