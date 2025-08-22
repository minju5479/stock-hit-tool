import logging
import coloredlogs
from datetime import datetime

class SignalGenerator:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        coloredlogs.install(level='INFO')

    def generate_trading_signals(self, signals):
        """
        기술적 분석 결과를 바탕으로 매매 신호 생성
        """
        current_signal = signals.iloc[-1]['signal']
        
        if current_signal >= 2:  # 강한 매수 신호
            self.logger.info(f"🟢 강한 매수 신호 발생! - {datetime.now()}")
            return "STRONG_BUY"
        elif current_signal == 1:  # 매수 신호
            self.logger.info(f"🟡 매수 신호 발생! - {datetime.now()}")
            return "BUY"
        elif current_signal == -1:  # 매도 신호
            self.logger.info(f"🟡 매도 신호 발생! - {datetime.now()}")
            return "SELL"
        elif current_signal <= -2:  # 강한 매도 신호
            self.logger.info(f"🔴 강한 매도 신호 발생! - {datetime.now()}")
            return "STRONG_SELL"
        else:
            return "NEUTRAL"