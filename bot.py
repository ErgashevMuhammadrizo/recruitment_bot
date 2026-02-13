import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

import config
from database import db
from handlers import user, admin

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stdout
)

logger = logging.getLogger(__name__)


async def main():
    """Main bot function"""
    
    # Check configuration
    if not config.BOT_TOKEN:
        logger.error("BOT_TOKEN not found in .env file!")
        return
    
    if not config.ADMIN_IDS:
        logger.warning("ADMIN_IDS not found in .env file! Admin functions will not work.")
    
    # Initialize bot and dispatcher
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    
    # Register routers
    dp.include_router(admin.router)
    dp.include_router(user.router)
    
    # Connect to database
    logger.info("Connecting to database...")
    await db.connect()
    logger.info("Database connected successfully!")
    
    # Start polling
    logger.info("Bot started!")
    logger.info(f"Admin IDs: {config.ADMIN_IDS}")
    
    try:
        await dp.start_polling(bot)
    finally:
        await db.close()
        await bot.session.close()


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Bot stopped with error: {e}")
