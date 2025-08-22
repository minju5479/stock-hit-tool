import pandas as pd
import numpy as np
import talib

class TechnicalAnalyzer:
    def __init__(self):
        pass

    def calculate_rsi(self, data, period=14):
        """RSI(Relative Strength Index) 계산"""
        return talib.RSI(data['Close'].values, timeperiod=period)

    def calculate_macd(self, data):
        """MACD(Moving Average Convergence Divergence) 계산"""
        macd, signal, hist = talib.MACD(
            data['Close'].values,
            fastperiod=12,
            slowperiod=26,
            signalperiod=9
        )
        return macd, signal, hist

    def calculate_ma(self, data, period):
        """이동평균선 계산"""
        return talib.MA(data['Close'].values, timeperiod=period)

    def calculate_bollinger_bands(self, data, period=20):
        """볼린저 밴드 계산"""
        upper, middle, lower = talib.BBANDS(
            data['Close'].values,
            timeperiod=period,
            nbdevup=2,
            nbdevdn=2,
            matype=0
        )
        return upper, middle, lower

    def get_signals(self, data):
        """
        기술적 지표를 기반으로 매수/매도 신호 생성
        더 신중한 접근을 위해 여러 지표의 조합을 사용
        """
        signals = pd.DataFrame(index=data.index)
        signals['signal'] = 0  # 0: 중립, 1: 매수, -1: 매도

        # RSI 계산
        rsi = self.calculate_rsi(data)
        
        # MACD 계산
        macd, signal_line, hist = self.calculate_macd(data)
        
        # 볼린저 밴드 계산
        upper, middle, lower = self.calculate_bollinger_bands(data)

        # 매수 신호 조건:
        # 1. RSI가 과매도 구간 (30 미만)이고
        # 2. MACD가 시그널 라인을 상향 돌파했거나
        # 3. 가격이 볼린저 밴드 하단을 터치
        buy_conditions = (
            (rsi < 30) &  # 과매도
            ((macd > signal_line) |  # MACD 상향 돌파
             (data['Close'] <= lower))  # 볼린저 밴드 하단 터치
        )
        
        # 매도 신호 조건:
        # 1. RSI가 과매수 구간 (70 초과)이고
        # 2. MACD가 시그널 라인을 하향 돌파했거나
        # 3. 가격이 볼린저 밴드 상단을 터치
        sell_conditions = (
            (rsi > 70) &  # 과매수
            ((macd < signal_line) |  # MACD 하향 돌파
             (data['Close'] >= upper))  # 볼린저 밴드 상단 터치
        )

        # 신호 생성
        signals.loc[buy_conditions, 'signal'] = 1
        signals.loc[sell_conditions, 'signal'] = -1

        return signals