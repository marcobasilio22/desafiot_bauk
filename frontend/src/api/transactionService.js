import axiosClient from "./axiosClient";
import {
  convertKeysToCamelCase,
  convertKeysToSnakeCase,
} from "../utils/format";

export const fetchTransactions = async (filters = {}) => {
  const params = {};

  if (filters.transactionType) {
    params.transaction_type = filters.transactionType;
  }
  if (filters.startDate) {
    params.start_date = filters.startDate;
  }
  if (filters.endDate) {
    params.end_date = filters.endDate;
  }

  const res = await axiosClient.get(`/transactions/transaction_history`, {
    params,
  });

  return convertKeysToCamelCase(res.data);
};

export const makeTransfer = async ({ destinationUsername, value }) => {
  const payload = convertKeysToSnakeCase({ destinationUsername, value });

  const res = await axiosClient.post(`/transactions/transaction`, payload);

  return convertKeysToCamelCase(res.data);
};
