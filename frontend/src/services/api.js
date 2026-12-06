
import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const uploadDocuments = (files) => {
  const formData = new FormData();

  files.forEach((file) => {
    formData.append("files", file);
  });

  return API.post("/api/documents/upload", formData);
};

export const indexDocuments = () => {
  return API.post("/api/documents/index");
};

export const askQuestion = (question) => {
  return API.post("/api/chat/ask", { question });
};
