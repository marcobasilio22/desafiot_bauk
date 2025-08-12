import axiosClient from "./axiosClient";
import {
  convertKeysToCamelCase,
  convertKeysToSnakeCase,
} from "../utils/format";

export const loginUser = (data) => {
  const payload = convertKeysToSnakeCase(data);
  return axiosClient
    .post(`/users/validate_credentials`, payload)
    .then((res) => convertKeysToCamelCase(res.data));
};
