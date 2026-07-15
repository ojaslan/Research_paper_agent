const apiConfig = {
  auth: "http://127.0.0.1:8000/api/auth",
  literature: "http://127.0.0.1:8001/api/literature/review/",
  summarizer: "http://127.0.0.1:8002/api/summarizer/upload/",
  gap: "http://127.0.0.1:8003/api/gap/analyze/",
  paper: "http://127.0.0.1:8004/api/paper/generate/",
  gateway: "http://127.0.0.1:8005/api/research/full/",
};

const state = {
  token: null,
  user: null,
  currentPaper: null,
};

const getElement = (selector) => document.querySelector(selector);

const setResult = (selector, message) => {
  const target = getElement(selector);
  if (target) target.textContent = message;
};

const jsonHeaders = () => ({ "Content-Type": "application/json" });

const safeValue = (selector) => getElement(selector)?.value?.trim() || "";

const showLoading = (selector) => setResult(selector, "Loading...");

const handleError = (selector, error) => {
  setResult(selector, `❌ ${error?.message || error}`);
};

const getAuthData = () => {
  const token = localStorage.getItem("authToken");
  const user = localStorage.getItem("userData");

  if (!token || !user) return null;

  try {
    return {
      token,
      user: JSON.parse(user),
    };
  } catch {
    return null;
  }
};

const storeAuthData = (token, user) => {
  state.token = token || "temp";
  state.user = user || {};

  localStorage.setItem("authToken", state.token);
  localStorage.setItem("userData", JSON.stringify(state.user));
};

const clearAuthData = () => {
  state.token = null;
  state.user = null;

  localStorage.removeItem("authToken");
  localStorage.removeItem("userData");
};

const parseErrorBody = (body) => {
  if (!body) return "Request failed";

  if (typeof body === "string") return body;

  if (body.detail) return body.detail;
  if (body.error) return body.error;
  if (body.message) return body.message;

  if (typeof body === "object") {
    return Object.entries(body)
      .map(([key, value]) => {
        if (Array.isArray(value)) return `${key}: ${value.join(", ")}`;
        if (typeof value === "object") return `${key}: ${JSON.stringify(value)}`;
        return `${key}: ${value}`;
      })
      .join(" | ");
  }

  return "Request failed";
};

const makeRequest = async (url, options = {}) => {
  const headers = { ...(options.headers || {}) };

  if (state.token && state.token !== "temp") {
    headers.Authorization = `Bearer ${state.token}`;
  }

  const response = await fetch(url, {
    ...options,
    headers,
  });

  const contentType = response.headers.get("content-type") || "";
  let body = null;

  if (contentType.includes("application/json")) {
    body = await response.json();
  } else {
    body = await response.text();
  }

  if (!response.ok) {
    if (body?.code === "token_not_valid") {
      clearAuthData();
    }

    throw new Error(parseErrorBody(body));
  }

  return body;
};

const redirectTo = (path) => {
  window.location.href = path;
};

const logout = () => {
  clearAuthData();
  redirectTo("index.html");
};

const requireAuth = () => {
  const auth = getAuthData();

  if (!auth) {
    redirectTo("index.html");
    return false;
  }

  state.token = auth.token;
  state.user = auth.user;

  return true;
};

const initAuthPage = () => {
  clearAuthData();
};

const initDashboardPage = () => {
  if (!requireAuth()) return;

  const welcome = getElement("#welcome-message");

  if (welcome) {
    const name =
      state.user?.name ||
      state.user?.full_name ||
      state.user?.email ||
      "User";

    welcome.textContent = `Welcome, ${name}`;
  }
};

const initProtectedPage = () => {
  if (getElement("#register-button")) return;
  requireAuth();
};

const registerUser = async () => {
  const name = safeValue("#register-name");
  const email = safeValue("#register-email");
  const password = safeValue("#register-password");

  if (!name || !email || !password) {
    setResult("#auth-result", "Enter full name, email, and password.");
    return;
  }

  storeAuthData("temp", {
    email,
    name,
    full_name: name,
  });

  setResult("#auth-result", "✅ Redirecting...");
  redirectTo("dashboard.html");
};

const runLiteratureReview = async () => {
  const topic = safeValue("#literature-topic");

  if (!topic) {
    setResult("#literature-result", "Enter a topic.");
    return;
  }

  showLoading("#literature-result");

  try {
    const result = await makeRequest(apiConfig.literature, {
      method: "POST",
      headers: jsonHeaders(),
      body: JSON.stringify({
        topic,
        domain: "research",
      }),
    });

    const output =
      result?.review ||
      result?.raw_review ||
      result?.summary ||
      JSON.stringify(result, null, 2);

    setResult("#literature-result", output);
  } catch (error) {
    handleError("#literature-result", error);
  }
};

const runGapFinder = async () => {
  const topic = safeValue("#gap-topic");

  if (!topic) {
    setResult("#gap-result", "Enter a topic.");
    return;
  }

  showLoading("#gap-result");

  try {
    const result = await makeRequest(apiConfig.gap, {
      method: "POST",
      headers: jsonHeaders(),
      body: JSON.stringify({ topic }),
    });

    const output =
      result?.gaps ||
      result?.raw_gaps ||
      result?.analysis ||
      JSON.stringify(result, null, 2);

    setResult("#gap-result", output);
  } catch (error) {
    handleError("#gap-result", error);
  }
};

const generatePaper = async () => {
  const topic = safeValue("#paper-topic");

  if (!topic) {
    setResult("#paper-result", "Enter a topic.");
    return;
  }

  showLoading("#paper-result");

  try {
    const result = await makeRequest(apiConfig.paper, {
      method: "POST",
      headers: jsonHeaders(),
      body: JSON.stringify({ topic }),
    });

    const output =
      result?.paper ||
      result?.raw_paper ||
      result?.content ||
      JSON.stringify(result, null, 2);

    state.currentPaper = output;
    setResult("#paper-result", output);
  } catch (error) {
    handleError("#paper-result", error);
  }
};

const uploadPdf = async () => {
  const fileInput = getElement("#pdf-file");
  const resultBox = getElement("#pdf-result");

  if (!fileInput || !resultBox) return;

  if (!fileInput.files.length) {
    resultBox.innerText = "Please select a PDF file.";
    return;
  }

  resultBox.innerText = "Loading...";

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  try {
    const response = await fetch(apiConfig.summarizer, {
      method: "POST",
      body: formData,
    });

    const data = await response.json();

    if (response.ok) {
      resultBox.innerText = data.summary || "No summary returned.";
    } else {
      resultBox.innerText = `❌ ${data.error || "Upload failed"}`;
    }
  } catch (error) {
    resultBox.innerText = `❌ ${error?.message || "Server error"}`;
  }
};

const runFullGateway = async () => {
  const topic = safeValue("#gateway-topic");

  if (!topic) {
    setResult("#gateway-result", "Enter a topic.");
    return;
  }

  showLoading("#gateway-result");

  try {
    const result = await makeRequest(apiConfig.gateway, {
      method: "POST",
      headers: jsonHeaders(),
      body: JSON.stringify({ topic }),
    });

    setResult("#gateway-result", JSON.stringify(result, null, 2));
  } catch (error) {
    handleError("#gateway-result", error);
  }
};

const wireControls = () => {
  const listeners = [
    ["#register-button", registerUser],
    ["#logout-button", logout],
    ["#literature-button", runLiteratureReview],
    ["#gap-button", runGapFinder],
    ["#paper-button", generatePaper],
    ["#pdf-button", uploadPdf],
    ["#gateway-button", runFullGateway],
  ];

  listeners.forEach(([selector, handler]) => {
    const el = getElement(selector);
    if (el) el.addEventListener("click", handler);
  });
};

window.addEventListener("DOMContentLoaded", () => {
  wireControls();

  if (getElement("#register-button")) {
    initAuthPage();
  } else if (getElement("#welcome-message")) {
    initDashboardPage();
  } else {
    initProtectedPage();
  }
});