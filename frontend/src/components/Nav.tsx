import { NavLink } from 'react-router-dom'

const links = [
  ['/dashboard', 'Dashboard'],
  ['/toy-ecc', 'Toy ECC'],
  ['/classical-attack', 'Classical DLog'],
  ['/shor-demo', "Shor's Algorithm"],
  ['/grover-demo', "Grover's Algorithm"],
  ['/resource-estimator', 'Resource Estimator'],
  ['/bitcoin-model', 'Bitcoin Model'],
  ['/post-quantum', 'Post-Quantum'],
  ['/research', 'Research Notes'],
] as const

export default function Nav() {
  return (
    <nav>
      {links.map(([to, label]) => (
        <NavLink
          key={to}
          to={to}
          className={({ isActive }) => (isActive ? 'active' : '')}
        >
          {label}
        </NavLink>
      ))}
    </nav>
  )
}