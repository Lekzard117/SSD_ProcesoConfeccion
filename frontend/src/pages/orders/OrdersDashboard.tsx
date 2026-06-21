"use client"

import React from "react"

export function OrdersDashboard({ orders }) {
  if (!orders || orders.length === 0) {
    return <div className="text-gray-500 text-center py-8">No hay ordenes registradas</div>
  }

  return (
    <div className="space-y-6">
      <h2 className="text-xl font-semibold">Ordenes de Produccion</h2>
      <div className="grid gap-4">
        {orders.map((order) => {
          const totalObjetivo = order.detalles.reduce((s, d) => s + d.cantidad_objetivo, 0)
          const totalProducido = order.detalles.reduce((s, d) => s + d.cantidad_producida, 0)
          const progress = totalObjetivo > 0 ? Math.round((totalProducido / totalObjetivo) * 100) : 0
          const statusColor = order.estado === "Completada" ? "bg-green-500" : order.estado === "Cancelada" ? "bg-red-500" : "bg-blue-500"

          return (
            <div key={order.id} className="border rounded-lg p-4 shadow-sm">
              <div className="flex justify-between items-center mb-2">
                <span className="font-medium">Orden #{order.id}</span>
                <span className={`px-2 py-1 rounded text-white text-xs ${statusColor}`}>
                  {order.estado}
                </span>
              </div>
              <div className="text-sm text-gray-600 mb-2">
                Fecha: {new Date(order.fecha).toLocaleDateString("es-ES")}
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2.5">
                <div
                  className="bg-blue-600 h-2.5 rounded-full transition-all"
                  style={{ width: `${progress}%` }}
                />
              </div>
              <div className="text-xs text-gray-500 mt-1">
                {totalProducido} / {totalObjetivo} ({progress}%)
              </div>
              <div className="mt-2 text-sm">
                {order.detalles.map((det, i) => (
                  <span key={i} className="inline-block bg-gray-100 rounded px-2 py-1 mr-1 mb-1">
                    {det.tipo_prenda_nombre} - {det.talla_nombre}: {det.cantidad_producida}/{det.cantidad_objetivo}
                  </span>
                ))}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
