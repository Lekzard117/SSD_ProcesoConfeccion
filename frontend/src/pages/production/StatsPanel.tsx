"use client"

import React from "react"

export function StatsPanel({ stats }) {
  if (!stats || Object.keys(stats).length === 0) {
    return <div className="text-gray-500 text-center py-8">No hay datos de produccion</div>
  }

  const maxCantidad = Math.max(
    ...Object.values(stats).map((s) => s.cantidad || 0),
    1,
  )

  const labels = {
    CORTE: { label: "Corte", color: "bg-blue-500" },
    COSTURA: { label: "Costura", color: "bg-green-500" },
  }

  return (
    <div className="space-y-4">
      <h2 className="text-xl font-semibold">Estadisticas de Produccion</h2>
      <div className="grid gap-4">
        {Object.entries(stats).map(([tipo, data]) => {
          const meta = labels[tipo] || { label: tipo, color: "bg-gray-500" }
          const pct = maxCantidad > 0 ? (data.cantidad / maxCantidad) * 100 : 0

          return (
            <div key={tipo} className="border rounded-lg p-4">
              <div className="flex justify-between mb-2">
                <span className="font-medium">{meta.label}</span>
                <span className="text-sm text-gray-600">
                  {data.cantidad} unidades ({data.registros} registros)
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-4">
                <div
                  className={`${meta.color} h-4 rounded-full transition-all`}
                  style={{ width: `${pct}%` }}
                />
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
