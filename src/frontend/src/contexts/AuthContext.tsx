"use client"

import React, { createContext, useContext, useState, useEffect, useCallback } from "react"

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:5000"

const AuthContext = createContext(null)

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null)
  const [token, setToken] = useState(localStorage.getItem("access_token"))
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (token) {
      fetch(`${API_BASE}/api/auth/me`, {
        headers: { Authorization: `Bearer ${token}` },
      })
        .then((res) => {
          if (!res.ok) throw new Error("Token invalido")
          return res.json()
        })
        .then((data) => setUser(data.user))
        .catch(() => {
          localStorage.removeItem("access_token")
          setToken(null)
          setUser(null)
        })
        .finally(() => setLoading(false))
    } else {
      setLoading(false)
    }
  }, [token])

  const login = useCallback(async (cedula, password) => {
    const res = await fetch(`${API_BASE}/api/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ cedula, password }),
    })
    if (!res.ok) {
      const err = await res.json()
      throw new Error(err.error || "Error al iniciar sesion")
    }
    const data = await res.json()
    localStorage.setItem("access_token", data.access_token)
    setToken(data.access_token)
    setUser(data.user)
    return data.user
  }, [])

  const logout = useCallback(async () => {
    try {
      await fetch(`${API_BASE}/api/auth/logout`, {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
      })
    } finally {
      localStorage.removeItem("access_token")
      setToken(null)
      setUser(null)
    }
  }, [token])

  const hasRole = useCallback(
    (...roles) => {
      return user ? roles.includes(user.rol) : false
    },
    [user],
  )

  return (
    <AuthContext.Provider value={{ user, token, loading, login, logout, hasRole }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) {
    throw new Error("useAuth debe usarse dentro de AuthProvider")
  }
  return ctx
}
