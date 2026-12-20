function getAuthHeader() {
    const username = prompt("Enter username:");

    if (username === null) {
        throw new Error("Authentication cancelled");
    }

    const password = prompt("Enter password:");

    if (password === null) {
        throw new Error("Authentication cancelled");
    }

    return "Basic " + btoa(username + ":" + password);
}


async function loadDashboard() {
    const company = document.getElementById("company").value
        .trim().toLowerCase();

    const year = document.getElementById("year").value;
    const status = document.getElementById("status");

    status.textContent = "Loading financial metrics...";

    document.getElementById("metrics").replaceChildren();
    document.getElementById("risk-factors").replaceChildren();
    document.getElementById("growth-drivers").replaceChildren();

    try {
        const response = await fetch(
            `/dashboard?company=${encodeURIComponent(company)}&year=${encodeURIComponent(year)}`
        );

        if (!response.ok) {
            throw new Error("Financial metrics not found");
        }

        const data = await response.json();

        displayMetrics(data);

        displayList("risk-factors", data.risk_factors);
        displayList("growth-drivers", data.growth_drivers);

        status.textContent = "Dashboard loaded successfully";

    } catch (error) {
        status.textContent = error.message;
    }
}

function displayMetrics(data) {
    const fields = {
        revenue: "Revenue",
        net_income: "Net Income",
        operating_income: "Operating Income",
        cash_flow: "Operating Cash Flow",
        total_assets: "Total Assets",
        total_liabilities: "Total Liabilities"
    };

    const container = document.getElementById("metrics");

    container.replaceChildren();

    for (const [key, label] of Object.entries(fields)) {
        const card = document.createElement("div");
        card.className = "metric-card";

        const heading = document.createElement("h3");
        heading.textContent = label;

        const value = document.createElement("p");
        value.textContent = data[key] ?? "Not available";

        card.append(heading, value);
        container.appendChild(card);
    }
}

function displayList(id, items) {
    const list = document.getElementById(id);

    list.replaceChildren();

    if (!items) return;

    if (!Array.isArray(items)) {
        items = [items];
    }

    for (const item of items) {
        const li = document.createElement("li");
        li.textContent = item;
        list.appendChild(li);
    }
}

async function readResponse(response) {
    const text = await response.text();

    let data;

    try {
        data = JSON.parse(text);
    } catch {
        throw new Error(
            `Server returned an unexpected response (${response.status})`
        );
    }

    if (!response.ok) {
        throw new Error(
            data.detail || "Request failed"
        );
    }

    return data;
}


async function waitForJob(jobId, authHeader, status) {

    const maxAttempts = 180;

    for (let attempt = 0; attempt < maxAttempts; attempt++) {

        await new Promise(
            resolve => setTimeout(resolve, 5000)
        );

        const response = await fetch(`/jobs/${jobId}`, {
            headers: {
                "Authorization": authHeader
            },
            cache: "no-store"
        });

        const job = await readResponse(response);

        if (job.status === "completed") {
            return job;
        }

        if (job.status === "failed") {
            throw new Error(job.message);
        }

        const elapsed = (attempt + 1) * 5;

        status.textContent =
            `Processing report... (${elapsed} seconds)`;
    }

    throw new Error(
        "Polling timed out. The report may still be processing."
    );
}

async function uploadReport() {

    const file = document.getElementById("pdf-file").files[0];
    const status = document.getElementById("upload-status");
    const button = document.getElementById("upload-button");

    if (!file) {
        status.textContent = "Please select a PDF file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    button.disabled = true;
    status.textContent = "Uploading report...";

    try {
        const authHeader = getAuthHeader();

        const response = await fetch("/upload", {
            method: "POST",
            headers: {
                "Authorization": authHeader
            },
            body: formData
        });

        const data = await readResponse(response);

        status.textContent = "Report accepted. Processing...";

        const job = await waitForJob(
            data.job_id,
            authHeader,
            status
        );

        status.textContent = job.message;

        const [company, year] = file.name
            .replace(/\.pdf$/i, "").split("_");

        document.getElementById("company").value = company;
        document.getElementById("year").value = year;

        await loadDashboard();

    } catch (error) {
        status.textContent = error.message;
    } finally {
        button.disabled = false;
    }
}
async function askQuestion() {
    const input = document.getElementById("question");
    const question = input.value.trim();

    const company = document.getElementById("company")
        .value.trim().toLowerCase();

    const year = Number(document.getElementById("year").value);
    const button = document.getElementById("chat-button");

    if (!question || !company || !year) return;

    addMessage(
        `You (${company}, ${year}): ${question}`,
        "user-message"
    );

    input.value = "";
    button.disabled = true;

    const loading = addMessage(
        "Analyzing annual report...",
        "ai-message"
    );

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": getAuthHeader()
            },
            body: JSON.stringify({
                question: question,
                company: company,
                year: year
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        loading.textContent = "AI Analyst: " + data.answer;

    } catch (error) {
        loading.textContent = error.message;
    } finally {
        button.disabled = false;
    }
}

function addMessage(message, className) {
    const history = document.getElementById("chat-history");

    const div = document.createElement("div");

    div.className = "chat-message " + className;
    div.textContent = message;

    history.appendChild(div);

    return div;
}