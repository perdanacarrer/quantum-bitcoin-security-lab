import { ReactNode } from 'react'

export default function Card({
  title,
  children,
  subtitle,
}: {
  title: string
  subtitle?: string
  children: ReactNode
}) {
  return (
    <section className="card">
      <h2>{title}</h2>
      {subtitle && <p>{subtitle}</p>}
      {children}
    </section>
  )
}