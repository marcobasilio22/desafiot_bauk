import { useState } from "react";
import { useAuth } from "../auth/AuthProvider";
import { loginUser } from "../api/";
import { Link } from "react-router-dom";

export default function Login() {
  const { login } = useAuth();
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");

  async function handleSubmit(e) {
    e.preventDefault();
    try {
      const data = await loginUser({ username, password });
      const user = { username };
      login({ user, token: data.token });
    } catch {
      setError("Usuário ou senha inválidos");
    }
  }

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-100 px-4">
      <div className="w-full max-w-sm bg-white p-8 rounded-lg shadow-md">
        <h1 className="text-2xl font-semibold text-gray-800 text-center mb-6">
          Acesse sua conta
        </h1>

        {error && (
          <div className="bg-red-50 text-red-600 border border-red-200 p-3 rounded mb-4 text-sm text-center">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <input
            type="text"
            placeholder="Usuário"
            className="border border-gray-300 focus:border-green-500 focus:ring focus:ring-green-200 outline-none p-3 rounded-md w-full text-gray-700"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
            autoComplete="username"
          />

          <input
            type="password"
            placeholder="Senha"
            className="border border-gray-300 focus:border-green-500 focus:ring focus:ring-green-200 outline-none p-3 rounded-md w-full text-gray-700"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            autoComplete="current-password"
          />

          <button
            type="submit"
            className="bg-green-600 hover:bg-green-700 transition-colors text-white font-medium py-3 rounded-md w-full"
          >
            Entrar
          </button>
        </form>

        <p className="mt-6 text-center text-sm text-gray-600">
          Não tem conta?{" "}
          <Link
            to="/register"
            className="text-green-600 hover:text-green-700 font-medium"
          >
            Cadastre-se
          </Link>
        </p>
      </div>
    </div>
  );
}
