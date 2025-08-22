import logging
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

class StockDataFetcher:
    def __init__(self, symbol):
        self.symbol = symbol
        self.logger = logging.getLogger(__name__)
        # 한국 주식의 경우 .KS 접미사 추가 (KOSPI)
        if symbol.isdigit():
            self.yf_symbol = f"{symbol}.KS"
        else:
            self.yf_symbol = symbol
        self.stock = yf.Ticker(self.yf_symbol)

    async def fetch_realtime_data(self):
        """
        실시간 주가 데이터를 가져오는 메서드
        """
        try:
            self.logger.info(f"Starting real-time data fetch for {self.symbol}")
            # Yahoo Finance는 실시간 데이터를 제공하지 않으므로, 최신 데이터를 가져옴
            data = self.stock.history(period='1d', interval='1m')
            if not data.empty:
                latest = data.iloc[-1]
                self.logger.info(f"Latest price for {self.symbol}: {latest['Close']:.2f}")
                return latest
            return None
        except Exception as e:
            self.logger.error(f"Error fetching data: {str(e)}")
            raise

    def get_historical_data(self, timeframe='1min', limit=100):
        """
        과거 차트 데이터를 가져오는 메서드
        timeframe: '1min' or '5min'
        """
        try:
            # Yahoo Finance의 시간 간격 설정
            interval = '1m' if timeframe == '1min' else '5m'
            
            # 데이터 기간 설정 (Yahoo Finance는 최근 7일간의 분봉 데이터만 제공)
            end_date = datetime.now()
            start_date = end_date - timedelta(days=7)
            
            self.logger.info(f"Fetching {timeframe} historical data for {self.symbol}")
            data = self.stock.history(start=start_date, end=end_date, interval=interval)
            
            if data.empty:
                raise Exception("No data available for the specified period")
                
            # 최근 limit개의 데이터만 반환
            return data.tail(limit)
            
        except Exception as e:
            self.logger.error(f"Error fetching historical data: {str(e)}")
            raise