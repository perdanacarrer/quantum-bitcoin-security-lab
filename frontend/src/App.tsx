import { Route, Routes } from 'react-router-dom'
import Layout from './components/Layout'
import Dashboard from './pages/Dashboard'
import ToyECC from './pages/ToyECC'
import ClassicalAttack from './pages/ClassicalAttack'
import ShorDemo from './pages/ShorDemo'
import GroverDemo from './pages/GroverDemo'
import ResourceEstimator from './pages/ResourceEstimator'
import BitcoinModel from './pages/BitcoinModel'
import PostQuantum from './pages/PostQuantum'
import Research from './pages/Research'

export default function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/toy-ecc" element={<ToyECC />} />
        <Route path="/classical-attack" element={<ClassicalAttack />} />
        <Route path="/shor-demo" element={<ShorDemo />} />
        <Route path="/grover-demo" element={<GroverDemo />} />
        <Route path="/resource-estimator" element={<ResourceEstimator />} />
        <Route path="/bitcoin-model" element={<BitcoinModel />} />
        <Route path="/post-quantum" element={<PostQuantum />} />
        <Route path="/research" element={<Research />} />
      </Routes>
    </Layout>
  )
}