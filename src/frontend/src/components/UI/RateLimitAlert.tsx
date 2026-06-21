import React from "react"

export function RateLimitAlert({ show, message }) {
  if (!show) return null

  return (
    <div className="fixed top-4 right-4 z-50 rounded-md bg-red-50 p-4 shadow-lg">
      <div className="flex items-center">
        <span className="text-red-800 text-sm font-medium">
          {message || "Demasiados intentos. Intente de nuevo en 15 minutos."}
        </span>
      </div>
    </div>
  )
}
