
import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000",
});

export const uploadDocuments = (files) => {
  const formData = new FormData();
  files.forEach((file) => formData.append("files", file));
  return API.post("/api/documents/upload", formData);
};

export const indexDocuments = () => API.post("/api/documents/index");

export const askQuestion = (question) =>
  API.post("/api/chat/ask", { question });
