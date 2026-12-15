const API_BASE = '/api'

async function post<T>(path: string, body: unknown): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  if (!res.ok) {
    const text = await res.text()
    throw new Error(`API ${res.status}: ${text}`)
  }
  return res.json()
}

async function get<T>(path: string): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`)
  if (!res.ok) throw new Error(`API ${res.status}`)
  return res.json()
}

export const api = {
  health: () => get<{ status: string; security_mode: string }>('/health'),
  toyKeypair: (body: unknown) =>
    post<{
      generator: [number, number]
      group_order: number
      private_key: number
      public_key: [number, number] | null
      note: string
    }>('/toy-ecc/keypair', body),
  classicalDlog: (body: unknown) =>
    post<{
      algorithm: string
      recovered_secret: number | null
      operations: number
      elapsed_ms: number
      group_size: number
      note: string
    }>('/classical-dlog/solve', body),
  shorToy: (body: unknown) =>
    post<{
      modulus: number
      base: number
      order: number | null
      factors: number[]
      steps: string[]
      note: string
    }>('/shor/toy-factor', body),
  groverAnalyze: (body: unknown) =>
    post<{
      n_bits: number
      space_size: number
      classical_expected: number
      grover_expected: number
      speedup: number
      explanation: string
    }>('/grover/analyze', body),
  resourceEstimate: (body: unknown) =>
    post<{
      physical_qubits: number
      logical_gate_count: number
      estimated_runtime_seconds: number
      estimated_runtime_hours: number
      estimated_runtime_days: number
      assumptions: string[]
      disclaimer: string
    }>('/resource-estimator/estimate', body),
  exposure: (body: unknown) =>
    post<{
      scenario: string
      label: string
      pubkey_exposed: boolean
      explanation: string
      theoretical_quantum_risk: string
    }>('/bitcoin-model/exposure', body),
  pqcCompare: () =>
    get<{
      schemes: Array<{
        name: string
        family: string
        classical_security_bits: number
        quantum_security_bits: number
        signature_bytes: number
        public_key_bytes: number
        verification_cost: string
        notes: string
      }>
      notes: string
    }>('/pqc/compare'),
  timeline: (body: unknown) =>
    post<{
      year: number
      required_logical_qubits: number
      provided_physical_qubits: number
      feasible: boolean
      explanation: string
    }>('/timeline/scenario', body),
}