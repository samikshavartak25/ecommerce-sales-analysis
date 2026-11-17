/**
 * E-Commerce Sales & Logistics Analytics Dashboard - Frontend Logic
 * Author: Samiksha Prashant Vartak
 */

let allOrders = [];
let filteredOrders = [];
let currentPage = 1;
const PAGE_SIZE = 25;
let currentQuickFilter = 'all';

// Chart instances
let chartMonthlyInstance = null;
let chartCategoryInstance = null;
let chartDeliveryInstance = null;
let chartPaymentInstance = null;

// DOM Elements
const kpiDeliveredRev = document.getElementById('kpiDeliveredRev');
const kpiGrossRev = document.getElementById('kpiGrossRev');
const kpiTotalOrders = document.getElementById('kpiTotalOrders');
const kpiUnitsSold = document.getElementById('kpiUnitsSold');
const kpiAOV = document.getElementById('kpiAOV');
const kpiAvgDelivery = document.getElementById('kpiAvgDelivery');
const kpiOnTimeSLA = document.getElementById('kpiOnTimeSLA');
const kpiCodRisk = document.getElementById('kpiCodRisk');

const filterCategory = document.getElementById('filterCategory');
const filterMonth = document.getElementById('filterMonth');
const filterPayment = document.getElementById('filterPayment');
const filterStatus = document.getElementById('filterStatus');
const filterSearch = document.getElementById('filterSearch');
const btnResetFilters = document.getElementById('btnResetFilters');

const tableBody = document.getElementById('tableBody');
const tablePaginationInfo = document.getElementById('tablePaginationInfo');
const currentPageIndicator = document.getElementById('currentPageIndicator');
const btnPrevPage = document.getElementById('btnPrevPage');
const btnNextPage = document.getElementById('btnNextPage');
const btnExportCSV = document.getElementById('btnExportCSV');

const reportModal = document.getElementById('reportModal');
const btnOpenReport = document.getElementById('btnOpenReport');
const btnCloseReport = document.getElementById('btnCloseReport');
const btnPrintReport = document.getElementById('btnPrintReport');

const devProfileModal = document.getElementById('devProfileModal');
const btnDeveloperProfile = document.getElementById('btnDeveloperProfile');
const btnCloseDevProfile = document.getElementById('btnCloseDevProfile');
const btnCloseDevProfile2 = document.getElementById('btnCloseDevProfile2');

// Quick filter counters
const countAll = document.getElementById('countAll');
const countDelivered = document.getElementById('countDelivered');
const countDelayed = document.getElementById('countDelayed');
const countCod = document.getElementById('countCod');
const countIssues = document.getElementById('countIssues');

// Initialize Dashboard
document.addEventListener('DOMContentLoaded', async () => {
  if (window.ECOMMERCE_DATA && Array.isArray(window.ECOMMERCE_DATA)) {
    allOrders = window.ECOMMERCE_DATA;
    initApp();
  } else {
    try {
      const response = await fetch('ecommerce_data.json');
      allOrders = await response.json();
      initApp();
    } catch (err) {
      console.error('Failed to load ecommerce data:', err);
    }
  }
});

function initApp() {
  filteredOrders = [...allOrders];
  setupEventListeners();
  updateQuickCounts();
  applyFilters();
}

function setupEventListeners() {
  [filterCategory, filterMonth, filterPayment, filterStatus].forEach(el => {
    el.addEventListener('change', () => {
      currentPage = 1;
      applyFilters();
    });
  });

  filterSearch.addEventListener('input', () => {
    currentPage = 1;
    applyFilters();
  });

  btnResetFilters.addEventListener('click', () => {
    filterCategory.value = 'ALL';
    filterMonth.value = 'ALL';
    filterPayment.value = 'ALL';
    filterStatus.value = 'ALL';
    filterSearch.value = '';
    currentQuickFilter = 'all';
    document.querySelectorAll('.quick-filter-btn').forEach(b => b.classList.remove('active'));
    document.querySelector('.quick-filter-btn[data-filter="all"]').classList.add('active');
    currentPage = 1;
    applyFilters();
  });

  // Quick filter buttons
  document.querySelectorAll('.quick-filter-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.quick-filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentQuickFilter = btn.dataset.filter;
      currentPage = 1;
      applyFilters();
    });
  });

  // Pagination buttons
  btnPrevPage.addEventListener('click', () => {
    if (currentPage > 1) {
      currentPage--;
      renderTable();
    }
  });

  btnNextPage.addEventListener('click', () => {
    const totalPages = Math.ceil(filteredOrders.length / PAGE_SIZE);
    if (currentPage < totalPages) {
      currentPage++;
      renderTable();
    }
  });

  // Modals
  btnOpenReport.addEventListener('click', () => reportModal.classList.add('open'));
  btnCloseReport.addEventListener('click', () => reportModal.classList.remove('open'));
  reportModal.addEventListener('click', (e) => {
    if (e.target === reportModal) reportModal.classList.remove('open');
  });
  btnPrintReport.addEventListener('click', () => window.print());

  btnDeveloperProfile.addEventListener('click', () => devProfileModal.classList.add('open'));
  btnCloseDevProfile.addEventListener('click', () => devProfileModal.classList.remove('open'));
  btnCloseDevProfile2.addEventListener('click', () => devProfileModal.classList.remove('open'));
  devProfileModal.addEventListener('click', (e) => {
    if (e.target === devProfileModal) devProfileModal.classList.remove('open');
  });

  // Export CSV
  btnExportCSV.addEventListener('click', exportToCSV);
}

function updateQuickCounts() {
  countAll.textContent = allOrders.length;
  countDelivered.textContent = allOrders.filter(o => o.order_status === 'Delivered').length;
  countDelayed.textContent = allOrders.filter(o => o.delivery_status === 'Delayed').length;
  countCod.textContent = allOrders.filter(o => o.payment_method === 'Cash on Delivery').length;
  countIssues.textContent = allOrders.filter(o => o.order_status === 'Returned' || o.order_status === 'Cancelled').length;
}

function applyFilters() {
  const cat = filterCategory.value;
  const month = filterMonth.value;
  const pay = filterPayment.value;
  const status = filterStatus.value;
  const query = filterSearch.value.trim().toLowerCase();

  filteredOrders = allOrders.filter(o => {
    // Dropdown filters
    if (cat !== 'ALL' && o.category !== cat) return false;
    if (month === 'FESTIVE') {
      if (o.order_month !== '2024-10' && o.order_month !== '2024-11') return false;
    } else if (month !== 'ALL' && o.order_month !== month) {
      return false;
    }
    if (pay !== 'ALL' && o.payment_method !== pay) return false;
    if (status !== 'ALL' && o.order_status !== status) return false;

    // Quick filter bar
    if (currentQuickFilter === 'delivered' && o.order_status !== 'Delivered') return false;
    if (currentQuickFilter === 'delayed' && o.delivery_status !== 'Delayed') return false;
    if (currentQuickFilter === 'cod' && o.payment_method !== 'Cash on Delivery') return false;
    if (currentQuickFilter === 'issues' && o.order_status !== 'Returned' && o.order_status !== 'Cancelled') return false;

    // Search query
    if (query) {
      const matchId = o.order_id.toLowerCase().includes(query);
      const matchCust = o.customer_name.toLowerCase().includes(query);
      const matchProd = o.product_name.toLowerCase().includes(query);
      const matchState = o.customer_state.toLowerCase().includes(query);
      if (!matchId && !matchCust && !matchProd && !matchState) return false;
    }

    return true;
  });

  updateKPIs();
  renderCharts();
  renderTable();
}

function formatINR(val) {
  return '₹' + Number(val).toLocaleString('en-IN');
}

function updateKPIs() {
  const total = filteredOrders.length;
  kpiTotalOrders.textContent = total.toLocaleString('en-IN');

  if (total === 0) {
    kpiDeliveredRev.textContent = '₹0';
    kpiGrossRev.textContent = 'Gross: ₹0';
    kpiUnitsSold.textContent = '0 units sold';
    kpiAOV.textContent = '₹0';
    kpiAvgDelivery.textContent = '0 Days';
    kpiOnTimeSLA.textContent = '0% On-Time';
    kpiCodRisk.textContent = '0%';
    return;
  }

  const deliveredOrders = filteredOrders.filter(o => o.order_status === 'Delivered');
  const deliveredRevenue = deliveredOrders.reduce((acc, o) => acc + o.net_revenue, 0);
  const grossRevenue = filteredOrders.reduce((acc, o) => acc + o.net_revenue, 0);
  const unitsSold = filteredOrders.reduce((acc, o) => acc + o.quantity, 0);

  kpiDeliveredRev.textContent = formatINR(deliveredRevenue);
  kpiGrossRev.textContent = `Gross booked: ${formatINR(grossRevenue)}`;
  kpiUnitsSold.textContent = `${unitsSold.toLocaleString('en-IN')} units sold`;

  const aov = total > 0 ? Math.round(grossRevenue / total) : 0;
  kpiAOV.textContent = formatINR(aov);

  // Delivery Lead Time
  const deliveredWithTime = deliveredOrders.filter(o => o.delivery_time_days > 0);
  const avgDays = deliveredWithTime.length > 0 
    ? (deliveredWithTime.reduce((acc, o) => acc + o.delivery_time_days, 0) / deliveredWithTime.length).toFixed(2)
    : '0';
  kpiAvgDelivery.textContent = `${avgDays} Days`;

  const onTimeCount = deliveredOrders.filter(o => o.delivery_status === 'On-Time').length;
  const onTimeRate = deliveredOrders.length > 0 
    ? ((onTimeCount / deliveredOrders.length) * 100).toFixed(1) 
    : '0';
  kpiOnTimeSLA.textContent = `${onTimeRate}% On-Time SLA`;

  // COD Risk
  const codOrders = filteredOrders.filter(o => o.payment_method === 'Cash on Delivery');
  const codFailed = codOrders.filter(o => o.order_status === 'Returned' || o.order_status === 'Cancelled').length;
  const codRiskPct = codOrders.length > 0 ? ((codFailed / codOrders.length) * 100).toFixed(1) : '0';
  kpiCodRisk.textContent = `${codRiskPct}%`;
}

function renderCharts() {
  renderMonthlyChart();
  renderCategoryChart();
  renderDeliveryChart();
  renderPaymentChart();
}

function renderMonthlyChart() {
  const ctx = document.getElementById('chartMonthlyRevenue').getContext('2d');
  if (chartMonthlyInstance) chartMonthlyInstance.destroy();

  const months = ['2024-01', '2024-02', '2024-03', '2024-04', '2024-05', '2024-06', '2024-07', '2024-08', '2024-09', '2024-10', '2024-11', '2024-12'];
  const monthLabels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct (Festive)', 'Nov (Diwali)', 'Dec'];

  const revData = months.map(m => {
    return filteredOrders
      .filter(o => o.order_month === m && o.order_status === 'Delivered')
      .reduce((acc, o) => acc + o.net_revenue, 0);
  });

  const orderData = months.map(m => {
    return filteredOrders.filter(o => o.order_month === m).length;
  });

  chartMonthlyInstance = new Chart(ctx, {
    type: 'line',
    data: {
      labels: monthLabels,
      datasets: [
        {
          label: 'Delivered Revenue (₹)',
          data: revData,
          borderColor: '#0284c7',
          backgroundColor: 'rgba(2, 132, 199, 0.12)',
          fill: true,
          tension: 0.35,
          yAxisID: 'y'
        },
        {
          label: 'Order Volume',
          data: orderData,
          type: 'bar',
          backgroundColor: '#94a3b8',
          borderRadius: 4,
          yAxisID: 'y1'
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: {
          beginAtZero: true,
          title: { display: true, text: 'Net Revenue (₹)' },
          ticks: { callback: v => '₹' + (v >= 100000 ? (v/100000).toFixed(1) + 'L' : (v/1000).toFixed(0) + 'k') }
        },
        y1: {
          beginAtZero: true,
          position: 'right',
          grid: { drawOnChartArea: false },
          title: { display: true, text: 'Order Count' }
        }
      }
    }
  });
}

function renderCategoryChart() {
  const ctx = document.getElementById('chartCategories').getContext('2d');
  if (chartCategoryInstance) chartCategoryInstance.destroy();

  const categories = ['Home & Kitchen', 'Electronics', 'Sports & Fitness', 'Fashion & Apparel', 'Beauty & Personal Care'];

  const revenues = categories.map(c => {
    return filteredOrders
      .filter(o => o.category === c && o.order_status === 'Delivered')
      .reduce((acc, o) => acc + o.net_revenue, 0);
  });

  const units = categories.map(c => {
    return filteredOrders
      .filter(o => o.category === c)
      .reduce((acc, o) => acc + o.quantity, 0);
  });

  chartCategoryInstance = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: categories,
      datasets: [
        {
          label: 'Delivered Revenue (₹)',
          data: revenues,
          backgroundColor: '#0284c7',
          borderRadius: 6,
          yAxisID: 'y'
        },
        {
          label: 'Units Sold',
          data: units,
          backgroundColor: '#10b981',
          borderRadius: 6,
          yAxisID: 'y1'
        }
      ]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: {
          beginAtZero: true,
          title: { display: true, text: 'Delivered Revenue (₹)' },
          ticks: { callback: v => '₹' + (v >= 100000 ? (v/100000).toFixed(1) + 'L' : v) }
        },
        y1: {
          beginAtZero: true,
          position: 'right',
          grid: { drawOnChartArea: false },
          title: { display: true, text: 'Units Sold' }
        }
      }
    }
  });
}

function renderDeliveryChart() {
  const ctx = document.getElementById('chartDeliveryLeadTime').getContext('2d');
  if (chartDeliveryInstance) chartDeliveryInstance.destroy();

  const daysBuckets = ['2 Days', '3 Days', '4 Days (SLA)', '5 Days', '6 Days', '7+ Days'];
  const deliveredOrders = filteredOrders.filter(o => o.order_status === 'Delivered');

  const counts = [
    deliveredOrders.filter(o => o.delivery_time_days <= 2).length,
    deliveredOrders.filter(o => o.delivery_time_days === 3).length,
    deliveredOrders.filter(o => o.delivery_time_days === 4).length,
    deliveredOrders.filter(o => o.delivery_time_days === 5).length,
    deliveredOrders.filter(o => o.delivery_time_days === 6).length,
    deliveredOrders.filter(o => o.delivery_time_days >= 7).length,
  ];

  chartDeliveryInstance = new Chart(ctx, {
    type: 'bar',
    data: {
      labels: daysBuckets,
      datasets: [{
        label: 'Order Shipments',
        data: counts,
        backgroundColor: [
          '#10b981', // 2 Days (Green)
          '#10b981', // 3 Days (Green)
          '#0284c7', // 4 Days SLA (Blue)
          '#f59e0b', // 5 Days (Amber)
          '#f97316', // 6 Days (Orange)
          '#ef4444'  // 7+ Days (Red)
        ],
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: { beginAtZero: true, title: { display: true, text: 'Number of Orders' } }
      }
    }
  });
}

function renderPaymentChart() {
  const ctx = document.getElementById('chartPaymentRisk').getContext('2d');
  if (chartPaymentInstance) chartPaymentInstance.destroy();

  const methods = ['UPI', 'Credit Card', 'Cash on Delivery', 'Debit Card', 'Net Banking'];
  const counts = methods.map(m => filteredOrders.filter(o => o.payment_method === m).length);

  chartPaymentInstance = new Chart(ctx, {
    type: 'doughnut',
    data: {
      labels: methods,
      datasets: [{
        data: counts,
        backgroundColor: [
          '#0284c7', // UPI (Blue)
          '#6366f1', // Credit Card (Indigo)
          '#ef4444', // COD (Red Risk)
          '#10b981', // Debit Card (Green)
          '#f59e0b'  // Net Banking (Amber)
        ],
        hoverOffset: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: 'right' }
      }
    }
  });
}

function renderTable() {
  const total = filteredOrders.length;
  const totalPages = Math.ceil(total / PAGE_SIZE) || 1;

  if (currentPage > totalPages) currentPage = totalPages;

  const startIdx = (currentPage - 1) * PAGE_SIZE;
  const endIdx = Math.min(startIdx + PAGE_SIZE, total);
  const pageItems = filteredOrders.slice(startIdx, endIdx);

  tablePaginationInfo.textContent = total > 0 
    ? `Showing ${startIdx + 1} to ${endIdx} of ${total} orders`
    : `No records found matching filters`;

  currentPageIndicator.textContent = `Page ${currentPage} of ${totalPages}`;
  btnPrevPage.disabled = currentPage <= 1;
  btnNextPage.disabled = currentPage >= totalPages;

  let html = '';
  pageItems.forEach(o => {
    const statusBadge = o.order_status === 'Delivered' 
      ? 'badge-status-delivered' 
      : (o.order_status === 'Cancelled' ? 'badge-status-cancelled' : 'badge-status-returned');
    
    const punctualityBadge = o.delivery_status === 'On-Time'
      ? 'badge-delivery-ontime'
      : (o.delivery_status === 'Delayed' ? 'badge-delivery-delayed' : 'text-muted');

    html += `
      <tr>
        <td><strong>${o.order_id}</strong></td>
        <td>${o.order_date}</td>
        <td>${o.customer_name}</td>
        <td>${o.customer_state}</td>
        <td>${o.category}</td>
        <td>${o.product_name}</td>
        <td>${o.quantity}</td>
        <td>₹${o.unit_price}</td>
        <td>${o.discount_pct}%</td>
        <td><strong>₹${o.net_revenue}</strong></td>
        <td><span class="${o.payment_method === 'Cash on Delivery' ? 'text-danger' : ''}">${o.payment_method}</span></td>
        <td>${o.courier_partner}</td>
        <td>${o.delivery_time_days > 0 ? o.delivery_time_days + ' Days' : '-'}</td>
        <td><span class="${statusBadge}">${o.order_status}</span></td>
        <td><span class="${punctualityBadge}">${o.delivery_status}</span></td>
        <td>${o.customer_rating > 0 ? '⭐ ' + o.customer_rating : '-'}</td>
      </tr>
    `;
  });

  tableBody.innerHTML = html || '<tr><td colspan="16" style="text-align:center; padding: 24px;">No orders found matching current filters.</td></tr>';
}

function exportToCSV() {
  if (!filteredOrders.length) {
    alert('No data to export!');
    return;
  }

  const headers = Object.keys(filteredOrders[0]);
  const rows = filteredOrders.map(o => headers.map(h => `"${String(o[h]).replace(/"/g, '""')}"`).join(','));
  const csvContent = [headers.join(','), ...rows].join('\n');

  const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `ecommerce_orders_filtered_${Date.now()}.csv`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}
