import axios from "axios";
import qs from "qs";

const axiosClient = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  paramsSerializer: (params) => qs.stringify(params, { arrayFormat: "repeat" }),
});

export function setAuthToken(token) {
  if (token) {
    axiosClient.defaults.headers.common["Authorization"] = `Bearer ${token}`;
  } else {
    delete axiosClient.defaults.headers.common["Authorization"];
  }
}

const storedAuth = localStorage.getItem("authData");
if (storedAuth) {
  try {
    const { token } = JSON.parse(storedAuth);
    if (token) {
      setAuthToken(token);
    }
  } catch (e) {
    console.error("Erro ao ler authData do localStorage", e);
  }
}

export default axiosClient;
