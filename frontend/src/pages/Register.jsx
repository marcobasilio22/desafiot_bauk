import { useState, useEffect } from "react";
import { Link, useNavigate } from "react-router-dom";
import { registerUser } from "../api";

export default function Register() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    if (message) {
      setMessage("");
      setError(false);
    }
  }, [username, password, confirmPassword]);

  async function handleSubmit(e) {
    e.preventDefault();

    if (password !== confirmPassword) {
      setMessage("As senhas não coincidem.");
      setError(true);
      return;
    }

    try {
      await registerUser({ username, password });
      setMessage("Cadastro realizado com sucesso! Faça login.");
      setError(false);
      setUsername("");
      setPassword("");
      setConfirmPassword("");
      navigate("/login");
    } catch (err) {
      if (err.response?.status === 409) {
        setMessage("Usuário já existente. Escolha outro username.");
      } else {
        setMessage("Erro no cadastro. Tente novamente.");
      }
      setError(true);
    }
  }

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-100 px-4">
      <div className="w-full max-w-sm bg-white p-8 rounded-lg shadow-md">
        <h1 className="text-2xl font-semibold text-gray-800 text-center mb-6">
          Criar conta
        </h1>

        {message && (
          <div
            className={`mb-4 p-3 rounded text-sm text-center ${
              error
                ? "bg-red-50 text-red-600 border border-red-200"
                : "bg-green-50 text-green-600 border border-green-200"
            }`}
          >
            {message}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label
              className="block text-sm font-medium text-gray-700 mb-1"
              htmlFor="username"
            >
              Usuário
            </label>
            <input
              id="username"
              type="text"
              placeholder="Digite seu usuário"
              className="border border-gray-300 focus:border-green-500 focus:ring focus:ring-green-200 outline-none p-3 rounded-md w-full text-gray-700"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              required
              autoComplete="username"
            />
          </div>

          <div>
            <label
              className="block text-sm font-medium text-gray-700 mb-1"
              htmlFor="password"
            >
              Senha
            </label>
            <span className="text-xs text-gray-500 block mb-2">
              A senha deve conter pelo menos 8 caracteres, um número e uma letra
              maiúscula
            </span>
            <input
              id="password"
              type="password"
              placeholder="Digite sua senha"
              className="border border-gray-300 focus:border-green-500 focus:ring focus:ring-green-200 outline-none p-3 rounded-md w-full text-gray-700"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              autoComplete="new-password"
            />
          </div>

          <div>
            <label
              className="block text-sm font-medium text-gray-700 mb-1"
              htmlFor="confirmPassword"
            >
              Confirmar senha
            </label>
            <input
              id="confirmPassword"
              type="password"
              placeholder="Repita sua senha"
              className="border border-gray-300 focus:border-green-500 focus:ring focus:ring-green-200 outline-none p-3 rounded-md w-full text-gray-700"
              value={confirmPassword}
              onChange={(e) => setConfirmPassword(e.target.value)}
              required
              autoComplete="new-password"
            />
          </div>

          <button
            type="submit"
            className="bg-green-600 hover:bg-green-700 transition-colors text-white font-medium py-3 rounded-md w-full"
          >
            Cadastrar
          </button>
        </form>

        <p className="mt-6 text-center text-sm text-gray-600">
          Já tem uma conta?{" "}
          <Link
            to="/login"
            className="text-green-600 hover:text-green-700 font-medium"
          >
            Faça login
          </Link>
        </p>
      </div>
    </div>
  );
}
