import asyncio
import random
from twikit import Client
from database import init_db, log_data
from analyzer import get_sentiment, get_market_price, generate_advice

# Configuration
ACCOUNTS = ['elonmusk', 'saylor', 'vitalikbuterin', 'cz_binance', 'praisegilfoyle']
TICKER = "BTC-USD" # You can change this to TSLA, NVDA, etc.

client = Client('en-US')

async def run_analyzer():
    init_db()
    client.load_cookies('cookies.json')
    print("System Online. Monitoring X accounts...")

    while True:
        for username in ACCOUNTS:
            try:
                user = await client.get_user_by_screen_name(username)
                tweets = await client.get_user_tweets(user.id, 'Tweets', count=1)
                
                if tweets:
                    text = tweets[0].text
                    sentiment = get_sentiment(text)
                    price = get_market_price(TICKER)
                    advice = generate_advice(sentiment)

                    log_data(username, text, sentiment, price, advice)
                    print(f"[{username}] Score: {sentiment} | Advice: {advice} | Price: ${price:.2f}")

                # Jitter to avoid bot detection
                await asyncio.sleep(random.uniform(10, 20)) 
                
            except Exception as e:
                print(f"Error checking {username}: {e}")

        print("Cycle finished. Waiting 15 minutes...")
        await asyncio.sleep(900)

if __name__ == "__main__":
    asyncio.run(run_analyzer())