import React from "react"
import ReactDOM from "react-dom/client"
import { AuthProvider } from "./contexts/AuthContext"

function App() {
  return (
    <AuthProvider>
      <div className="min-h-screen bg-gray-50">
        <h1 className="text-2xl font-bold p-4">Sistema de Control de Produccion</h1>
      </div>
    </AuthProvider>
  )
}

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
