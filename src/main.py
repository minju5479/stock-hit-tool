import asyncio
import logging
import coloredlogs
from data_fetcher import StockDataFetcher
from technical_analyzer import TechnicalAnalyzer
from signal_generator import SignalGenerator

async def main():
    # 로깅 설정
    coloredlogs.install(level='INFO')
    logger = logging.getLogger(__name__)

    # 사용자로부터 종목 코드 입력 받기
    print("\n주식 종목 코드를 입력하세요:")
    print("예시 1) 삼성전자: 005930")
    print("예시 2) 애플: AAPL")
    print("예시 3) 테슬라: TSLA")
    symbol = input("종목 코드: ").strip()

    # 컴포넌트 초기화
    data_fetcher = StockDataFetcher(symbol)
    technical_analyzer = TechnicalAnalyzer()
    signal_generator = SignalGenerator()

    try:
        # 실시간 데이터 스트림 시작
        await data_fetcher.fetch_realtime_data()
        
        while True:
            # 1분/5분 데이터 가져오기
            data_1min = data_fetcher.get_historical_data(timeframe='1min')
            data_5min = data_fetcher.get_historical_data(timeframe='5min')

            # 기술적 분석 수행
            signals_1min = technical_analyzer.get_signals(data_1min)
            signals_5min = technical_analyzer.get_signals(data_5min)

            # 매매 신호 생성
            signal_1min = signal_generator.generate_trading_signals(signals_1min)
            signal_5min = signal_generator.generate_trading_signals(signals_5min)

            # 1분봉과 5분봉의 신호가 일치할 때 더 강한 신호로 간주
            if signal_1min == signal_5min and signal_1min != "NEUTRAL":
                logger.info(f"⚠️ {signal_1min} 신호가 1분/5분 차트에서 동시 발생!")

            await asyncio.sleep(60)  # 1분마다 분석

    except KeyboardInterrupt:
        logger.info("프로그램 종료")
    except Exception as e:
        logger.error(f"오류 발생: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main())