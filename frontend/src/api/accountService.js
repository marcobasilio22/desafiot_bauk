import axiosClient from "./axiosClient";
import { convertKeysToCamelCase } from "../utils/format";

export const fetchBalance = () => {
  return axiosClient
    .get(`/accounts/get_balance`)
    .then((res) => convertKeysToCamelCase(res.data));
};
