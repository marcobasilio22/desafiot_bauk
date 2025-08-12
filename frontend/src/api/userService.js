import axiosClient from "./axiosClient";
import {
  convertKeysToCamelCase,
  convertKeysToSnakeCase,
} from "../utils/format";

export const registerUser = (data) => {
  const payload = convertKeysToSnakeCase(data);
  return axiosClient
    .post(`/users/create`, payload)
    .then((res) => convertKeysToCamelCase(res.data));
};
