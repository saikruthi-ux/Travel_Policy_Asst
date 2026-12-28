const askBtn = document.getElementById("ask-btn");
const clearBtn = document.getElementById("clear-btn");
const empInput = document.getElementById("employee-id");
const qInput = document.getElementById("question");
const errorBox = document.getElementById("error-box");
const responseCard = document.getElementById("response-card");
const answerText = document.getElementById("answer-text");
const sourceText = document.getElementById("source-text");
const actionText = document.getElementById("action-text");
const historyList = document.getElementById("history-list");

function renderHistory(history) {
  historyList.innerHTML = "";

  if (!history || history.length === 0) {
    const empty = document.createElement("div");
    empty.className = "empty-history";
    empty.innerHTML = `
      <span>✧</span>
      <p>Your conversation will appear here.</p>
      <small>Start by asking the assistant a question.</small>
    `;
    historyList.appendChild(empty);
    return;
  }

  history.forEach(item => {
    const div = document.createElement("div");
    div.className = `msg ${item.role}`;

    const heading = document.createElement("strong");
    heading.textContent = item.role === "user" ? "You: " : "Assistant: ";

    const content = document.createElement("span");
    content.textContent = item.content;

    div.appendChild(heading);
    div.appendChild(content);
    historyList.appendChild(div);
  });
}

askBtn.addEventListener("click", async () => {
  errorBox.classList.add("hidden");

  const question = qInput.value.trim();
  const employee_id = empInput.value.trim();

  if (!question) {
    errorBox.textContent = "Please enter a question.";
    errorBox.classList.remove("hidden");
    qInput.focus();
    return;
  }

  askBtn.disabled = true;
  askBtn.textContent = "Thinking...";

  try {
    const res = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ employee_id, question }),
    });

    const data = await res.json();

    if (!res.ok) {
      errorBox.textContent = data.error || "Request failed.";
      errorBox.classList.remove("hidden");
      return;
    }

    answerText.textContent = data.answer;
    sourceText.textContent = data.source || "N/A";
    actionText.textContent = data.action || "N/A";

    responseCard.classList.remove("hidden");
    renderHistory(data.history);

    qInput.value = "";
  } catch (err) {
    errorBox.textContent = "Network error. Please try again.";
    errorBox.classList.remove("hidden");
  } finally {
    askBtn.disabled = false;
    askBtn.innerHTML = 'Ask Assistant <span>→</span>';
  }
});

clearBtn.addEventListener("click", async () => {
  clearBtn.disabled = true;

  try {
    const res = await fetch("/clear", { method: "POST" });

    if (!res.ok) {
      throw new Error("Unable to clear history.");
    }

    historyList.innerHTML = "";
    renderHistory([]);
    responseCard.classList.add("hidden");
    errorBox.classList.add("hidden");
  } catch (err) {
    errorBox.textContent = "Could not clear history. Please try again.";
    errorBox.classList.remove("hidden");
  } finally {
    clearBtn.disabled = false;
  }
});

qInput.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    askBtn.click();
  }
});
