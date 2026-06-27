import json
import os
import unittest
from unittest.mock import MagicMock, patch

from services.stocks import get_stock_data


class StockServiceTests(unittest.TestCase):
    @patch.dict(os.environ, {"ALPHA_VANTAGE_API_KEY": "test-key"}, clear=False)
    @patch("services.stocks.urlopen")
    def test_get_stock_data_parses_alpha_vantage_payload(self, mock_urlopen):
        mock_response = MagicMock()
        mock_response.read.return_value = json.dumps(
            {
                "Global Quote": {
                    "01. symbol": "AAPL",
                    "05. price": "123.45",
                    "07. latest trading day": "2024-01-02",
                }
            }
        ).encode("utf-8")
        mock_urlopen.return_value.__enter__.return_value = mock_response

        result = get_stock_data("aapl")

        self.assertEqual(result["symbol"], "AAPL")
        self.assertEqual(result["price"], 123.45)
        self.assertEqual(result["latest_trading_day"], "2024-01-02")
        self.assertEqual(result["source"], "Alpha Vantage")

    @patch.dict(os.environ, {}, clear=True)
    @patch("services.stocks.settings.alpha_vantage_api_key", "")
    def test_get_stock_data_requires_api_key(self):
        with self.assertRaises(ValueError):
            get_stock_data("aapl")


if __name__ == "__main__":
    unittest.main()
