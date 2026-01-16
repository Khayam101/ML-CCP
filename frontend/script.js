/**
 * Stock Price Predictor - Frontend JavaScript
 * Handles API calls and UI interactions
 */

// Configuration
const API_BASE_URL = 'http://127.0.0.1:5000';
const ENDPOINTS = {
    PREDICT: `${API_BASE_URL}/predict`,
    HEALTH: `${API_BASE_URL}/health`
};

// DOM Elements
const stockSymbolInput = document.getElementById('stockSymbol');
const predictBtn = document.getElementById('predictBtn');
const sampleButtons = document.querySelectorAll('.btn-sample');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const loadingSection = document.getElementById('loadingSection');

// Initialize event listeners
document.addEventListener('DOMContentLoaded', () => {
    initializeEventListeners();
    checkAPIHealth();
});

/**
 * Initialize all event listeners
 */
function initializeEventListeners() {
    // Predict button click
    predictBtn.addEventListener('click', handlePredictClick);

    // Enter key in input field
    stockSymbolInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            handlePredictClick();
        }
    });

    // Sample stock buttons
    sampleButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            const symbol = e.target.dataset.symbol;
            stockSymbolInput.value = symbol;
            performPrediction(symbol);
        });
    });

    // Auto-uppercase input
    stockSymbolInput.addEventListener('input', (e) => {
        e.target.value = e.target.value.toUpperCase();
    });
}

/**
 * Handle predict button click
 */
function handlePredictClick() {
    const symbol = stockSymbolInput.value.trim();

    // Validation
    if (!symbol) {
        showError('Please enter a stock symbol');
        return;
    }

    if (symbol.length > 5 || !symbol.match(/^[A-Z]+$/)) {
        showError('Invalid stock symbol format. Use 1-5 letters (e.g., AAPL)');
        return;
    }

    performPrediction(symbol);
}

/**
 * Perform the prediction API call
 * @param {string} symbol - Stock symbol
 */
async function performPrediction(symbol) {
    try {
        // Show loading state
        showLoading();
        hideError();
        hideResults();

        // Disable button during request
        predictBtn.disabled = true;

        // Make API request
        const response = await fetch(ENDPOINTS.PREDICT, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ symbol: symbol })
        });

        // Parse response
        const data = await response.json();

        // Hide loading
        hideLoading();
        predictBtn.disabled = false;

        // Handle response
        if (response.ok && data.status === 'success') {
            displayResults(data);
        } else {
            const errorMessage = data.message || 'Failed to get prediction. Please try again.';
            showError(errorMessage);
        }

    } catch (error) {
        hideLoading();
        predictBtn.disabled = false;

        console.error('Error:', error);

        if (error.message.includes('fetch')) {
            showError(
                '❌ Cannot connect to backend. Make sure Flask server is running on http://127.0.0.1:5000'
            );
        } else {
            showError('An error occurred. Please try again.');
        }
    }
}

/**
 * Display prediction results
 * @param {object} data - API response data
 */
function displayResults(data) {
    const {
        symbol,
        current_price,
        predicted_price,
        price_change,
        price_change_percent,
        prediction_date
    } = data;

    // Update result elements
    document.getElementById('resultSymbol').textContent = `Stock: ${symbol}`;
    document.getElementById('currentPrice').textContent = `$${current_price.toFixed(2)}`;
    document.getElementById('predictedPrice').textContent = `$${predicted_price.toFixed(2)}`;

    // Price change with color
    const priceChangeElement = document.getElementById('priceChange');
    priceChangeElement.textContent = `$${price_change.toFixed(2)}`;
    updateElementColor(priceChangeElement, price_change);

    // Percentage change with color
    const changePercentElement = document.getElementById('changePercent');
    changePercentElement.textContent = `${price_change_percent > 0 ? '+' : ''}${price_change_percent.toFixed(2)}%`;
    updateElementColor(changePercentElement, price_change_percent);

    // Prediction date
    document.getElementById('predictionDate').textContent = prediction_date;

    // Update status message
    const statusElement = document.getElementById('predictionStatus');
    
    // Check if demo mode is active
    const demoMode = data.demo_mode ? ' (Demo Data)' : '';
    
    if (price_change >= 0) {
        statusElement.innerHTML = `✅ Model predicts a <strong>price increase</strong> of $${Math.abs(price_change).toFixed(2)} (${Math.abs(price_change_percent).toFixed(2)}%)${demoMode}`;
        statusElement.style.background = '#ecfdf5';
        statusElement.style.borderColor = '#86efac';
        statusElement.style.color = '#166534';
    } else {
        statusElement.innerHTML = `📉 Model predicts a <strong>price decrease</strong> of $${Math.abs(price_change).toFixed(2)} (${Math.abs(price_change_percent).toFixed(2)}%)${demoMode}`;
        statusElement.style.background = '#fef2f2';
        statusElement.style.borderColor = '#fecaca';
        statusElement.style.color = '#991b1b';
    }

    // Show results section
    showResults();
}

/**
 * Update element color based on value
 * @param {HTMLElement} element - DOM element to update
 * @param {number} value - Value to determine color
 */
function updateElementColor(element, value) {
    element.classList.remove('positive', 'negative', 'neutral');

    if (value > 0) {
        element.classList.add('positive');
    } else if (value < 0) {
        element.classList.add('negative');
    } else {
        element.classList.add('neutral');
    }
}

/**
 * Show results section
 */
function showResults() {
    resultsSection.classList.remove('hidden');
    resultsSection.classList.add('visible');
}

/**
 * Hide results section
 */
function hideResults() {
    resultsSection.classList.add('hidden');
    resultsSection.classList.remove('visible');
}

/**
 * Show error message
 * @param {string} message - Error message to display
 */
function showError(message) {
    document.getElementById('errorMessage').textContent = message;
    errorSection.classList.remove('hidden');
    errorSection.classList.add('visible');
}

/**
 * Hide error section
 */
function hideError() {
    errorSection.classList.add('hidden');
    errorSection.classList.remove('visible');
}

/**
 * Show loading indicator
 */
function showLoading() {
    loadingSection.classList.remove('hidden');
    loadingSection.classList.add('visible');
}

/**
 * Hide loading indicator
 */
function hideLoading() {
    loadingSection.classList.add('hidden');
    loadingSection.classList.remove('visible');
}

/**
 * Check API health on page load
 */
async function checkAPIHealth() {
    try {
        const response = await fetch(ENDPOINTS.HEALTH);

        if (!response.ok) {
            console.warn('API health check failed');
        }
    } catch (error) {
        console.warn('Cannot reach backend API:', error.message);
    }
}

/**
 * Format currency value
 * @param {number} value - Value to format
 * @returns {string} Formatted currency string
 */
function formatCurrency(value) {
    return `$${value.toFixed(2)}`;
}

/**
 * Format percentage value
 * @param {number} value - Value to format
 * @returns {string} Formatted percentage string
 */
function formatPercentage(value) {
    return `${value > 0 ? '+' : ''}${value.toFixed(2)}%`;
}
