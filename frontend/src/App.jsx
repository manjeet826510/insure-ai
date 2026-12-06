
import { useState } from "react";
import {
  ShieldCheck,
  Plus,
  MessageSquare,
  FileText,
  Upload,
  Send,
  Trash2,
  PanelLeftClose,
  Sparkles,
  Bot,
  User,
  ChevronDown,
  Paperclip,
  Shield
} from "lucide-react";

import "./App.css";
import { uploadDocuments, indexDocuments, askQuestion } from "./services/api";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function App() {
  const [files, setFiles] = useState([]);
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);

  const [isUploading, setIsUploading] = useState(false);
  const [isIndexing, setIsIndexing] = useState(false);
  const [isIndexed, setIsIndexed] = useState(false);
  const [statusMessage, setStatusMessage] = useState("");

  const [isThinking, setIsThinking] = useState(false);

  const handleFileUpload = async (event) => {
    const selectedFiles = Array.from(event.target.files);

    const pdfFiles = selectedFiles.filter(
      (file) => file.type === "application/pdf"
    );

    if (pdfFiles.length === 0) {
      setStatusMessage("Please select valid PDF files.");
      event.target.value = "";
      return;
    }

    setIsUploading(true);
    setStatusMessage("Uploading documents...");

    try {
      const response = await uploadDocuments(pdfFiles);

      setFiles((previous) => {
        const existingNames = new Set(
          previous.map((file) => file.name)
        );

        const newFiles = pdfFiles.filter(
          (file) => !existingNames.has(file.name)
        );

        return [...previous, ...newFiles];
      });
      setIsIndexed(false);

      setStatusMessage(
        response.data.message || "Documents uploaded successfully!"
      );
    } catch (error) {
      console.error("Upload error:", error);

      if (error.response?.status === 409) {
        setStatusMessage("This document is already uploaded.");
      } else {
        setStatusMessage(
          "Unable to upload documents. Please try again later."
      );}
    } finally {
      setIsUploading(false);
      event.target.value = "";
    }
};



const handleIndexDocuments = async () => {
  if (files.length === 0) return;

  setIsIndexing(true);
  setStatusMessage("Indexing documents. Please wait...");

  try {
    const response = await indexDocuments();

    setIsIndexed(true);

    setStatusMessage(
      response.data.message || "Documents indexed successfully!"
    );
  } catch (error) {
  console.error("Indexing error:", error);

  setStatusMessage(
    "Unable to index documents. Please try again later."
  );
} finally {
    setIsIndexing(false);
  }
};

  const removeFile = (index) => {
    setFiles((previous) =>
      previous.filter((_, i) => i !== index)
    );
  };

  
const handleSend = async () => {
  if (!question.trim() || isThinking) return;

  const userQuestion = question.trim();

  setMessages((previous) => [
    ...previous,
    {
      role: "user",
      content: userQuestion
    }
  ]);

  setQuestion("");
  setIsThinking(true);

  try {
    const response = await askQuestion(userQuestion);
    const data = response.data;

    setMessages((previous) => [
      ...previous,
      {
        role: "assistant",
        content: data.answer || data.message || "No answer was generated.",
        sources: data.sources || []
      }
    ]);
  } catch (error) {
    console.error("Chat request failed:", error);

    setMessages((previous) => [
      ...previous,
      {
        role: "assistant",
        content: "Something went wrong. Please try again later."
      }
    ]);
  } finally {
    setIsThinking(false);
  }
};

const handleNewConversation = () => {
  if (isThinking) return;

  setMessages([]);
  setQuestion("");
};


  return (
    <div className="app-container">

      {/* Sidebar */}
      <aside className="sidebar">

        <div className="brand">
          <div className="brand-icon">
            <ShieldCheck size={23} />
          </div>

          <div>
            <h2>InSure AI</h2>
            <span>Document Intelligence</span>
          </div>

          <button className="icon-button sidebar-collapse">
            <PanelLeftClose size={19} />
          </button>
        </div>

        <button
          className="new-chat-button"
          onClick={handleNewConversation}
          disabled={isThinking}
        >
          <Plus size={18} />
          New conversation
        </button>

        <div className="sidebar-section">
          <span className="section-label">WORKSPACE</span>

          <div className="sidebar-item active">
            <MessageSquare size={17} />
            <span>Insurance Assistant</span>
          </div>

          <div className="sidebar-item">
            <FileText size={17} />
            <span>Documents</span>
            <span className="item-count">{files.length}</span>
          </div>
        </div>

        <div className="sidebar-section documents-section">
          <div className="section-heading">
            <span className="section-label">UPLOADED DOCUMENTS</span>
            <span>{files.length}</span>
          </div>

          {files.length === 0 ? (
            <p className="empty-documents">
              Your uploaded PDFs will appear here.
            </p>
          ) : (
            files.map((file, index) => (
              <div className="document-item" key={`${file.name}-${index}`}>
                <FileText size={17} />

                <span title={file.name}>{file.name}</span>

              
              </div>
            ))
          )}
        </div>

                  {files.length > 0 && (
            <div className="index-section">
              <button
                className="new-chat-button"
                onClick={handleIndexDocuments}
                disabled={isUploading || isIndexing}
              >
                {isIndexing
                  ? "Indexing..."
                  : isIndexed
                  ? "Re-index Documents"
                  : "Index Documents"}
              </button>
            </div>
          )}

          {statusMessage && (
            <p className="upload-status">{statusMessage}</p>
          )}

        <div className="sidebar-bottom">
          <div className="security-card">
            <Shield size={18} />
            <div>
              <strong>Secure workspace</strong>
              <span>Insurance document assistant</span>
            </div>
          </div>

          <div className="profile">
            <div className="profile-avatar">AI</div>
            <div>
              <strong>InSure AI</strong>
              <span>Personal workspace</span>
            </div>
            <ChevronDown size={16} />
          </div>
        </div>
      </aside>

      {/* Main workspace */}
      <main className="main-content">

        <header className="topbar">
          <div className="breadcrumb">
            <span>Workspace</span>
            <span>/</span>
            <strong>Insurance Assistant</strong>
          </div>

          <div className="topbar-status">
            <span className="status-dot"></span>
            AI Assistant
          </div>
        </header>

        <div className="chat-container">

          {messages.length === 0 ? (
            <div className="welcome-screen">

              <div className="welcome-icon">
                <Sparkles size={27} />
              </div>

              <span className="welcome-tag">
                YOUR INSURANCE DOCUMENT ASSISTANT
              </span>

              <h1>
                Understand your
                <span> insurance documents.</span>
              </h1>

              <p className="welcome-description">
                Upload your insurance PDFs and ask questions in natural
                language. Get clear answers backed by document references.
              </p>

              {/* Upload area */}
              <label className="upload-card">
                <input
                  type="file"
                  accept=".pdf,application/pdf"
                  multiple
                  onChange={handleFileUpload}
                />

                <div className="upload-icon">
                  <Upload size={23} />
                </div>

                <strong>Upload insurance documents</strong>

                <span>
                  Drag and drop PDFs or click to browse
                </span>

                <small>PDF files only</small>
              </label>

                            {isUploading && (
                <p className="upload-status">Uploading PDFs...</p>
              )}

              <div className="suggestions-heading">
                <Sparkles size={15} />
                TRY ASKING
              </div>

              <div className="suggestion-grid">
                {[
                  "Does my policy cover fire damage?",
                  "What are the policy exclusions?",
                  "What is the maximum sum insured?",
                  "Explain the claim process."
                ].map((item) => (
                  <button
                    className="suggestion-card"
                    key={item}
                    onClick={() => setQuestion(item)}
                  >
                    {item}
                    <span>↗</span>
                  </button>
                ))}
              </div>

            </div>
          ) : (
            <div className="messages-container">
              {messages.map((message, index) => (
                <div className="message-row" key={index}>
                  <div className="message-avatar">
                    {message.role === "user" ? (
                      <User size={18} />
                    ) : (
                      <Bot size={18} />
                    )}
                  </div>

                  <div className="message-content">
                    <strong>
                      {message.role === "user" ? "You" : "InSure AI"}
                    </strong>
                    <div className="markdown-content">
                      <ReactMarkdown remarkPlugins={[remarkGfm]}>
                        {message.content.replace(/\\([*_#`~>-])/g, "$1")}
                      </ReactMarkdown>
                    </div>
                  </div>
                </div>
              ))}

            {isThinking && (
              <div className="message-row">
                <div className="message-avatar">
                  <Bot size={18} />
                </div>

                <div className="message-content">
                  <strong>InSure AI</strong>
                  <p>Analyzing your insurance documents...</p>
                </div>
              </div>
            )}
            </div>
          )}

          {/* Chat input */}
          <div className="chat-input-area">

            {files.length === 0 && (
              <p className="upload-reminder">
                Upload insurance PDFs to start asking questions.
              </p>
            )}

            <div className="chat-input-box">

              <input
                type="text"
                placeholder="Ask anything about your insurance documents..."
                value={question}
                onChange={(event) => setQuestion(event.target.value)}
                onKeyDown={(event) => {
                  if (event.key === "Enter") handleSend();
                }}
              />

              <label className="attach-button" title="Upload PDFs">
                <input
                  type="file"
                  accept=".pdf,application/pdf"
                  multiple
                  onChange={handleFileUpload}
                />
                <Paperclip size={19} />
              </label>

              <button
                className="send-button"
                onClick={handleSend}
                disabled={!question.trim() || isThinking}
                title="Send message"
              >
                <Send size={18} />
              </button>

            </div>

            <p className="disclaimer">
              InSure AI can make mistakes. Always verify important
              information against your original policy documents.
            </p>
          </div>

        </div>
      </main>
    </div>
  );
}

export default App;
