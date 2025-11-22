// ------------------------
// Example Bar Chart
// ------------------------

const labels = window.chartLabels;
const data = window.chartData;

const barCtx = document.getElementById('myBarChart');

new Chart(barCtx, {
    type: 'bar',
    data: {
        labels: labels,
        datasets: [{
            label: "Facts Added Per Day",
            data: data,
            borderWidth: 1
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: { beginAtZero: true }
        }
    }
});


const lineCtx = document.getElementById('myLineChart');

new Chart(lineCtx, {
    type: 'line',
    data: {
        labels: labels,
        datasets: [{
            label: 'Facts Added Per Day',
            data: data,
            fill: false,
            tension: 0.3,
            borderWidth: 2
        }]
    },
    options: {
        responsive: true
    }
});
