// dashboard.js — fetches live data from the Flask REST API and renders charts.

const fmtCurrency = (n) =>
  "₹" + Number(n).toLocaleString("en-IN", { maximumFractionDigits: 0 });

const fmtNumber = (n) => Number(n).toLocaleString("en-IN");

const CHART_COLORS = ["#2DD4BF", "#F5A623", "#6366F1", "#EC4899", "#34D399", "#F87171"];

Chart.defaults.color = "#8A95A3";
Chart.defaults.font.family = "Inter, sans-serif";
Chart.defaults.borderColor = "#2A323D";

async function fetchJSON(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Request failed: ${url}`);
  return res.json();
}

function setKPI(key, value, formatter) {
  const card = document.querySelector(`[data-kpi="${key}"] .kpi-value`);
  if (card) card.textContent = formatter(value);
}

async function loadSummary() {
  const data = await fetchJSON("/api/summary");
  setKPI("total_revenue", data.total_revenue, fmtCurrency);
  setKPI("total_orders", data.total_orders, fmtNumber);
  setKPI("avg_order_value", data.avg_order_value, fmtCurrency);
  setKPI("total_units", data.total_units, fmtNumber);
}

async function loadTrendChart() {
  const data = await fetchJSON("/api/sales-trend");
  const ctx = document.getElementById("trendChart");
  new Chart(ctx, {
    type: "line",
    data: {
      labels: data.map((d) => d.month),
      datasets: [
        {
          label: "Revenue",
          data: data.map((d) => d.revenue),
          borderColor: "#2DD4BF",
          backgroundColor: "rgba(45, 212, 191, 0.1)",
          fill: true,
          tension: 0.35,
          pointRadius: 0,
          borderWidth: 2,
        },
      ],
    },
    options: {
      responsive: true,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { display: false } },
        y: { grid: { color: "#1B222B" }, ticks: { callback: (v) => fmtCurrency(v) } },
      },
    },
  });
}

async function loadRegionChart() {
  const data = await fetchJSON("/api/sales-by-region");
  const ctx = document.getElementById("regionChart");
  new Chart(ctx, {
    type: "doughnut",
    data: {
      labels: data.map((d) => d.region),
      datasets: [
        {
          data: data.map((d) => d.revenue),
          backgroundColor: CHART_COLORS,
          borderWidth: 0,
        },
      ],
    },
    options: {
      responsive: true,
      cutout: "65%",
      plugins: { legend: { position: "bottom", labels: { boxWidth: 10, padding: 14, font: { size: 11 } } } },
    },
  });
}

async function loadCategoryChart() {
  const data = await fetchJSON("/api/sales-by-category");
  const ctx = document.getElementById("categoryChart");
  new Chart(ctx, {
    type: "bar",
    data: {
      labels: data.map((d) => d.category),
      datasets: [
        {
          label: "Revenue",
          data: data.map((d) => d.revenue),
          backgroundColor: "#2DD4BF",
          borderRadius: 5,
          maxBarThickness: 28,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { color: "#1B222B" }, ticks: { callback: (v) => fmtCurrency(v) } },
        y: { grid: { display: false } },
      },
    },
  });
}

async function loadTopProducts() {
  const data = await fetchJSON("/api/top-products");
  const tbody = document.querySelector("#productTable tbody");
  tbody.innerHTML = data
    .map(
      (p) => `
      <tr>
        <td>${p.product}</td>
        <td style="color:var(--text-muted)">${p.category}</td>
        <td>${fmtNumber(p.units)}</td>
        <td>${fmtCurrency(p.revenue)}</td>
      </tr>`
    )
    .join("");
}

async function init() {
  try {
    await Promise.all([
      loadSummary(),
      loadTrendChart(),
      loadRegionChart(),
      loadCategoryChart(),
      loadTopProducts(),
    ]);
    document.getElementById("last-updated").textContent =
      "Live · " + new Date().toLocaleString("en-IN", { hour: "2-digit", minute: "2-digit" });
  } catch (err) {
    document.getElementById("last-updated").textContent = "Error loading data";
    console.error(err);
  }
}

init();
