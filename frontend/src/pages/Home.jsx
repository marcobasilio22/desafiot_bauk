import { useEffect, useState, useCallback } from "react";
import { useAuth } from "../auth/AuthProvider";
import { fetchBalance, fetchTransactions, makeTransfer } from "../api";
import { ToastContainer, toast } from "react-toastify";
import "react-toastify/dist/ReactToastify.css";

export default function Home() {
  const { token, user, logout } = useAuth();
  const [balance, setBalance] = useState(0);
  const [transactions, setTransactions] = useState([]);
  const [transferUsername, setTransferUsername] = useState("");
  const [transferAmount, setTransferAmount] = useState("");
  const [loading, setLoading] = useState(false);
  const [hasFiltered, setHasFiltered] = useState(false);
  const [filter, setFilter] = useState({
    transactionType: "",
    startDate: "",
    endDate: "",
  });

  const loadBalance = useCallback(async () => {
    try {
      const bal = await fetchBalance();
      setBalance(bal.balance ?? 0);
    } catch (error) {
      console.error("Erro ao carregar saldo:", error);
    }
  }, []);

  const loadTransactions = useCallback(async (filters = {}) => {
    try {
      const trans = await fetchTransactions(filters);
      setTransactions(trans);
    } catch (error) {
      if (error.response?.status === 404) {
        setTransactions([]);
      } else {
        console.error("Erro ao carregar transações:", error);
      }
    }
  }, []);

  useEffect(() => {
    if (user && token) {
      loadBalance();
      loadTransactions();
    }
  }, [user, token, loadBalance, loadTransactions]);

  function handleFilterChange(e) {
    const { name, value } = e.target;
    setFilter((prev) => ({ ...prev, [name]: value }));
  }

  function applyFilter() {
    const cleanFilters = Object.fromEntries(
      Object.entries(filter).filter(([_, v]) => v !== "")
    );
    setHasFiltered(true);
    loadTransactions(cleanFilters);
  }

  function clearFilter() {
    setFilter({ transactionType: "", startDate: "", endDate: "" });
    setHasFiltered(false);
    loadTransactions();
  }

  async function handleTransfer(e) {
    e.preventDefault();
    setLoading(true);
    try {
      await makeTransfer({
        destinationUsername: transferUsername,
        value: parseFloat(transferAmount),
        token,
      });
      setTransferUsername("");
      setTransferAmount("");
      await loadBalance();
      await loadTransactions();
      toast.success("Transferência realizada com sucesso!");
    } catch (error) {
      console.error("Erro na transferência:", error);
      toast.error("Erro na transferência. Tente novamente.");
    }
    setLoading(false);
  }

  return (
    <div className="p-8 max-w-4xl mx-auto bg-gray-50 min-h-screen">
      <header className="flex justify-between items-center mb-8 pb-4 border-b border-gray-300 shadow-sm bg-white rounded">
        <h1 className="text-3xl font-extrabold text-gray-900">
          Bem-vindo, {user.username}
        </h1>
        <button
          onClick={logout}
          className="bg-red-600 text-white px-5 py-2 rounded-md hover:bg-red-700 active:bg-red-800 transition-shadow shadow-md"
        >
          Sair
        </button>
      </header>

      <section className="mb-8 p-6 bg-white rounded-lg shadow-md border border-gray-200">
        <h2 className="text-2xl font-semibold mb-3 text-gray-800">
          Saldo atual
        </h2>
        <p className="text-3xl font-bold text-green-700">
          R$ {(balance ?? 0).toFixed(2)}
        </p>
      </section>

      <section className="mb-8 p-6 bg-white rounded-lg shadow-md border border-gray-200">
        <h2 className="text-2xl font-semibold mb-4 text-gray-800">
          Realizar transferência
        </h2>
        <form
          onSubmit={handleTransfer}
          className="flex flex-col sm:flex-row gap-4 items-center"
        >
          <input
            type="text"
            placeholder="Username do destinatário"
            className="border border-gray-300 rounded-md p-3 flex-grow focus:outline-none focus:ring-2 focus:ring-green-500 transition"
            value={transferUsername}
            onChange={(e) => setTransferUsername(e.target.value)}
            required
          />
          <input
            type="number"
            placeholder="Valor"
            className="border border-gray-300 rounded-md p-3 w-28 focus:outline-none focus:ring-2 focus:ring-green-500 transition"
            value={transferAmount}
            onChange={(e) => setTransferAmount(e.target.value)}
            min="0.01"
            step="0.01"
            required
          />
          <button
            type="submit"
            disabled={loading}
            className="bg-green-600 text-white px-6 py-3 rounded-md hover:bg-green-700 active:bg-green-800 transition disabled:opacity-50 shadow-md"
          >
            Transferir
          </button>
        </form>
        <ToastContainer
          position="top-right"
          autoClose={3000}
          hideProgressBar={false}
          newestOnTop
          closeOnClick
          pauseOnFocusLoss
          draggable
          pauseOnHover
          theme="colored"
        />
      </section>

      <section className="mb-8 p-6 bg-white rounded-lg shadow-md border border-gray-200">
        <h2 className="text-2xl font-semibold mb-4 text-gray-800">
          Filtrar transações
        </h2>
        <div className="flex flex-wrap gap-4 mb-6">
          <select
            name="transactionType"
            value={filter.transactionType}
            onChange={handleFilterChange}
            className="border border-gray-300 rounded-md p-3 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
          >
            <option value="">Todos os tipos</option>
            <option value="cash-in">Cash-In</option>
            <option value="cash-out">Cash-Out</option>
          </select>

          <input
            type="date"
            name="startDate"
            value={filter.startDate}
            onChange={handleFilterChange}
            className="border border-gray-300 rounded-md p-3 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
          />

          <input
            type="date"
            name="endDate"
            value={filter.endDate}
            onChange={handleFilterChange}
            className="border border-gray-300 rounded-md p-3 focus:outline-none focus:ring-2 focus:ring-blue-500 transition"
          />
          <button
            onClick={applyFilter}
            className="bg-blue-600 text-white px-6 py-3 rounded-md hover:bg-blue-700 active:bg-blue-800 transition shadow-md"
          >
            Aplicar filtro
          </button>
          <button
            onClick={clearFilter}
            className="bg-gray-400 text-white px-6 py-3 rounded-md hover:bg-gray-500 active:bg-gray-600 transition shadow-md"
          >
            Limpar filtro
          </button>
        </div>

        <table className="w-full border-collapse border border-gray-300 text-gray-800">
          <thead>
            <tr className="bg-blue-100 text-blue-900 font-semibold">
              <th className="border border-gray-300 p-3 text-left">Data</th>
              <th className="border border-gray-300 p-3 text-left">Tipo</th>
              <th className="border border-gray-300 p-3 text-left">Valor</th>
              <th className="border border-gray-300 p-3 text-left">De</th>
              <th className="border border-gray-300 p-3 text-left">Para</th>
            </tr>
          </thead>

          {(hasFiltered || transactions.length === 0) &&
            transactions.length === 0 && (
              <tbody>
                <tr>
                  <td
                    colSpan="5"
                    className="text-center p-6 text-gray-500 italic"
                  >
                    Nenhuma transação encontrada
                    {hasFiltered ? " para o filtro aplicado." : "."}
                  </td>
                </tr>
              </tbody>
            )}

          {transactions.length > 0 && (
            <tbody>
              {transactions.map((tx, i) => (
                <tr
                  key={tx.id}
                  className={`${
                    i % 2 === 0 ? "bg-white" : "bg-gray-50"
                  } hover:bg-blue-50 transition`}
                >
                  <td className="border border-gray-300 p-3">
                    {new Date(tx.createdAt).toLocaleDateString()}
                  </td>
                  <td className="border border-gray-300 p-3 capitalize">
                    {tx.transactionType}
                  </td>
                  <td
                    className={`border border-gray-300 p-3 font-semibold ${
                      tx.transactionType === "cash-in"
                        ? "text-green-700"
                        : "text-red-700"
                    }`}
                  >
                    R$ {(tx.value ?? 0).toFixed(2)}
                  </td>
                  <td className="border border-gray-300 p-3">
                    {tx.debitedAccountUsername ?? tx.debitedAccountId}
                  </td>
                  <td className="border border-gray-300 p-3">
                    {tx.creditedAccountUsername ?? tx.creditedAccountUserId}
                  </td>
                </tr>
              ))}
            </tbody>
          )}
        </table>
      </section>
    </div>
  );
}
