const form = document.getElementById('stock-form');
const symbolInput = document.getElementById('symbol');
const resultCard = document.getElementById('result-card');
const errorCard = document.getElementById('error-card');

const resultSymbol = document.getElementById('result-symbol');
const resultPrice = document.getElementById('result-price');
const resultDate = document.getElementById('result-date');
const resultSource = document.getElementById('result-source');

form.addEventListener('submit', async (event) => {
  event.preventDefault();

  const symbol = symbolInput.value.trim().toUpperCase();
  if (!symbol) {
    showError('Please enter a stock ticker symbol.');
    return;
  }

  showError('');
  resultCard.classList.add('hidden');

  try {
    const response = await fetch(`http://127.0.0.1:8000/stocks/${encodeURIComponent(symbol)}`);

    if (!response.ok) {
      const errorPayload = await response.json().catch(() => ({}));
      throw new Error(errorPayload.detail || 'Unable to fetch stock data.');
    }

    const data = await response.json();
    renderQuote(data);
  } catch (error) {
    showError(error.message || 'Something went wrong.');
  }
});

function renderQuote(data) {
  resultSymbol.textContent = data.symbol || '--';
  resultPrice.textContent = data.price != null ? `$${Number(data.price).toFixed(2)}` : '--';
  resultDate.textContent = data.latest_trading_day || '--';
  resultSource.textContent = data.source || '--';
  resultCard.classList.remove('hidden');
}

function showError(message) {
  if (!message) {
    errorCard.classList.add('hidden');
    errorCard.textContent = '';
    return;
  }

  errorCard.textContent = message;
  errorCard.classList.remove('hidden');
}
